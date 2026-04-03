# Module 2 - Azure AI Vision (Computer Vision)

## Provisioned Resources

- Resource group: image-search-rg
- Vision account: imgvision8813
- Service kind: ComputerVision
- SKU: F0
- Region: southeastasia

## 1. Verify the Vision service

```powershell
az cognitiveservices account show `
  --name imgvision8813 `
  --resource-group image-search-rg `
  --output table
```

List all cognitive services in the resource group:

```powershell
az cognitiveservices account list `
  --resource-group image-search-rg `
  --query "[].{name:name,kind:kind,sku:sku.name,location:location}" `
  --output table
```

## 2. Get endpoint and API key

```powershell
az cognitiveservices account show `
  --name imgvision8813 `
  --resource-group image-search-rg `
  --query properties.endpoint `
  --output tsv

az cognitiveservices account keys list `
  --name imgvision8813 `
  --resource-group image-search-rg `
  --output table
```

These values are already stored in your local `.env`:

- AZURE_VISION_ENDPOINT
- AZURE_VISION_KEY

## 3. Analyze image URL or local file

Install dependencies if needed:

```powershell
pip install -r requirements.txt
```

Analyze a URL:

```powershell
python module2\analyze_image.py --image-url https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png
```

Analyze a local file:

```powershell
python module2\analyze_image.py --image-file .\sample-images\cat.jpg
```

## 4. Free tier notes

- F0 is limited and intended for development/testing only.
- Monitor usage in Azure Portal under your Vision resource metrics and quotas.
- If you hit quota limits, calls may return HTTP 429 (Too Many Requests).

## 5. Common issues

- 401 Unauthorized: wrong key or endpoint.
- 404 Not Found: invalid endpoint URL format.
- 415 Unsupported Media Type: invalid local image format.
- 429 Too Many Requests: free tier quota exceeded.
