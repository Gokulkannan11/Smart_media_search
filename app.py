from __future__ import annotations

import datetime as dt
import os
import uuid
from typing import Any

import requests
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.search.documents import SearchClient
from azure.storage.blob import BlobSasPermissions, BlobServiceClient, ContentSettings, generate_blob_sas
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

load_dotenv()

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me")

BLOB_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
CONTAINER_NAME = os.getenv("AZURE_STORAGE_CONTAINER_NAME", "images")
VISION_ENDPOINT = os.getenv("AZURE_VISION_ENDPOINT")
VISION_KEY = os.getenv("AZURE_VISION_KEY")
SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_KEY = os.getenv("AZURE_SEARCH_ADMIN_KEY")
SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX_NAME", "images-index")


def analyze_image_url(image_url: str) -> dict[str, Any]:
    """Call Azure AI Vision to analyze an image URL."""
    url = f"{VISION_ENDPOINT}/vision/v3.2/analyze"
    params = {"visualFeatures": "Tags,Description", "language": "en"}
    response = requests.post(
        url,
        params=params,
        headers={"Ocp-Apim-Subscription-Key": VISION_KEY, "Content-Type": "application/json"},
        json={"url": image_url},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()


def upload_blob(file_content: bytes, filename: str) -> tuple[str, str]:
    """Upload to blob and return public URL + temporary SAS URL for Vision API."""
    blob_service_client = BlobServiceClient.from_connection_string(BLOB_CONNECTION_STRING)
    blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=filename)
    blob_client.upload_blob(
        file_content,
        overwrite=True,
        content_settings=ContentSettings(content_type="image/jpeg"),
    )

    account_name = blob_client.account_name
    account_key = os.getenv("AZURE_STORAGE_ACCOUNT_KEY")
    sas_token = generate_blob_sas(
        account_name=account_name,
        container_name=CONTAINER_NAME,
        blob_name=filename,
        account_key=account_key,
        permission=BlobSasPermissions(read=True),
        expiry=dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1),
    )

    sas_url = f"{blob_client.url}?{sas_token}"
    return blob_client.url, sas_url


def index_document(doc: dict[str, Any]) -> bool:
    search_client = SearchClient(
        endpoint=SEARCH_ENDPOINT,
        index_name=SEARCH_INDEX,
        credential=AzureKeyCredential(SEARCH_KEY),
    )
    result = search_client.upload_documents([doc])
    return result[0].succeeded if result else False


def normalize_search_result(result: Any) -> dict[str, Any]:
    tags = result.get("tags", []) or []
    if not isinstance(tags, list):
        tags = list(tags)
    return {
        "id": result.get("id"),
        "filename": result.get("filename"),
        "tags": tags,
        "caption": result.get("caption"),
        "url": result.get("url"),
        "uploaded_at": result.get("uploaded_at"),
    }


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        if not file.filename.lower().endswith((".jpg", ".jpeg", ".png", ".gif")):
            return jsonify({"error": "Only image files are supported"}), 400

        file_content = file.read()
        filename = f"{uuid.uuid4().hex}_{file.filename}"
        blob_url, sas_url = upload_blob(file_content, filename)
        vision_result = analyze_image_url(sas_url)

        tags = [tag["name"] for tag in vision_result.get("tags", [])]
        captions = vision_result.get("description", {}).get("captions", [])
        caption = captions[0]["text"] if captions else "No description available"

        doc = {
            "id": str(uuid.uuid4()),
            "filename": file.filename,
            "tags": tags,
            "caption": caption,
            "url": blob_url,
            "uploaded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }

        if index_document(doc):
            return jsonify(
                {
                    "success": True,
                    "filename": file.filename,
                    "tags": tags,
                    "caption": caption,
                    "url": blob_url,
                }
            ), 200
        return jsonify({"error": "Failed to index document"}), 500
    except AzureError as error:
        return jsonify({"error": f"Azure service error: {str(error)}"}), 500
    except Exception as error:
        return jsonify({"error": f"Upload failed: {str(error)}"}), 500


@app.route("/search", methods=["GET"])
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return render_template("search.html", results=[], query="")

    try:
        search_client = SearchClient(
            endpoint=SEARCH_ENDPOINT,
            index_name=SEARCH_INDEX,
            credential=AzureKeyCredential(SEARCH_KEY),
        )
        results = [normalize_search_result(result) for result in search_client.search(search_text=query, top=10)]
        return render_template("search.html", results=results, query=query)
    except Exception as error:
        return render_template("search.html", results=[], query=query, error=str(error)), 500


@app.route("/image/<path:filename>", methods=["GET"])
def serve_image(filename: str):
    """Proxy image bytes from blob storage to avoid browser cross-origin issues."""
    try:
        blob_service_client = BlobServiceClient.from_connection_string(BLOB_CONNECTION_STRING)
        blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=filename)
        blob_data = blob_client.download_blob().readall()

        response = app.response_class(blob_data, mimetype="image/jpeg")
        response.headers["Cache-Control"] = "public, max-age=31536000"
        return response
    except Exception as error:
        return jsonify({"error": f"Image not found: {str(error)}"}), 404


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
