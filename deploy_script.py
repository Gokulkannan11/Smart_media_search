#!/usr/bin/env python3
"""
Deploy Flask app files to Azure App Service via Azure Management API
"""
import os
import json
import zipfile
import requests
from azure.identity import AzureCliCredential
from azure.mgmt.web import WebSiteManagementClient

def deploy_zip_to_appservice(resource_group, app_service_name, zip_path):
    """Deploy ZIP file to App Service using management client"""
    
    # Authenticate
    credential = AzureCliCredential()
    subscription_id = os.getenv('AZURE_SUBSCRIPTION_ID')
    
    if not subscription_id:
        # Try to get from az account show
        import subprocess
        result = subprocess.run(['az', 'account', 'show', '--query', 'id', '-o', 'json'],
                              capture_output=True, text=True)
        subscription_id = json.loads(result.stdout)
    
    client = WebSiteManagementClient(credential, subscription_id)
    
    # Get publishing credentials
    creds = client.web_apps.list_publishing_credentials(resource_group, app_service_name)
    
    # Extract username and password
    pub_user = creds.publishing_user_name
    pub_pass = creds.publishing_password
    
    print(f"✓ Got publishing credentials for {app_service_name}")
    print(f"  User: {pub_user}")
    
    # Upload ZIP via Kudu API
    scm_url = f"https://{pub_user}:{pub_pass}@{app_service_name}.scm.azurewebsites.net/api/zipdeploy?isAsync=true"
    
    with open(zip_path, 'rb') as f:
        files = {'file': f}
        print(f"\nUploading {zip_path} ({os.path.getsize(zip_path)} bytes)...")
        
        try:
            response = requests.post(scm_url, data=f, timeout=300)
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code in [200, 202]:
                print("\n✓ Deployment started successfully!")
                return True
            else:
                print(f"\n✗ Deployment failed with status {response.status_code}")
                return False
        except requests.exceptions.Timeout:
            print("\n✗ Request timed out - server may be slow")
            return False
        except Exception as e:
            print(f"\n✗ Error: {e}")
            return False

if __name__ == '__main__':
    resource_group = 'image-search-rg'
    app_service_name = 'imgsearch-webapp-001'
    zip_path = './deploy.zip'
    
    deploy_zip_to_appservice(resource_group, app_service_name, zip_path)
