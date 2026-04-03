from __future__ import annotations

import argparse
import mimetypes
import os
import sys
from pathlib import Path

from azure.core.exceptions import AzureError
from azure.storage.blob import BlobServiceClient, ContentSettings
from dotenv import load_dotenv


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tif", ".tiff"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Upload one image or a folder of images to Azure Blob Storage.")
    source_group = parser.add_mutually_exclusive_group(required=True)
    source_group.add_argument("--file", type=Path, help="Path to a single image file")
    source_group.add_argument("--folder", type=Path, help="Path to a folder containing images")
    parser.add_argument("--container", default=os.getenv("AZURE_STORAGE_CONTAINER_NAME", "images"), help="Blob container name")
    parser.add_argument("--connection-string", default=os.getenv("AZURE_STORAGE_CONNECTION_STRING"), help="Azure Storage connection string")
    parser.add_argument("--prefix", default="", help="Optional blob name prefix, such as uploads/")
    return parser


def require_connection_string(connection_string: str | None) -> str:
    if not connection_string:
        raise ValueError("Missing Azure Storage connection string. Set AZURE_STORAGE_CONNECTION_STRING in .env or pass --connection-string.")
    return connection_string


def is_image_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS


def iter_images(folder: Path) -> list[Path]:
    return sorted(path for path in folder.rglob("*") if is_image_file(path))


def get_content_settings(path: Path) -> ContentSettings:
    content_type, _ = mimetypes.guess_type(path.name)
    return ContentSettings(content_type=content_type or "application/octet-stream")


def upload_one(blob_service_client: BlobServiceClient, container_name: str, file_path: Path, blob_name: str) -> str:
    blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)

    with file_path.open("rb") as file_handle:
        blob_client.upload_blob(
            file_handle,
            overwrite=True,
            content_settings=get_content_settings(file_path),
        )

    return blob_client.url


def upload_source(blob_service_client: BlobServiceClient, container_name: str, source: Path, prefix: str = "") -> int:
    normalized_prefix = prefix.strip("/")
    if normalized_prefix:
        normalized_prefix += "/"

    if source.is_file():
        if not is_image_file(source):
            raise ValueError(f"{source} is not a supported image file.")
        blob_url = upload_one(blob_service_client, container_name, source, f"{normalized_prefix}{source.name}")
        print(f"Uploaded: {source.name} -> {blob_url}")
        return 1

    if source.is_dir():
        image_files = iter_images(source)
        if not image_files:
            print(f"No supported image files found in {source}")
            return 0

        uploaded = 0
        for image_path in image_files:
            relative_blob_name = image_path.relative_to(source).as_posix()
            blob_url = upload_one(blob_service_client, container_name, image_path, f"{normalized_prefix}{relative_blob_name}")
            print(f"Uploaded: {relative_blob_name} -> {blob_url}")
            uploaded += 1
        return uploaded

    raise FileNotFoundError(f"Path does not exist: {source}")


def main() -> int:
    load_dotenv()
    parser = build_parser()
    args = parser.parse_args()

    try:
        connection_string = require_connection_string(args.connection_string)
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)
        source = args.file or args.folder
        uploaded_count = upload_source(blob_service_client, args.container, source, prefix=args.prefix)
        print(f"Completed upload. Total files uploaded: {uploaded_count}")
        return 0
    except (ValueError, FileNotFoundError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except AzureError as error:
        print(f"Azure error: {error}", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
