# Module 4 - Flask Web App

## Overview

This module implements the web frontend and backend for the Azure Image Search pipeline.

### Files

- `app.py` - Flask backend with routes for upload and search
- `templates/index.html` - Upload page with drag-and-drop
- `templates/search.html` - Search results page with responsive grid
- `static/style.css` - Professional white-blue theme with responsive design

## Routes

### GET /

Returns the upload page.

### POST /upload

Accepts multipart file upload:
1. Receives image file via form
2. Uploads to Azure Blob Storage
3. Calls Azure AI Vision to analyze
4. Indexes metadata in Azure AI Search
5. Returns JSON with filename, caption, tags

**Request**

```
POST /upload
Content-Type: multipart/form-data

file: <image-file>
```

**Response**

```json
{
  "success": true,
  "filename": "example.jpg",
  "caption": "A description of the image",
  "tags": ["tag1", "tag2", "tag3"],
  "url": "https://..."
}
```

### GET /search?q=<query>

Searches the Azure AI Search index by query and returns result page.

### GET /health

Health check endpoint. Returns:

```json
{
  "status": "ok"
}
```

## Setup and Run Locally

### 1. Install dependencies

```powershell
& ".venv/Scripts/python.exe" -m pip install -r requirements.txt
```

### 2. Set environment variables

Ensure `.env` has all required variables:

```
AZURE_STORAGE_CONNECTION_STRING=...
AZURE_STORAGE_CONTAINER_NAME=images
AZURE_VISION_ENDPOINT=...
AZURE_VISION_KEY=...
AZURE_SEARCH_ENDPOINT=...
AZURE_SEARCH_ADMIN_KEY=...
AZURE_SEARCH_INDEX_NAME=images-index
```

### 3. Run the app

```powershell
& ".venv/Scripts/python.exe" app.py
```

The app runs at `http://localhost:5000`.

### 4. Test locally

1. Open http://localhost:5000 in your browser
2. Upload an image (drag or click)
3. Wait for analysis and indexing (usually 3-5 seconds)
4. View results on the same page
5. Click "Search" link and search by tag or caption keyword

## Design Notes

**Colors**
- Primary: Deep blue (#003d7a)
- Accent: Bright blue (#0078d4)
- Background: Light gray (#f5f7fa)

**Typography**
- System fonts (Segoe UI, Roboto, etc.) for consistency
- Clean, minimal layout with professional spacing

**Responsive**
- Mobile-optimized grid
- Flexible file upload input
- Touch-friendly buttons

## Common Issues

- **File upload shows no results**: Check that Azure Vision API is callable and has available quota
- **Search returns no results**: Ensure documents are indexed in Azure AI Search (run module3 tests first)
- **CORS errors**: Not expected for local deployment, only if frontend is on different domain
