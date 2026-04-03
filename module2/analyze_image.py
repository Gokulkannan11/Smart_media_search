from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze an image using Azure AI Vision (tags, caption, categories)."
    )
    source_group = parser.add_mutually_exclusive_group(required=True)
    source_group.add_argument("--image-url", help="Public image URL")
    source_group.add_argument("--image-file", type=Path, help="Local image file path")
    parser.add_argument("--endpoint", default=os.getenv("AZURE_VISION_ENDPOINT"))
    parser.add_argument("--key", default=os.getenv("AZURE_VISION_KEY"))
    parser.add_argument(
        "--visual-features",
        default="Categories,Description,Tags",
        help="Vision visual features. Default: Categories,Description,Tags",
    )
    parser.add_argument("--language", default="en", help="Language for the results")
    parser.add_argument("--details", default="", help="Additional detail flags, if any")
    return parser


def require_config(endpoint: str | None, key: str | None) -> tuple[str, str]:
    if not endpoint:
        raise ValueError("Missing endpoint. Set AZURE_VISION_ENDPOINT or pass --endpoint")
    if not key:
        raise ValueError("Missing key. Set AZURE_VISION_KEY or pass --key")
    return endpoint.rstrip("/"), key


def analyze_from_url(endpoint: str, key: str, image_url: str, visual_features: str, language: str, details: str) -> dict[str, Any]:
    url = f"{endpoint}/vision/v3.2/analyze"
    params = {
        "visualFeatures": visual_features,
        "language": language,
    }
    if details:
        params["details"] = details

    response = requests.post(
        url,
        params=params,
        headers={
            "Ocp-Apim-Subscription-Key": key,
            "Content-Type": "application/json",
        },
        json={"url": image_url},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()


def analyze_from_file(endpoint: str, key: str, image_file: Path, visual_features: str, language: str, details: str) -> dict[str, Any]:
    if not image_file.exists() or not image_file.is_file():
        raise FileNotFoundError(f"Image file not found: {image_file}")

    url = f"{endpoint}/vision/v3.2/analyze"
    params = {
        "visualFeatures": visual_features,
        "language": language,
    }
    if details:
        params["details"] = details

    with image_file.open("rb") as handle:
        response = requests.post(
            url,
            params=params,
            headers={
                "Ocp-Apim-Subscription-Key": key,
                "Content-Type": "application/octet-stream",
            },
            data=handle.read(),
            timeout=60,
        )
    response.raise_for_status()
    return response.json()


def print_summary(payload: dict[str, Any]) -> None:
    description = payload.get("description", {})
    captions = description.get("captions", [])
    tags = payload.get("tags", [])
    categories = payload.get("categories", [])

    print("\n=== Caption ===")
    if captions:
        for item in captions:
            text = item.get("text", "")
            confidence = item.get("confidence", 0)
            print(f"- {text} (confidence: {confidence:.3f})")
    else:
        print("- No caption found")

    print("\n=== Tags ===")
    if tags:
        for item in tags:
            name = item.get("name", "")
            confidence = item.get("confidence", 0)
            print(f"- {name} (confidence: {confidence:.3f})")
    else:
        print("- No tags found")

    print("\n=== Categories ===")
    if categories:
        for item in categories:
            name = item.get("name", "")
            score = item.get("score", 0)
            print(f"- {name} (score: {score:.3f})")
    else:
        print("- No categories found")


def main() -> int:
    load_dotenv()
    parser = build_parser()
    args = parser.parse_args()

    try:
        endpoint, key = require_config(args.endpoint, args.key)
        if args.image_url:
            result = analyze_from_url(
                endpoint=endpoint,
                key=key,
                image_url=args.image_url,
                visual_features=args.visual_features,
                language=args.language,
                details=args.details,
            )
        else:
            result = analyze_from_file(
                endpoint=endpoint,
                key=key,
                image_file=args.image_file,
                visual_features=args.visual_features,
                language=args.language,
                details=args.details,
            )

        print_summary(result)
        print("\n=== Raw JSON ===")
        print(json.dumps(result, indent=2))
        return 0
    except requests.HTTPError as error:
        status_code = error.response.status_code if error.response is not None else "unknown"
        body = error.response.text if error.response is not None else ""
        print(f"HTTP error ({status_code}): {body}", file=sys.stderr)
        return 1
    except (ValueError, FileNotFoundError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except requests.RequestException as error:
        print(f"Request error: {error}", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
