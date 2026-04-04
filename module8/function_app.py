from __future__ import annotations

import datetime as dt
import logging
import os
from pathlib import Path
from typing import Any

import azure.functions as func  # type: ignore[reportMissingImports]
import requests
from azure.core.credentials import AzureKeyCredential
from azure.cosmos import CosmosClient, PartitionKey  # type: ignore[reportMissingImports]
from azure.search.documents import SearchClient


app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

logger = logging.getLogger("module8")
logger.setLevel(logging.INFO)


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        raise ValueError(f"Missing environment variable: {name}")
    return value


def parse_connection_string(connection_string: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for part in connection_string.split(";"):
        if "=" in part:
            key, value = part.split("=", 1)
            parsed[key.strip()] = value.strip()
    return parsed


def build_blob_url(blob_name: str) -> str:
    storage_connection_string = get_env("STORAGE_CONNECTION_STRING")
    storage_settings = parse_connection_string(storage_connection_string)
    account_name = storage_settings.get("AccountName") or get_env("STORAGE_ACCOUNT_NAME")
    container_name = get_env("STORAGE_CONTAINER_NAME", "images")
    blob_path = Path(blob_name).as_posix()
    if blob_path.startswith(f"{container_name}/"):
        blob_path = blob_path[len(container_name) + 1 :]
    return f"https://{account_name}.blob.core.windows.net/{container_name}/{blob_path}"


def analyze_image(image_bytes: bytes) -> dict[str, Any]:
    vision_endpoint = get_env("VISION_ENDPOINT").rstrip("/")
    vision_key = get_env("VISION_KEY")
    response = requests.post(
        f"{vision_endpoint}/vision/v3.2/analyze",
        params={"visualFeatures": "Tags,Description", "language": "en"},
        headers={
            "Ocp-Apim-Subscription-Key": vision_key,
            "Content-Type": "application/octet-stream",
        },
        data=image_bytes,
        timeout=60,
    )
    response.raise_for_status()
    return response.json()


def extract_tags(vision_result: dict[str, Any]) -> list[str]:
    return [tag.get("name", "") for tag in vision_result.get("tags", []) if tag.get("name")]


def extract_caption(vision_result: dict[str, Any]) -> str:
    captions = vision_result.get("description", {}).get("captions", [])
    if captions:
        return captions[0].get("text", "No description available")
    return "No description available"


def build_document(blob_name: str, image_bytes: bytes) -> dict[str, Any]:
    vision_result = analyze_image(image_bytes)
    return {
        "id": f"{Path(blob_name).name}-{dt.datetime.now(dt.timezone.utc).timestamp():.0f}",
        "filename": Path(blob_name).name,
        "user_id": "auto-upload",
        "tags": extract_tags(vision_result),
        "caption": extract_caption(vision_result),
        "url": build_blob_url(blob_name),
        "uploaded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }


def save_to_cosmos(document: dict[str, Any]) -> None:
    cosmos_endpoint = os.getenv("COSMOS_ENDPOINT")
    cosmos_key = os.getenv("COSMOS_KEY")
    cosmos_database_name = os.getenv("COSMOS_DATABASE_NAME")
    cosmos_container_name = os.getenv("COSMOS_CONTAINER_NAME")

    if not all([cosmos_endpoint, cosmos_key, cosmos_database_name, cosmos_container_name]):
        logger.info("Cosmos DB settings missing; skipping persistence")
        return

    client = CosmosClient(cosmos_endpoint, credential=cosmos_key)
    database = client.create_database_if_not_exists(id=cosmos_database_name)
    container = database.create_container_if_not_exists(
        id=cosmos_container_name,
        partition_key=PartitionKey(path="/user_id"),
    )
    container.upsert_item(document)


def index_in_search(document: dict[str, Any]) -> None:
    search_endpoint = os.getenv("SEARCH_ENDPOINT")
    search_key = os.getenv("SEARCH_KEY")
    search_index_name = os.getenv("SEARCH_INDEX_NAME", "images-index")

    if not all([search_endpoint, search_key]):
        logger.info("Search settings missing; skipping indexing")
        return

    search_client = SearchClient(
        endpoint=search_endpoint,
        index_name=search_index_name,
        credential=AzureKeyCredential(search_key),
    )
    try:
        search_client.upload_documents([document])
    except Exception as error:
        # Backward compatibility: older index schema may not have user_id.
        if "user_id" in str(error):
            fallback_doc = {k: v for k, v in document.items() if k != "user_id"}
            search_client.upload_documents([fallback_doc])
            logger.info("Indexed document without user_id due to older index schema")
            return
        raise


@app.blob_trigger(arg_name="blob", path="images/{name}", connection="STORAGE_CONNECTION_STRING")
def process_blob(blob: func.InputStream) -> None:
    blob_name = blob.name
    logger.info("Blob trigger fired for %s", blob_name)

    try:
        document = build_document(blob_name, blob.read())
        save_to_cosmos(document)
        index_in_search(document)
        logger.info("Processed %s successfully", blob_name)
    except Exception:
        logger.exception("Failed to process blob %s", blob_name)
        raise