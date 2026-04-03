from __future__ import annotations

import datetime as dt
import json
import os
import uuid
from typing import Any

import requests
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.search.documents import SearchClient
from azure.storage.blob import BlobServiceClient, ContentSettings, generate_blob_sas, BlobSasPermissions
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, url_for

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
    """Upload a file to Azure Blob Storage and return both the regular URL and a SAS URL for Vision API access."""
    blob_service_client = BlobServiceClient.from_connection_string(BLOB_CONNECTION_STRING)
    blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=filename)
    blob_client.upload_blob(
        file_content,
        overwrite=True,
        content_settings=ContentSettings(content_type="image/jpeg"),
    )
    # Generate SAS URL for Vision API access (valid for 1 hour)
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
    """Upload a document to Azure AI Search."""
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


@app.route("/login", methods=["GET"])
def login():
    if not is_b2c_configured():
        return (
            jsonify(
                {
                    "error": "Azure AD B2C is not configured yet",
                    "missing": missing_b2c_fields(),
                    "hint": "Set the missing values in .env and restart Flask.",
                }
            ),
            503,
        )

    flow = build_msal_app().initiate_auth_code_flow(
        scopes=["openid", "offline_access", "profile"],
        redirect_uri=url_for("authorized", _external=True),
    )
    session["auth_flow"] = flow
    return redirect(flow["auth_uri"])


@app.route("/redirect", methods=["GET"])
def authorized():
    if not is_b2c_configured():
        return (
            jsonify(
                {
                    "error": "Azure AD B2C is not configured yet",
                    "missing": missing_b2c_fields(),
                    "hint": "Set the missing values in .env and restart Flask.",
                }
            ),
            503,
        )

    flow = session.get("auth_flow")
    if not flow:
        return redirect(url_for("index"))

    result = build_msal_app().acquire_token_by_auth_code_flow(flow, request.args)
    session.pop("auth_flow", None)

    if "error" in result:
        return jsonify({"error": result.get("error_description", "Login failed")}), 400

    claims = result.get("id_token_claims", {})
    session["user"] = {
        "name": claims.get("name") or claims.get("given_name") or claims.get("preferred_username", "User"),
        "email": (claims.get("emails") or [claims.get("preferred_username", "")])[0],
        "oid": claims.get("oid") or claims.get("sub"),
        "issuer": claims.get("iss"),
    }
    session["access_token"] = result.get("access_token")
    return redirect(url_for("index"))


@app.route("/logout", methods=["GET"])
def logout():
    session.clear()
    return redirect(b2c_logout_url())


@app.route("/upload", methods=["POST"])
@login_required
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
            "user_id": session["user"]["oid"],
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
        else:
            return jsonify({"error": "Failed to index document"}), 500
    except AzureError as e:
        return jsonify({"error": f"Azure service error: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"Upload failed: {str(e)}"}), 500


@app.route("/search", methods=["GET"])
@login_required
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return render_template("search.html", results=[], query="", user_id=session["user"]["oid"])

    try:
        search_client = SearchClient(
            endpoint=SEARCH_ENDPOINT,
            index_name=SEARCH_INDEX,
            credential=AzureKeyCredential(SEARCH_KEY),
        )
        user_id = session["user"]["oid"]
        escaped_user_id = user_id.replace("'", "''")
        filter_expr = f"user_id eq '{escaped_user_id}'"
        results = [normalize_search_result(result) for result in search_client.search(search_text=query, filter=filter_expr, top=10)]
        return render_template("search.html", results=results, query=query, user_id=user_id)
    except Exception as e:
        return render_template("search.html", results=[], query=query, user_id=session.get("user", {}).get("oid"), error=str(e)), 500


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "auth_configured": is_b2c_configured(), "missing_b2c_fields": missing_b2c_fields()}), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
