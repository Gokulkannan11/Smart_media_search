# Module 1 - Azure Setup + Blob Storage

This guide is written for Windows PowerShell and the Azure Student free tier.

## Provisioned Resources

- Resource group: `image-search-rg`
- Storage account: `imgsearch6791`
- Blob container: `images`
- Storage region: `southeastasia`

Note: the subscription policy blocked `centralindia`, so the storage account was created in an allowed region instead.

## 1. Install Azure CLI

Download and install Azure CLI from:
https://learn.microsoft.com/cli/azure/install-azure-cli-windows

Verify the install:

```powershell
az version
```

## 2. Sign in and select your subscription

```powershell
az login
az account list --output table
az account set --subscription "<your-subscription-name-or-id>"
az account show --output table
```

If you have multiple subscriptions, confirm the student one is selected before creating anything.

## 3. Create the resource group

```powershell
az group create --name image-search-rg --location centralindia
az group show --name image-search-rg --output table
```

## 4. Create a unique storage account

Storage account names must be globally unique, lowercase, and 3-24 characters.

```powershell
$suffix = (Get-Random -Minimum 1000 -Maximum 9999)
$storageName = "imgsearch$suffix"
az storage account create `
  --name $storageName `
  --resource-group image-search-rg `
  --location centralindia `
  --sku Standard_LRS `
  --kind StorageV2 `
  --https-only true
```

Verify it exists:

```powershell
az storage account show --name $storageName --resource-group image-search-rg --output table
```

## 5. Create the private blob container

```powershell
$storageKey = az storage account keys list --account-name $storageName --resource-group image-search-rg --query "[0].value" --output tsv
az storage container create `
  --name images `
  --account-name $storageName `
  --account-key $storageKey `
  --public-access off
```

Verify it exists:

```powershell
az storage container list --account-name $storageName --account-key $storageKey --output table
```

## 6. Get the connection string and key

```powershell
az storage account show-connection-string `
  --name $storageName `
  --resource-group image-search-rg `
  --output tsv

az storage account keys list `
  --account-name $storageName `
  --resource-group image-search-rg `
  --output table
```

## 7. Save secrets securely

Store the connection string in a local `.env` file and never commit it.

Example `.env` values:

```text
AZURE_STORAGE_CONNECTION_STRING=<paste-connection-string-here>
AZURE_STORAGE_CONTAINER_NAME=images
```

Keep `.env` out of git. If you later deploy to Azure App Service, move these values into App Settings instead of copying the file.

## 8. Common errors and fixes

- `Storage account name is not available`: generate a different unique name.
- `AuthorizationFailure` or `AuthenticationFailed`: confirm you used the right account key or connection string.
- `ContainerAlreadyExists`: safe to ignore if you are re-running the setup.
- `Subscription not found`: run `az account list` and set the correct subscription with `az account set`.

## 9. Quick validation flow

1. Create the resource group.
2. Create the storage account.
3. Create the private container.
4. Run the upload script from `module1/upload_images.py`.
5. Confirm the blob URL prints and the blob appears in the container.

## 10. Install dependencies and run the upload script

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Single image upload:

```powershell
python module1\upload_images.py --file .\sample-images\cat.jpg
```

Folder upload:

```powershell
python module1\upload_images.py --folder .\sample-images
```

If your blob container name is different, pass it explicitly:

```powershell
python module1\upload_images.py --folder .\sample-images --container images
```

