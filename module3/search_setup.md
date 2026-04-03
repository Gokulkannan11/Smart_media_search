# Module 3 - Azure AI Search

## Provisioned Resources

- Resource group: image-search-rg
- Search service: imgsrch6004
- SKU: free
- Region: southeastasia
- Endpoint: https://imgsrch6004.search.windows.net
- Index name: images-index

## 1. Verify Search service

```powershell
az resource list --resource-type Microsoft.Search/searchServices --query "[].{name:name,location:location,resourceGroup:resourceGroup}" -o table
```

## 2. Get admin key

```powershell
az search admin-key show --service-name imgsrch6004 --resource-group image-search-rg --output table
```

## 3. Create index

```powershell
python module3\create_index.py
```

## 4. Upload sample docs and run searches

```powershell
python module3\index_and_search.py
```

Expected behavior:
- Uploads 3 sample records.
- Runs multiple queries and prints top matches.
- Prints "No results found." for unmatched terms.

## 5. Common issues

- 401/403: invalid admin key.
- 404: wrong endpoint or index not created.
- Free tier limits reached: reduce test volume and clean unused resources.
