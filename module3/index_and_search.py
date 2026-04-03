from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from typing import Any

from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.search.documents import SearchClient
from dotenv import load_dotenv


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing environment variable: {name}")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Bulk upload sample image metadata and run sample Azure AI Search queries.")
    parser.add_argument("--skip-upload", action="store_true", help="Skip uploading sample documents")
    parser.add_argument("--top", type=int, default=10, help="Top N search results to return")
    return parser


def sample_documents() -> list[dict[str, Any]]:
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    return [
        {
            "id": "img-001",
            "filename": "dog_park.jpg",
            "tags": ["dog", "outdoor", "park", "animal"],
            "caption": "A brown dog running in a green park.",
            "url": "https://example.blob.core.windows.net/images/dog_park.jpg",
            "uploaded_at": now,
        },
        {
            "id": "img-002",
            "filename": "city_night.jpg",
            "tags": ["city", "night", "lights", "street"],
            "caption": "A city street lit by neon signs at night.",
            "url": "https://example.blob.core.windows.net/images/city_night.jpg",
            "uploaded_at": now,
        },
        {
            "id": "img-003",
            "filename": "mountain_lake.jpg",
            "tags": ["mountain", "lake", "outdoor", "nature"],
            "caption": "Snowy mountains reflected in a calm lake.",
            "url": "https://example.blob.core.windows.net/images/mountain_lake.jpg",
            "uploaded_at": now,
        },
    ]


def print_results(title: str, results: list[dict[str, Any]]) -> None:
    print(f"\n=== {title} ===")
    if not results:
        print("No results found.")
        return

    for idx, item in enumerate(results, start=1):
        print(f"{idx}. id={item.get('id')} | filename={item.get('filename')}")
        print(f"   caption: {item.get('caption')}")
        print(f"   tags: {', '.join(item.get('tags', []))}")
        print(f"   url: {item.get('url')}")


def run_query(client: SearchClient, query: str, top: int) -> list[dict[str, Any]]:
    return list(client.search(search_text=query, top=top))


def main() -> int:
    load_dotenv()
    parser = build_parser()
    args = parser.parse_args()

    try:
        endpoint = require_env("AZURE_SEARCH_ENDPOINT")
        admin_key = require_env("AZURE_SEARCH_ADMIN_KEY")
        index_name = os.getenv("AZURE_SEARCH_INDEX_NAME", "images-index")

        client = SearchClient(
            endpoint=endpoint,
            index_name=index_name,
            credential=AzureKeyCredential(admin_key),
        )

        if not args.skip_upload:
            docs = sample_documents()
            upload_result = client.upload_documents(documents=docs)
            succeeded = sum(1 for item in upload_result if item.succeeded)
            print(f"Uploaded documents: {succeeded}/{len(docs)}")

        queries = ["dog", "outdoor", "neon city", "volcano"]
        for query in queries:
            results = run_query(client, query, args.top)
            print_results(f"Query: {query}", results)

        return 0
    except (ValueError, AzureError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
