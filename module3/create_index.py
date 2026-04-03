from __future__ import annotations

import os
import sys

from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    SearchableField,
    SimpleField,
)
from dotenv import load_dotenv


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing environment variable: {name}")
    return value


def build_index(index_name: str) -> SearchIndex:
    fields = [
        SimpleField(name="id", type=SearchFieldDataType.String, key=True, filterable=True),
        SearchableField(name="filename", type=SearchFieldDataType.String),
        SearchField(
            name="tags",
            type=SearchFieldDataType.Collection(SearchFieldDataType.String),
            searchable=True,
            filterable=True,
            facetable=True,
        ),
        SearchableField(name="caption", type=SearchFieldDataType.String),
        SimpleField(name="url", type=SearchFieldDataType.String),
        SimpleField(name="user_id", type=SearchFieldDataType.String, filterable=True),
        SimpleField(
            name="uploaded_at",
            type=SearchFieldDataType.DateTimeOffset,
            filterable=True,
            sortable=True,
        ),
    ]
    return SearchIndex(name=index_name, fields=fields)


def main() -> int:
    load_dotenv()

    try:
        endpoint = require_env("AZURE_SEARCH_ENDPOINT")
        admin_key = require_env("AZURE_SEARCH_ADMIN_KEY")
        index_name = os.getenv("AZURE_SEARCH_INDEX_NAME", "images-index")

        client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(admin_key))
        index = build_index(index_name)
        client.create_or_update_index(index)
        print(f"Index ready: {index_name}")
        return 0
    except (ValueError, AzureError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
