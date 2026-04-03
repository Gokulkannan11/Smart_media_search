# Azure AI Image Search - Complete Antigravity Prompts Guide
## Copy-Paste AI Assistance for Every Module

**Project:** Azure AI Image Search Pipeline  
**Platform:** Azure Student Free Tier  
**Language:** Python  
**Duration:** 3 Weeks / 8 Modules  

---

## 📋 Table of Contents

- [How to Use These Prompts](#how-to-use-these-prompts)
- [Phase 1 - Foundation (Week 1)](#phase-1--foundation-week-1)
  - [Module 1: Azure Setup + Blob Storage](#module-1-azure-setup--blob-storage)
  - [Module 2: Azure AI Vision](#module-2-azure-ai-vision)
  - [Module 3: Azure AI Search](#module-3-azure-ai-search)
- [Phase 2 - Web App (Week 2)](#phase-2--web-app-week-2)
  - [Module 4: Flask Web App](#module-4-flask-web-app)
  - [Module 5: Deploy to Azure App Service](#module-5-deploy-to-azure-app-service)
- [Phase 3 - Advanced Modules (Week 3)](#phase-3--advanced-modules-week-3)
  - [Module 6: Azure AD B2C Authentication](#module-6-azure-ad-b2c-authentication)
  - [Module 7: Cosmos DB Integration](#module-7-cosmos-db-integration)
  - [Module 8: Azure Functions Auto-Processing](#module-8-azure-functions-auto-processing)
- [General Troubleshooting Prompts](#general-troubleshooting-prompts)

---

## 🎯 How to Use These Prompts

### Step-by-Step Guide:

1. **Find your current module** in the table of contents
2. **Copy the entire prompt** for that specific task
3. **Replace all `[bracketed placeholders]`** with your actual values
4. **Paste into any AI assistant** (ChatGPT, Claude, Gemini, Copilot, etc.)
5. **Follow the AI's instructions** carefully
6. **Save important outputs** (connection strings, keys, names)
7. **Move to the next prompt** when ready

### 💡 Pro Tips:

- ✅ Always fill in the placeholders before submitting
- ✅ Keep a notes file with all your Azure resource names and keys
- ✅ Use the debugging prompt when you encounter errors
- ✅ Chain prompts: "I completed the above, now help me with [next step]"
- ✅ Test locally before deploying to Azure
- ❌ Never commit `.env` files or API keys to GitHub
- ❌ Don't skip module prerequisites

### 📝 Prompt Chaining Example:

```
Session 1:
[Paste Prompt 1.1] → Storage account created successfully

Session 2:
[Paste Prompt 1.2] → "This worked! Now can you modify it to upload 10 images at once?"

Session 3:
"Great! I uploaded 5 images. How do I verify they're in Azure Blob Storage using CLI?"
```

---

## PHASE 1 — FOUNDATION (Week 1)

### Module 1: Azure Setup + Blob Storage

#### Prompt 1.1: Initial Azure Setup

```
I'm building an Azure AI image search pipeline as a student using Azure Student free tier. I need to:

1. Set up Azure CLI on my system (I'm using [Windows/Mac/Linux])
2. Login and verify my Azure Student subscription
3. Create a resource group named "image-search-rg" in Central India region
4. Create a storage account (with a unique name) using Standard_LRS SKU
5. Create a blob container called "images" with private access
6. Get the connection string and storage key

Please provide:
- Step-by-step CLI commands
- How to verify each step succeeded
- How to save the connection string securely
- What to do if I encounter errors

My OS: [Windows/Mac/Linux - specify your operating system]
```

---

#### Prompt 1.2: Python Upload Script

```
I have an Azure Storage Account set up with these details:
- Storage Account Name: [your-storage-account-name]
- Container Name: images
- Connection String: [your-connection-string]

I need a Python script that:
1. Connects to Azure Blob Storage using the connection string
2. Uploads an image file from my local machine
3. Prints confirmation with the blob URL
4. Handles errors gracefully (file not found, connection issues, etc.)

Please provide:
- Complete Python code with error handling
- Required pip packages to install
- How to test it with a sample image
- Expected output format

Additional requirements:
- Show me how to upload multiple images from a folder
- Add progress indication for large files
- Include code to list all blobs in the container

My Python version: [3.11 or specify your version]
```

---

#### Prompt 1.3: Verify Storage Setup

```
I've created my Azure Storage account and uploaded some test images. I need to verify everything is working correctly.

My setup:
- Storage Account: [your-account-name]
- Container: images
- Region: Central India

Please help me:
1. List all blobs in my container using Azure CLI
2. Download a blob to verify it's accessible
3. Check storage account properties and settings
4. Verify the container access level is set to private
5. Get blob URLs and test if they're accessible

Provide:
- All CLI commands needed
- How to interpret the output
- What to check for correctness
- How to troubleshoot if something looks wrong
```

---

### Module 2: Azure AI Vision

#### Prompt 2.1: Create Vision Service

```
I'm on Azure Student free tier and need to create an Azure AI Vision (Computer Vision) service.

Current setup:
- Resource Group: image-search-rg
- Region: Central India
- I want to use the FREE tier (F0)

Please provide:
1. CLI command to create the Cognitive Services account for Computer Vision
2. How to get the API key and endpoint
3. How to verify the service is working
4. What the free tier limits are (transactions per month, rate limits)
5. How to monitor my usage to avoid going over limits

Include commands to:
- List all my cognitive services
- Test the API endpoint is accessible
- Check my current usage statistics

Note: This is my first Azure AI service. Please explain what I'm creating.
```

---

#### Prompt 2.2: Vision API Integration - Basics

```
I have Azure AI Vision set up with:
- Endpoint: [your-vision-endpoint]
- API Key: [your-vision-key]

I need a Python script that:
1. Takes an image URL or local file path as input
2. Calls Azure AI Vision API to extract:
   - Tags (objects detected in the image)
   - Caption (natural language description)
   - Categories
3. Prints results in a readable format
4. Works with both URLs and local files

Please provide:
- Complete code with the latest azure-ai-vision-imageanalysis SDK (not the deprecated SDK)
- How to handle both URL and file inputs in the same script
- Error handling for:
  * Invalid API credentials
  * Unsupported image formats
  * Network timeout issues
  * API rate limit exceeded
- Sample output format (pretty-printed JSON or formatted text)

Test image URL you can use: 
https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png

My Python version: [3.11 or specify]
```

---

#### Prompt 2.3: Batch Image Analysis

```
I have Vision API working for single images. Now I need to:

1. Analyze multiple images from a local folder
2. Save results to a JSON file with this structure:
   ```json
   {
     "filename.jpg": {
       "tags": ["tag1", "tag2"],
       "caption": "description",
       "analyzed_at": "timestamp"
     }
   }
   ```
3. Handle API rate limits (5,000/month on free tier)
4. Add retry logic if API fails temporarily
5. Show progress for batch processing

My setup:
- Vision endpoint: [your-endpoint]
- Vision key: [your-key]
- Image folder: [path-to-folder]

Please provide:
- Python script for batch processing
- Rate limiting logic (don't exceed 20 calls/minute)
- Progress bar using tqdm library
- How to resume if script crashes mid-batch
- Output JSON file example
```

---

### Module 3: Azure AI Search

#### Prompt 3.1: Create Search Service

```
I need to create an Azure AI Search service on the FREE tier for my student project.

Current setup:
- Resource Group: image-search-rg
- Region: Central India
- Important: FREE tier only allows 1 search service per subscription

Please provide:
1. CLI command to create the search service (with unique name generation)
2. How to get the admin API key
3. How to get the query API key (read-only)
4. How to verify it's created successfully
5. Free tier limitations:
   - Maximum storage
   - Maximum documents
   - Maximum indexes
   - Query rate limits

If creation fails, show me:
- How to check if I already have a free search service in my subscription
- How to list all search services across all resource groups
- How to delete an existing one if needed (and understand the consequences)

Expected output: Service endpoint URL and admin key
```

---

#### Prompt 3.2: Create Search Index Schema

```
I have Azure AI Search service created:
- Service Name: [your-search-service-name]
- Admin Key: [your-admin-key]
- Endpoint: https://[service-name].search.windows.net

I need to create a search index for images with these fields:

**Required Fields:**
- `id` (string, unique identifier, KEY field)
- `filename` (string, searchable)
- `tags` (collection of strings, searchable)
- `caption` (string, searchable)
- `url` (string, not searchable, just stored)
- `uploaded_at` (datetime)

**Optional Fields (for Phase 3):**
- `user_id` (string, filterable for multi-user support)

Please provide:
1. Python code using azure-search-documents SDK (version 11.4+) to create this index
2. Proper field definitions with:
   - Correct data types
   - Searchable vs filterable vs sortable attributes
   - Which fields should be retrievable
3. How to verify the index was created successfully
4. How to view the index schema via CLI or Python
5. How to delete and recreate if I need to change the schema

Index name: "images-index"

Note: Explain what "searchable" vs "filterable" means in simple terms.
```

---

#### Prompt 3.3: Index Documents (Upload Data)

```
I have a search index created and need to upload test documents.

My search setup:
- Endpoint: [your-search-endpoint]
- Index Name: images-index
- Admin Key: [your-admin-key]

I need Python code to:

1. **Upload sample documents** (at least 5 for testing):
   ```python
   [
     {
       "id": "1",
       "filename": "dog_park.jpg",
       "tags": ["dog", "outdoor", "grass", "animal"],
       "caption": "A golden retriever playing in the park",
       "url": "https://mystorage.blob.core.windows.net/images/dog_park.jpg",
       "uploaded_at": "2024-01-15T10:30:00Z"
     },
     # ... more documents
   ]
   ```

2. **Verify upload** by counting total documents

3. **Handle upload errors**:
   - Document too large
   - Invalid field types
   - Duplicate IDs

Please provide:
- Complete Python code for uploading documents
- Code to upload documents in batches (if many)
- How to update existing documents
- How to delete documents by ID
- How to clear the entire index (for testing)

Expected output: Confirmation that X documents were indexed successfully
```

---

#### Prompt 3.4: Search and Query Documents

```
I have documents indexed in Azure AI Search. Now I need to test different search queries.

My setup:
- Search endpoint: [your-endpoint]
- Index: images-index
- Query Key: [your-query-key]

I need Python code to perform these searches:

1. **Simple text search**: Search for "dog" in all searchable fields
2. **Tag-specific search**: Find images with specific tags
3. **Caption search**: Search within captions only
4. **Top N results**: Get top 10 results
5. **Faceted search**: Group results by tags
6. **Filtered search**: (for Phase 3) Filter by user_id

For each search, I need:
- The search query code
- How to format and display results nicely
- Result ranking/scoring explanation
- How to handle "no results found"

Please provide:
- Complete Python search client code
- Different query examples
- How to pretty-print search results
- Explanation of search scores/relevance

Test queries:
- "dog playing outdoor"
- "sunset"
- Tags containing "animal"
```

---

## PHASE 2 — WEB APP (Week 2)

### Module 4: Flask Web App

#### Prompt 4.1: Flask Project Structure Setup

```
I'm building a Flask web app for my Azure image search project. I need help setting up the complete project structure.

Requirements:

1. **Folder structure** for:
   - Flask app files
   - HTML templates
   - Static files (CSS, JS)
   - Configuration files

2. **requirements.txt** with all needed packages:
   - Flask
   - Azure Storage Blob SDK
   - Azure AI Vision SDK
   - Azure Search Documents SDK
   - Azure Cosmos DB SDK (for Phase 3)
   - python-dotenv for environment variables
   - Any other dependencies

3. **.env.template** file for all Azure credentials:
   - Storage connection string
   - Vision endpoint and key
   - Search endpoint and key
   - (Cosmos DB for later)

4. **.gitignore** to avoid committing:
   - .env file
   - __pycache__
   - Virtual environment
   - OS-specific files

5. **README.md** with setup instructions

Please provide:
- Complete folder structure diagram
- Full requirements.txt with specific versions
- .env.template with all variables
- .gitignore file contents
- README.md with setup steps

My current Azure services:
- Storage Account: [your-storage-name]
- Vision Service: [your-vision-name]
- Search Service: [your-search-name]
```

---

#### Prompt 4.2: Flask App - Upload Functionality

```
I need a Flask web application with image upload functionality.

**REQUIREMENTS:**

**Backend (app.py):**
1. Route: `POST /upload`
2. Accept image file upload (jpg, png, gif only)
3. Upload image to Azure Blob Storage
4. Call Azure AI Vision API to analyze the image
5. Index the results in Azure AI Search
6. Return tags and caption as JSON response

**Frontend (templates/index.html):**
1. File upload form with:
   - File input (accept images only)
   - Upload button
   - Preview selected image before upload
2. JavaScript to:
   - Send file via fetch/AJAX
   - Display progress during upload
   - Show results (tags and caption) after upload
   - Handle errors gracefully

**Features:**
- Client-side image validation (file type, size < 5MB)
- Server-side validation
- Loading spinner during processing
- Error messages if upload fails
- Success message with extracted data

My Azure services (from .env):
- Storage connection string: STORAGE_CONNECTION_STRING
- Storage container: images
- Vision endpoint: VISION_ENDPOINT
- Vision key: VISION_KEY
- Search endpoint: SEARCH_ENDPOINT
- Search key: SEARCH_KEY
- Search index: images-index

Please provide:
- Complete app.py with upload route
- Complete index.html with upload form
- CSS for basic styling (inline is fine)
- JavaScript for async upload
- Error handling for all Azure services
- How to test locally on localhost:5000

Expected workflow: User selects image → uploads → sees tags and caption displayed
```

---

#### Prompt 4.3: Flask App - Search Functionality

```
I need to add search functionality to my Flask app to query the Azure AI Search index.

**REQUIREMENTS:**

**Backend (app.py):**
1. Route: `GET /search?q=<query>`
2. Query Azure AI Search with user's search term
3. Return top 10 results
4. Handle empty queries and no results

**Frontend (templates/search.html):**
1. Search bar at the top
2. Display results in a responsive grid (3 columns on desktop, 1 on mobile)
3. Each result card shows:
   - Image thumbnail (from blob URL)
   - Filename
   - Caption
   - Tags as colored badges
4. "Back to upload" link
5. Show "No results found" if query returns nothing

**Styling:**
- Modern, clean design
- Responsive grid layout
- Card-based design for results
- Hover effects on cards
- Mobile-friendly

**Search Features:**
- Search across tags and captions
- Highlight search terms in results (optional)
- Show result count
- Handle special characters in query

My setup:
- Search endpoint: [from .env]
- Search index: images-index
- Search key: [from .env]

Please provide:
- Updated app.py with /search route
- Complete search.html template
- CSS for responsive grid layout (can be inline)
- How to handle URL encoding for search queries
- Example search queries to test with

Test data: Assume I have images indexed with tags like "dog", "outdoor", "sunset", "city"
```

---

#### Prompt 4.4: Local Testing and Debugging

```
I have my Flask app ready with these files:
- app.py (upload and search routes)
- templates/index.html (upload page)
- templates/search.html (search results)
- .env (with all Azure credentials filled in)
- requirements.txt

I need complete instructions to:

1. **Set up Python virtual environment**:
   - Create venv
   - Activate it (commands for Windows/Mac/Linux)
   - Install dependencies

2. **Configure environment**:
   - Load .env file properly
   - Verify all Azure connections work

3. **Run Flask app locally**:
   - Start development server
   - Enable debug mode
   - Access at localhost:5000

4. **Test upload workflow**:
   - Upload a test image
   - Verify it appears in Blob Storage
   - Check if Vision API extracts tags
   - Confirm it's indexed in Search
   - See results display correctly

5. **Test search workflow**:
   - Search for uploaded image by tag
   - Test various search queries
   - Verify results display correctly

6. **Debug common issues**:
   - Import errors
   - Azure connection failures
   - Environment variables not loading
   - CORS issues (if using fetch)

My system:
- OS: [Windows/Mac/Linux]
- Python version: [3.11 or specify]
- Have Azure CLI installed: [Yes/No]

Please provide:
- Complete setup commands for my OS
- Virtual environment creation and activation
- How to run Flask in debug mode
- Test checklist with expected outputs
- Common errors and their solutions
- How to view Flask logs for debugging
```

---

### Module 5: Deploy to Azure App Service

#### Prompt 5.1: Create Azure App Service

```
I need to deploy my Flask app to Azure App Service using the FREE tier (F1).

**Current setup:**
- Resource Group: image-search-rg
- Region: Central India
- Python version: 3.11
- Flask app is working locally

**Requirements:**

1. Create App Service Plan with:
   - F1 (Free) tier
   - Linux OS
   - Central India region

2. Create Web App with:
   - Unique name (suggest naming pattern)
   - Python 3.11 runtime
   - Linked to the App Service Plan above

3. Configure environment variables:
   - All settings from my .env file
   - Set them in App Service configuration (not deployed in code)

4. Enable application logging

My .env variables to configure:
```
STORAGE_CONNECTION_STRING=...
STORAGE_CONTAINER_NAME=images
VISION_ENDPOINT=...
VISION_KEY=...
SEARCH_ENDPOINT=...
SEARCH_KEY=...
SEARCH_INDEX_NAME=images-index
```

Please provide:
- All Azure CLI commands step-by-step
- How to generate unique app name
- How to set multiple environment variables efficiently
- How to verify the app service is created and configured
- How to check the app's default URL

**Important:** Don't deploy code yet - just create the infrastructure.

Expected output: App Service URL like https://[unique-name].azurewebsites.net
```

---

#### Prompt 5.2: Prepare and Deploy Flask App

```
I have an App Service created and ready. Now I need to deploy my Flask app.

**App details:**
- App Name: [your-app-service-name]
- Resource Group: image-search-rg
- URL: https://[your-app].azurewebsites.net

**My project structure:**
```
image-search-app/
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── search.html
├── static/ (if any CSS/JS files)
├── .env (should NOT be deployed)
└── .gitignore
```

**I need help with:**

1. **Prepare for deployment**:
   - Create a deployment ZIP file
   - Exclude files (.env, .git, __pycache__, venv)
   - Include only necessary files

2. **Configure startup**:
   - Does App Service need a startup command?
   - Any gunicorn configuration needed?
   - Port configuration (App Service uses PORT env variable)

3. **Deploy**:
   - CLI command to deploy via ZIP
   - Alternative: Deploy from local Git
   - How to monitor deployment progress

4. **Post-deployment**:
   - How to verify app is running
   - Access the deployed URL
   - View deployment logs

Please provide:
- Commands to create deployment package (for Windows/Mac/Linux)
- Deployment CLI commands
- Startup command if needed
- How to verify deployment succeeded
- First troubleshooting steps if site doesn't load

My OS: [Windows/Mac/Linux]
```

---

#### Prompt 5.3: Debug Deployed Application

```
My Flask app is deployed to Azure App Service but I'm encountering issues.

**App details:**
- App URL: https://[your-app].azurewebsites.net
- Resource Group: image-search-rg
- App Name: [your-app-name]

**Current issue:**
[Describe your specific issue, for example:]
- "Getting HTTP 500 error when accessing the site"
- "Upload page loads but upload fails"
- "Search functionality returns errors"
- "Blank white page"
- "Application logs show [specific error message]"

**I need help with:**

1. **View logs**:
   - How to stream application logs in real-time
   - How to download logs for analysis
   - Enable detailed error messages

2. **Verify configuration**:
   - Check all environment variables are set correctly
   - Verify Flask is starting properly
   - Check Python version is correct

3. **Test connections**:
   - Verify app can connect to Storage Account
   - Test Vision API connectivity
   - Test Search service connectivity
   - Check Cosmos DB connection (if using)

4. **Common issues**:
   - Import errors in production
   - Static files not loading
   - CORS issues
   - Timeout errors
   - Memory limits

5. **Performance checks**:
   - App startup time
   - Response times
   - Memory usage on F1 tier

Please provide:
- CLI commands to view/stream/download logs
- How to check environment variables are loaded
- How to test each Azure service connection separately
- Debugging checklist for Flask on App Service
- How to restart the app service
- Performance monitoring tips

**My current error message (if any):**
[Paste exact error message here]
```

---

#### Prompt 5.4: App Service Custom Domain & HTTPS

```
My Flask app is working on the default azurewebsites.net URL. I want to:

1. **Understand HTTPS**: 
   - Is HTTPS enabled by default on azurewebsites.net?
   - Do I need to do anything for SSL?

2. **Custom domain (optional)**:
   - How to add a custom domain (if I have one)
   - DNS configuration needed
   - SSL certificate for custom domain

3. **App Service features**:
   - Enable CORS if needed for API access
   - Set up health check endpoint
   - Configure session affinity

App details:
- App Name: [your-app-name]
- Current URL: https://[your-app].azurewebsites.net
- Resource Group: image-search-rg

Please provide:
- Verification that HTTPS is working
- How to test SSL certificate
- Custom domain configuration (if I provide domain name)
- CORS configuration via CLI
- Best practices for production Flask app on Azure

Note: I'm on student free tier, so focus on free options only.
```

---

## PHASE 3 — ADVANCED MODULES (Week 3)

### Module 6: Azure AD B2C Authentication

#### Prompt 6.1: Azure AD B2C Tenant Creation

```
I need to add user authentication to my image search app using Azure AD B2C so that:
- Users can sign up with email and password
- Users can log in
- Each user only sees their own uploaded images

**Context:**
- This is for my student project
- First time using Azure AD B2C
- Need simplest possible setup
- Using Azure Student free tier

**Since B2C tenant creation requires Azure Portal, I need:**

1. **Portal walkthrough**:
   - Step-by-step guide to create B2C tenant
   - What to name it (naming conventions)
   - Which region to choose
   - How to link it to my Azure subscription

2. **User flow creation**:
   - Create "Sign up and sign in" user flow
   - Configure email/password authentication
   - What settings to choose for student project
   - Custom branding (optional)

3. **App registration**:
   - Register my Flask web app in B2C
   - Configure redirect URIs (for localhost and Azure)
   - Get Client ID and Client Secret
   - Required API permissions

4. **Testing**:
   - How to test the user flow in portal
   - Create a test user account
   - Verify authentication works

Please provide:
- Detailed portal steps (describe what I'll see)
- Screenshots description or step numbers
- What values to save (tenant name, client ID, etc.)
- Common mistakes to avoid
- How to verify setup is complete

Expected output:
- Tenant name: [yourname].onmicrosoft.com
- Client ID: [guid]
- Client Secret: [secret]
- User flow name: B2C_1_signupsignin1
```

---

#### Prompt 6.2: Integrate B2C with Flask App

```
I have Azure AD B2C configured:
- Tenant name: [your-tenant].onmicrosoft.com
- Client ID: [your-client-id]
- Client Secret: [your-client-secret]
- User flow: B2C_1_signupsignin1
- Redirect URI configured for: http://localhost:5000/redirect and https://[your-app].azurewebsites.net/redirect

I need to integrate this with my Flask app.

**Requirements:**

1. **Install MSAL** (Microsoft Authentication Library):
   - Add to requirements.txt
   - Import and configure in Flask

2. **Add authentication routes**:
   - `/login` - Redirect to B2C login page
   - `/redirect` - Handle callback from B2C
   - `/logout` - Clear session and logout

3. **Update UI**:
   - Add "Sign In" button (show when not authenticated)
   - Add "Logout" button (show when authenticated)
   - Display logged-in username
   - Protect upload page (require login)

4. **Session management**:
   - Store user info in Flask session
   - Get user ID/email from B2C token
   - Maintain session across requests
   - Handle session expiry

5. **Configuration**:
   - Add B2C settings to .env file
   - Configure MSAL client properly

My current app.py has:
- Upload route at `/upload`
- Search route at `/search`
- Index page at `/`

Please provide:
- Updated requirements.txt with MSAL
- Complete authentication code for app.py
- B2C configuration object
- Updated HTML templates with login/logout buttons
- How to extract user information from token
- How to test locally before deploying

Environment variables to add:
```
B2C_TENANT_NAME=[your-tenant]
B2C_CLIENT_ID=[your-client-id]
B2C_CLIENT_SECRET=[your-client-secret]
B2C_SIGN_UP_SIGN_IN_POLICY=B2C_1_signupsignin1
```

Expected behavior: User must login before uploading images
```

---

#### Prompt 6.3: Multi-User Data Isolation

```
I have B2C authentication working in my Flask app. Now I need to ensure each user only sees their own images.

**Current situation:**
- Users can log in via B2C
- User ID is available in session after login
- All images are currently visible to everyone

**Requirements:**

1. **Update data model**:
   - Add `user_id` field to all image documents
   - Store logged-in user's ID when they upload

2. **Modify upload flow**:
   - Get user_id from B2C session
   - Include user_id when saving to Cosmos DB
   - Include user_id when indexing in Azure Search

3. **Modify search flow**:
   - Filter search results by user_id
   - Only show images uploaded by logged-in user
   - Handle case when user has no images

4. **Update search index schema**:
   - Add user_id field (string, filterable)
   - Recreate index if needed
   - Reindex existing data with user_id

My current setup:
- Flask app with B2C login working
- User ID available in session as: `session['user']['oid']`
- Search index schema: id, filename, tags, caption, url, uploaded_at
- Cosmos DB container: metadata (partition key: user_id)

Please provide:
- How to extract user_id from B2C token
- Updated upload route to include user_id
- Updated search route with user_id filter
- Updated search index schema (Python code)
- How to filter Azure Search results by user_id
- Migration script if I have existing data

Expected behavior:
- User A uploads image → only User A can see it in search
- User B uploads image → only User B can see it in search
```

---

### Module 7: Cosmos DB Integration

#### Prompt 7.1: Create Cosmos DB Account

```
I need to add Azure Cosmos DB to my project to store detailed image metadata.

**Requirements:**
- Use SERVERLESS mode (important for free tier!)
- Database name: imagedb
- Container name: metadata
- Partition key: /user_id (for efficient multi-user queries)
- Region: Central India
- Resource Group: image-search-rg

**I need:**

1. **Create Cosmos DB account**:
   - CLI command for serverless mode
   - Unique account name generation
   - Understand serverless vs provisioned throughput

2. **Create database and container**:
   - Create "imagedb" database
   - Create "metadata" container with /user_id partition key
   - Understand partition key selection

3. **Get credentials**:
   - Get connection endpoint
   - Get primary key
   - Understand connection strings

4. **Verify setup**:
   - Check account is created
   - Verify serverless mode
   - Check database and container exist

5. **Cost monitoring**:
   - Understand serverless billing (Request Units)
   - How to monitor RU consumption
   - Stay within free tier limits

Please provide:
- All CLI commands step-by-step
- How to verify each step
- Explanation of serverless pricing
- How to check costs/usage
- What to do if I hit free tier limits

Expected output:
- Cosmos endpoint: https://[account-name].documents.azure.com:443/
- Primary key: [key]
- Database: imagedb
- Container: metadata

Note: I'm on Azure Student free tier with $100 credit.
```

---

#### Prompt 7.2: Cosmos DB Python Integration

```
I have Cosmos DB set up:
- Account name: [your-cosmos-account]
- Endpoint: [your-cosmos-endpoint]
- Primary key: [your-cosmos-key]
- Database: imagedb
- Container: metadata
- Partition key: /user_id

I need Python code to perform CRUD operations on image metadata.

**Document schema:**
```json
{
  "id": "unique-guid",
  "user_id": "user-123-from-b2c",
  "filename": "sunset.jpg",
  "tags": ["outdoor", "sky", "sunset"],
  "caption": "A beautiful sunset over the ocean",
  "url": "https://storage.blob.core.windows.net/images/sunset.jpg",
  "uploaded_at": "2024-01-15T10:30:00Z",
  "file_size": 2048576,
  "dimensions": {"width": 1920, "height": 1080}
}
```

**I need Python code for:**

1. **Connect to Cosmos DB**:
   - Create client with endpoint and key
   - Get database and container references

2. **CREATE - Insert document**:
   - Add new image metadata
   - Handle duplicate ID errors
   - Auto-generate timestamp

3. **READ - Query documents**:
   - Get all images for a specific user_id
   - Get single document by ID
   - Query by tags
   - Sort by uploaded_at (newest first)

4. **UPDATE - Modify document**:
   - Update tags or caption
   - Patch operation (modify specific fields)

5. **DELETE - Remove document**:
   - Delete by ID and user_id (partition key)
   - Handle "not found" errors

6. **Batch operations**:
   - Insert multiple documents efficiently

Please provide:
- Complete Python code for all CRUD operations
- Error handling for each operation
- How to use partition key efficiently (to minimize RU costs)
- Example queries with expected results
- Best practices for Cosmos DB in serverless mode

SDK version: azure-cosmos 4.5+
```

---

#### Prompt 7.3: Integrate Cosmos DB with Flask

```
I need to integrate Cosmos DB into my Flask app as the primary metadata store.

**Current workflow:**
1. User uploads image
2. Image → Blob Storage
3. Vision API analyzes
4. Results → Azure Search index only

**New workflow needed:**
1. User uploads image
2. Image → Blob Storage
3. Vision API analyzes
4. Save to Cosmos DB (primary store)
5. Also index in Azure Search (for fast querying)

**Requirements:**

1. **Update /upload route**:
   - After Vision API analysis, save to Cosmos DB first
   - Then index in Search
   - Handle errors (what if Cosmos DB fails but Search succeeds?)
   - Return document ID to user

2. **Update /search route**:
   - Query Azure Search for matching images
   - Fetch full details from Cosmos DB using document IDs
   - Display combined results
   - Handle case where document is in Search but not Cosmos DB

3. **Add /my-images route**:
   - Show all images for logged-in user
   - Query Cosmos DB directly (filtered by user_id)
   - Display as gallery
   - Sort by upload date (newest first)

4. **Add /delete route**:
   - Delete image metadata from Cosmos DB
   - Also delete from Search index
   - Also delete blob from Storage
   - Require user authentication

My current app.py has:
- B2C authentication working
- Upload route with Vision API
- Search route with Azure Search
- User ID available in session

Environment variables to add:
```
COSMOS_ENDPOINT=[your-endpoint]
COSMOS_KEY=[your-key]
COSMOS_DATABASE_NAME=imagedb
COSMOS_CONTAINER_NAME=metadata
```

Please provide:
- Updated app.py with Cosmos DB client initialization
- Modified /upload route
- Modified /search route
- New /my-images route
- New /delete route
- Error handling strategy
- How to test locally

Transaction order: Cosmos DB → Search Index (so Cosmos DB is source of truth)
```

---

### Module 8: Azure Functions Auto-Processing

#### Prompt 8.1: Create Azure Function App

```
I need to create an Azure Function that automatically processes images when uploaded to Blob Storage.

**Goal:**
When anyone uploads an image directly to Blob Storage (not via web app), automatically:
1. Detect the new upload (blob trigger)
2. Analyze with Vision API
3. Save metadata to Cosmos DB
4. Index in Azure Search

**Requirements:**

1. **Create storage account for Functions runtime**:
   - Functions needs its own storage account (separate from image storage)
   - Standard_LRS, Central India

2. **Create Function App**:
   - Consumption plan (serverless, free tier)
   - Python 3.11 runtime
   - Linux OS
   - Central India region

3. **Install Azure Functions Core Tools locally**:
   - I need to develop the function locally first
   - Instructions for my OS

My setup:
- Resource Group: image-search-rg
- Region: Central India
- Existing image storage account: [image-storage-name]
- OS: [Windows/Mac/Linux]

Please provide:
1. CLI commands to create function storage account
2. CLI commands to create Function App
3. How to install Functions Core Tools on [my OS]
4. How to verify function app is created
5. Understand consumption plan pricing (free tier limits)

Expected output:
- Function App URL: https://[func-name].azurewebsites.net
- New storage account for Functions runtime

Note: Do NOT create the function code yet - just the infrastructure.
```

---

#### Prompt 8.2: Create Blob Trigger Function Locally

```
I have Function App infrastructure ready. Now I need to create the actual function locally.

**Function requirements:**

**Trigger:** Blob Storage trigger
- Storage account: [image-storage-account-name]
- Container: images
- Trigger on: New blob uploads

**Function logic:**
1. Get blob name and URL
2. Call Azure AI Vision API to analyze
3. Extract tags and caption
4. Save to Cosmos DB with:
   ```json
   {
     "id": "blob-name-guid",
     "user_id": "auto-upload",
     "filename": "blob-name",
     "tags": [...],
     "caption": "...",
     "url": "blob-url",
     "uploaded_at": "timestamp"
   }
   ```
5. Index in Azure Search
6. Log success/failure

**I need help with:**

1. **Initialize Functions project**:
   - Create new Functions project locally
   - Choose Python template
   - Project structure

2. **Create blob trigger**:
   - Generate blob trigger function
   - Configure trigger settings
   - Understand function.json (if needed)

3. **Write function code**:
   - Complete function_app.py
   - Import Azure SDKs
   - Connect to Vision API
   - Connect to Cosmos DB
   - Connect to Search
   - Error handling and logging

4. **Configure local settings**:
   - local.settings.json with all connection strings
   - Environment variables needed

5. **Test locally**:
   - How to run Functions locally
   - How to trigger it (upload test blob)
   - View function logs

My Azure resources:
- Function App: [func-app-name]
- Image Storage: [storage-name]
- Vision endpoint: [endpoint]
- Cosmos endpoint: [endpoint]
- Search endpoint: [endpoint]

Please provide:
- Commands to initialize Functions project
- Complete function_app.py code
- requirements.txt for the function
- local.settings.json template
- How to test locally before deploying

OS: [Windows/Mac/Linux]
Azure Functions Core Tools version: [run: func --version]
```

---

#### Prompt 8.3: Deploy and Configure Azure Function

```
I have my Azure Function working locally. Now I need to deploy it to Azure.

**My function:**
- Blob trigger on "images" container
- Calls Vision API, saves to Cosmos DB, indexes in Search
- Tested locally and works

**Function App details:**
- Name: [your-function-app-name]
- Resource Group: image-search-rg

**I need to:**

1. **Configure Function App settings**:
   - Set all environment variables (connection strings, endpoints, keys)
   - Configure blob trigger connection
   - Enable application insights (for logging)

2. **Deploy function**:
   - Deploy from local to Azure
   - Verify deployment succeeded
   - Check function is recognized

3. **Test in Azure**:
   - Upload test image to blob storage
   - Verify function triggers automatically
   - Check if metadata is saved to Cosmos DB
   - Check if indexed in Search
   - View function execution logs

4. **Monitor and debug**:
   - View live log stream
   - Check function execution history
   - Debug if function doesn't trigger
   - Debug if function fails during execution

**Environment variables to configure:**
```
AzureWebJobsStorage=[function-runtime-storage]
STORAGE_ACCOUNT_NAME=[image-storage-name]
STORAGE_CONNECTION_STRING=[image-storage-connection]
VISION_ENDPOINT=[endpoint]
VISION_KEY=[key]
COSMOS_ENDPOINT=[endpoint]
COSMOS_KEY=[key]
COSMOS_DATABASE_NAME=imagedb
COSMOS_CONTAINER_NAME=metadata
SEARCH_ENDPOINT=[endpoint]
SEARCH_KEY=[key]
SEARCH_INDEX_NAME=images-index
```

Please provide:
- CLI commands to set all environment variables efficiently
- Deploy command (func azure functionapp publish)
- How to verify deployment
- How to manually trigger the function for testing
- How to view logs in real-time
- How to check function execution history
- Debugging steps if function doesn't trigger
- Common errors and solutions

Expected behavior: Upload image → Function auto-runs → Metadata in Cosmos DB and Search
```

---

#### Prompt 8.4: End-to-End Workflow Testing

```
I have the complete system deployed:
- Flask Web App on App Service: [web-app-url]
- Azure Function for auto-processing: [function-name]
- Cosmos DB: [cosmos-account]
- Azure Search: [search-service]
- Blob Storage: [storage-account]
- B2C Authentication configured

I need to test both workflows work correctly.

**WORKFLOW 1 - Manual upload via Web App:**
1. User logs in via B2C
2. User uploads image via website
3. Image saved to Blob Storage
4. Vision API analyzes
5. Metadata saved to Cosmos DB (with user_id)
6. Indexed in Azure Search
7. User searches and finds their image

**WORKFLOW 2 - Auto-processing via Function:**
1. Upload image directly to Blob Storage (via CLI or Storage Explorer)
2. Azure Function automatically triggers
3. Vision API analyzes
4. Metadata saved to Cosmos DB (user_id = "auto-upload")
5. Indexed in Azure Search
6. Image searchable on website

**I need:**

1. **Complete test plan**:
   - Step-by-step checklist for each workflow
   - Expected results at each step
   - How to verify each step succeeded

2. **CLI commands to verify**:
   - Check blob exists in storage
   - Query Cosmos DB for the document
   - Search Azure Search index
   - View Function execution logs

3. **Test both workflows**:
   - Upload via web app (as logged-in user)
   - Upload via CLI (to trigger function)
   - Search for both images
   - Verify user can only see their own images

4. **Performance testing**:
   - Upload 5 images via web app
   - Upload 5 images via CLI
   - Measure processing time
   - Check if everything completes

5. **Error scenarios**:
   - What if Vision API fails?
   - What if Cosmos DB is down?
   - What if Search service is unavailable?
   - How are errors logged?

My resource names:
- Storage Account: [name]
- Function App: [name]
- Web App: [name]
- Cosmos Account: [name]
- Search Service: [name]

Please provide:
- Complete testing checklist
- CLI commands for verification
- Expected outputs at each step
- How to troubleshoot if workflow fails
- Performance benchmarks to expect on free tier

Goal: Confirm both workflows work end-to-end without errors.
```

---

## GENERAL TROUBLESHOOTING PROMPTS

### 🔧 General Debugging Prompt

```
I'm encountering an error in my Azure AI Image Search project.

**Error details:**
```
[Paste exact error message here, including stack trace if available]
```

**Context:**
- Module I'm working on: [Module number and name, e.g., "Module 4 - Flask Web App"]
- What I was trying to do: [Describe the action, e.g., "Upload an image via the Flask web app"]
- Azure service involved: [Storage/Vision/Search/Cosmos/Functions/App Service/B2C]

**Code that failed:**
```python
[Paste the relevant code snippet]
```

**My environment:**
- Python version: [Run: python --version]
- OS: [Windows/Mac/Linux]
- Azure CLI version: [Run: az --version]
- Running locally or on Azure: [Local/Azure App Service]

**What I've already tried:**
- [List any troubleshooting steps you've attempted]

**My configuration (sanitized):**
- Resource Group: image-search-rg
- Region: Central India
- [List relevant resource names]

Please help me:
1. Understand what this error means in simple terms
2. Identify the root cause
3. Provide step-by-step solution
4. Verify the fix worked
5. Prevent this error in the future

If you need more information, please ask specific questions.
```

---

### 💰 Cost Monitoring Prompt

```
I'm on Azure Student free tier ($100 credit) and want to monitor my costs for this project.

**My deployed services:**
- Storage Account (Standard_LRS): [account-name]
- AI Vision (F0 - Free tier): [service-name]
- AI Search (Free tier): [service-name]
- Cosmos DB (Serverless): [account-name]
- App Service (F1 - Free tier): [app-name]
- Azure Function (Consumption plan): [function-name]
- Azure AD B2C: [tenant-name]

**I need help with:**

1. **Current usage and costs**:
   - Check how much credit I've used
   - See cost breakdown by service
   - Identify which services are consuming credit

2. **Set up alerts**:
   - Alert when I reach 50% of credit
   - Alert when I reach 80% of credit
   - Daily cost alerts

3. **Understand free tier limits**:
   - Which services are completely free?
   - What counts against my $100 credit?
   - What are the limits for each service?

4. **Optimize costs**:
   - Tips to stay within free tier
   - Which operations cost RUs in Cosmos DB?
   - How to minimize Vision API calls
   - App Service F1 limitations

5. **Cost projection**:
   - Estimate monthly cost for my usage
   - Will I stay within free tier?

Please provide:
- CLI commands to check current costs
- CLI commands to set up budget alerts
- Free tier limits table for each service
- Cost optimization tips for student projects
- What operations I should minimize

**My usage patterns:**
- Uploading [X] images per day
- [Y] Vision API calls per day
- [Z] searches per day
- [N] users

Goal: Stay within free tier and monitor costs proactively.
```

---

### 🧹 Resource Cleanup Prompt

```
I've completed my Azure AI Image Search project and want to clean up all resources to avoid any charges.

**My resource group:**
- Name: image-search-rg
- Region: Central India

**Services to delete:**
- Storage Accounts (2 total):
  * [image-storage-name] - for images
  * [function-storage-name] - for Functions runtime
- AI Vision: [vision-service-name]
- AI Search: [search-service-name]
- Cosmos DB: [cosmos-account-name]
- App Service + App Service Plan: [app-service-name]
- Azure Function App: [function-app-name]
- B2C tenant: [tenant-name].onmicrosoft.com (if separate)

**I need help with:**

1. **List everything first** (safety check):
   - List ALL resources in resource group
   - Check for any resources outside the resource group
   - Identify any hidden or associated resources

2. **Deletion strategy**:
   - What's the safest deletion order?
   - Can I delete the entire resource group at once?
   - Any resources that need special deletion steps?

3. **B2C tenant deletion**:
   - Can I delete the B2C tenant?
   - Is it separate from the resource group?
   - Steps to delete if it exists

4. **Verify complete cleanup**:
   - How to confirm everything is deleted
   - Check for orphaned resources
   - Ensure no ongoing charges

5. **Final cost check**:
   - Check final costs after deletion
   - Ensure no services are still running
   - Verify $0 ongoing charges

Please provide:
- CLI command to list all resources (for verification)
- Safe deletion commands (step-by-step)
- CLI command to delete entire resource group
- How to verify deletion succeeded
- How to check no orphaned resources remain
- Final cost verification command

**Important safety notes:**
- I want to see what will be deleted BEFORE actually deleting
- I understand deletion is permanent and data cannot be recovered
- I have backed up any important data (if needed)

**Option:** If you can provide:
1. A "dry run" command to see what would be deleted
2. The actual deletion command
3. Verification command

That would be ideal.

Goal: Complete cleanup with confidence that nothing is left running or charging.
```

---

### ⚡ Performance Optimization Prompt

```
My Azure image search app is working but experiencing performance issues.

**Current performance problems:**
- Upload takes [X] seconds (expected: < 5 seconds)
- Search results take [X] seconds to load (expected: < 2 seconds)
- Function processing takes [X] seconds (expected: < 10 seconds)
- Web app pages load slowly (expected: < 3 seconds)

**My setup:**
- Number of images: [count]
- Number of documents in Search index: [count]
- Number of records in Cosmos DB: [count]
- Region: Central India
- Using FREE tier for all services
- [X] concurrent users (if known)

**Services involved:**
- Storage Account: [name]
- AI Vision (F0): [name]
- AI Search (Free): [name]
- Cosmos DB (Serverless): [name]
- App Service (F1): [name]
- Function App (Consumption): [name]

**I need help optimizing:**

1. **Identify bottlenecks**:
   - Which step in my workflow is slowest?
   - Is it Azure services or my code?
   - Network latency issues?

2. **Vision API performance**:
   - Am I calling it efficiently?
   - Can I reduce API calls?
   - Batch processing optimization?

3. **Search performance**:
   - Index size vs free tier limits
   - Query optimization
   - Should I use filters instead of full-text search?

4. **Cosmos DB performance**:
   - Are my queries efficient?
   - Am I using partition keys correctly?
   - RU consumption per operation

5. **Flask app performance**:
   - Startup time on F1 tier
   - Are there cold start issues?
   - Can I cache anything?
   - Static file optimization

6. **Function performance**:
   - Cold start delays
   - Processing time for Vision API
   - Batch operations vs individual

**Current workflow timing (if known):**
```
Upload workflow:
- File upload to blob: [X]s
- Vision API call: [X]s  
- Cosmos DB write: [X]s
- Search indexing: [X]s
Total: [X]s

Search workflow:
- Azure Search query: [X]s
- Cosmos DB fetch: [X]s
- Render results: [X]s
Total: [X]s
```

Please provide:
- How to measure each step's performance
- Optimization recommendations for each service
- Code-level optimizations
- Configuration tweaks for free tier
- Caching strategies (if applicable)
- What performance is realistic on free tier

**Constraints:**
- Must stay on free tier (student project)
- Cannot upgrade to paid tiers
- Need to work within free tier limits

Goal: Optimize performance within free tier constraints.
```

---

### 🔐 Security Best Practices Prompt

```
I have my Azure image search app working. Now I want to review and improve security.

**My current setup:**
- Flask web app with B2C authentication
- User data stored in Cosmos DB
- Images in Blob Storage
- Deployed on Azure App Service

**Security concerns I have:**

1. **Credentials management**:
   - Are my connection strings safe in App Service settings?
   - Should I use Azure Key Vault instead?
   - How to rotate keys safely?

2. **Blob Storage security**:
   - Container access level is "private" - is this secure?
   - Should I use SAS tokens for blob URLs?
   - How to prevent unauthorized access to images?

3. **API keys protection**:
   - Vision API key - is it safe?
   - Search API admin key vs query key - which should I use where?
   - How to prevent key exposure in client-side code?

4. **User data privacy**:
   - Is user_id from B2C sufficient?
   - How to ensure users can't access other users' data?
   - GDPR compliance considerations (if applicable)?

5. **Input validation**:
   - Am I validating uploaded files properly?
   - Protection against malicious uploads?
   - File type and size restrictions?

6. **HTTPS/SSL**:
   - Is my app enforcing HTTPS?
   - Are all Azure service connections encrypted?

7. **CORS settings**:
   - Are my CORS settings too permissive?
   - Should I restrict origins?

8. **SQL injection / NoSQL injection**:
   - Are my Cosmos DB queries safe?
   - Search query injection protection?

**I need:**

1. **Security audit checklist**:
   - Review each security aspect
   - Identify vulnerabilities

2. **Recommendations**:
   - Quick fixes for critical issues
   - Best practices for student projects
   - What's essential vs nice-to-have on free tier

3. **Implementation help**:
   - How to implement Key Vault (if needed on free tier)
   - How to generate and use SAS tokens
   - How to enforce HTTPS
   - Input validation code

Please provide:
- Security checklist for my app
- Priority ranking (critical → nice-to-have)
- Step-by-step fixes for critical issues
- Code examples for security improvements
- How to test security (penetration testing basics)

**Note:** This is a student project but I want to follow security best practices.

Goal: Identify and fix security vulnerabilities while staying on free tier.
```

---

### 📊 Feature Enhancement Prompt

```
My Azure image search app is working with all core features. I want to add new functionality.

**Current features:**
- User authentication (B2C)
- Image upload
- Auto-tagging with Vision API
- Search by tags/caption
- Multi-user support (users see only their images)

**New feature I want to add:**
[Describe the feature you want, for example:]
- "Image similarity search - find visually similar images"
- "Bulk upload - upload multiple images at once"
- "Image editing - crop, resize before upload"
- "Sharing - allow users to share images via link"
- "Albums - organize images into collections"
- "Comments - add notes to images"
- "Image download - download original images"
- [Your custom feature idea]

**Requirements:**
- Should work within Azure Student free tier
- Use existing Azure services (or add free services)
- Integrate with current Flask app
- Maintain multi-user isolation

**I need help with:**

1. **Feature design**:
   - Is this feature feasible on free tier?
   - What Azure services are needed?
   - Database schema changes required?

2. **Implementation plan**:
   - Step-by-step implementation guide
   - Which files to modify (app.py, templates, etc.)
   - New routes needed?
   - Database migrations?

3. **Code implementation**:
   - Backend Flask code
   - Frontend HTML/JS code
   - Azure service integration
   - Testing approach

4. **Free tier considerations**:
   - Will this consume significant resources?
   - Any cost implications?
   - Performance impact?

**My current tech stack:**
- Flask backend
- HTML/JS frontend (no framework)
- Azure services: Storage, Vision, Search, Cosmos DB, Functions
- Python 3.11

Please provide:
- Feasibility assessment
- Architecture for the new feature
- Complete implementation code
- Testing plan
- Deployment steps
- Any new environment variables needed

Goal: Add [feature name] to my app while staying on free tier.
```

---

## 📚 Helpful Reference Prompts

### Azure CLI Reference Prompt

```
I need quick reference for common Azure CLI commands for my image search project.

Please provide a cheat sheet for:

1. **Resource Groups:**
   - List all resource groups
   - Create resource group
   - Delete resource group
   - View resources in a group

2. **Storage Accounts:**
   - List storage accounts
   - Get connection string
   - Get account key
   - List containers
   - List blobs in container
   - Upload blob
   - Download blob
   - Delete blob

3. **Cognitive Services (Vision):**
   - List cognitive services
   - Get API keys
   - Get endpoint
   - Check usage/quota

4. **Search Service:**
   - List search services
   - Get admin key
   - Get query key
   - List indexes

5. **Cosmos DB:**
   - List Cosmos accounts
   - Get connection details
   - Get keys
   - List databases
   - List containers

6. **App Service:**
   - List web apps
   - View app settings
   - Set environment variable
   - Restart app
   - View logs
   - Get deployment URL

7. **Functions:**
   - List function apps
   - View function list
   - Get function URL
   - View logs
   - Restart function app

8. **General:**
   - Set default subscription
   - Check current costs
   - List all resources
   - Check CLI version

Format: Command → Description → Example

Include common flags and parameters.
```

---

### Python SDK Quick Reference Prompt

```
I need a quick reference for the Azure Python SDKs used in my project.

Please provide code snippets for common operations:

1. **Azure Storage Blob (azure-storage-blob):**
   - Connect to storage account
   - Upload blob
   - Download blob
   - List blobs
   - Delete blob
   - Get blob properties
   - Generate SAS token

2. **Azure AI Vision (azure-ai-vision-imageanalysis):**
   - Create client
   - Analyze image from URL
   - Analyze image from file
   - Extract tags
   - Extract caption
   - Get categories
   - Handle errors

3. **Azure Search (azure-search-documents):**
   - Create search client
   - Create index
   - Upload documents
   - Update documents
   - Delete documents
   - Search with filter
   - Search with facets
   - Get document by ID

4. **Azure Cosmos DB (azure-cosmos):**
   - Create client
   - Get database/container
   - Create document
   - Read document
   - Query documents
   - Update document
   - Delete document
   - Batch operations

5. **MSAL (msal):**
   - Configure MSAL app
   - Initiate login flow
   - Handle redirect
   - Get user info from token
   - Logout

For each: Show imports, basic usage, and error handling.

Format as copy-paste ready code snippets.
```

---

## 🎓 Learning Resource Prompts

### Explain Azure Concepts Prompt

```
I'm working on my Azure image search project and want to understand some Azure concepts better.

**Concept I want to understand:**
[Choose one or more:]
- "Explain what Serverless means (Cosmos DB serverless, Function consumption plan)"
- "Explain Request Units (RUs) in Cosmos DB"
- "Explain the difference between Azure AD and Azure AD B2C"
- "Explain Azure regions and why region choice matters"
- "Explain the difference between Hot, Cool, and Archive blob storage"
- "Explain partition keys in Cosmos DB"
- "Explain Azure Search ranking and scoring"
- "Explain SAS tokens vs connection strings"
- [Your custom concept]

Please explain:
1. What it is in simple terms (I'm a student, not an Azure expert)
2. Why it matters for my project
3. How it relates to free tier / cost
4. Best practices for my use case
5. Common mistakes to avoid

**My context:**
- Building image search app
- Using Azure Student free tier
- Student project (not production)

Use analogies or real-world examples if helpful.
```

---

### Architecture Review Prompt

```
I want to review the overall architecture of my Azure image search project.

**Current architecture:**

```
User Browser
    ↓
Azure App Service (Flask)
    ↓
├── Azure AD B2C (Authentication)
├── Azure Blob Storage (Images)
├── Azure AI Vision (Image Analysis)
├── Azure Cosmos DB (Metadata)
└── Azure AI Search (Search Index)

Azure Function (Auto-processor)
    ↓
├── Blob Storage (Trigger)
├── Azure AI Vision
├── Cosmos DB
└── Azure Search
```

**I want to review:**

1. **Architecture quality**:
   - Is this a good design?
   - Any obvious flaws or anti-patterns?
   - Scalability considerations (even though on free tier)?

2. **Alternative designs**:
   - Could this be simpler?
   - Could this be more efficient?
   - What would a production version look like?

3. **Best practices**:
   - Am I following Azure best practices?
   - Any improvements for reliability?
   - Security architecture review?

4. **Data flow**:
   - Is my data flow logical?
   - Any redundant steps?
   - Potential bottlenecks?

5. **Free tier optimization**:
   - Am I using services efficiently?
   - Any services I could eliminate?
   - Cost-effective alternatives?

Please provide:
- Architecture assessment
- Suggested improvements
- Diagram of improved architecture (in text/ASCII)
- Explanation of changes
- Learning points

**Context:** This is my first full Azure project. I want to learn best practices.
```

---

## 💬 How to Chain Prompts Effectively

### Example Chaining Session:

```
Session Start: Module 1

[Paste Prompt 1.1]
→ AI responds with setup instructions
→ You execute the commands
→ Success!

Follow-up 1:
"Great! I've created the storage account. The connection string is very long. 
Is it safe to store it in a .env file? How should I organize my project 
to keep it secure?"

Follow-up 2:
"I've uploaded a test image and it worked! Can you show me how to add a 
progress bar to the upload script so I can see the upload status for large files?"

Follow-up 3:
"Perfect! Now I want to upload all images from my Downloads folder. Can you 
modify the script to process a folder recursively and skip non-image files?"

[Move to Prompt 1.2 when ready for next task]
```

---

## ✅ Final Checklist Prompt

```
I've completed my Azure AI Image Search project. I want a final checklist to ensure everything is working correctly.

**My deployed system:**
- Resource Group: image-search-rg
- Web App: [url]
- Function App: [name]
- All services deployed and configured

**Please provide a comprehensive checklist for:**

1. **Functionality testing:**
   - [ ] User can sign up via B2C
   - [ ] User can log in
   - [ ] Upload image via web app
   - [ ] Image appears in Blob Storage
   - [ ] Vision API extracts tags correctly
   - [ ] Metadata saved to Cosmos DB
   - [ ] Image indexed in Search
   - [ ] User can search and find image
   - [ ] User only sees their own images
   - [ ] Upload directly to blob triggers Function
   - [ ] Function processes and saves metadata
   - [ ] User can log out

2. **Performance testing:**
   - [ ] Upload completes in < 10 seconds
   - [ ] Search returns results in < 3 seconds
   - [ ] Function processes in < 15 seconds
   - [ ] Web app loads in < 5 seconds

3. **Security verification:**
   - [ ] HTTPS is enforced
   - [ ] API keys not exposed in client code
   - [ ] User isolation works (can't see others' images)
   - [ ] Blob container is private
   - [ ] Authentication required for uploads

4. **Cost monitoring:**
   - [ ] Check current Azure credit used
   - [ ] Verify all services are on free tier
   - [ ] No unexpected charges
   - [ ] Set up cost alerts

5. **Documentation:**
   - [ ] README.md with setup instructions
   - [ ] Document all environment variables
   - [ ] Architecture diagram
   - [ ] Known limitations documented

6. **Clean code:**
   - [ ] No hardcoded secrets
   - [ ] Error handling in place
   - [ ] Code is commented
   - [ ] .gitignore configured

Please also provide:
- CLI commands to verify each item
- What to do if any item fails
- Performance benchmarks for free tier

**Final question:** What should I showcase if presenting this project?
```

---

## 🎉 Project Completion Prompt

```
I've successfully completed my Azure AI Image Search project! 

**What I've built:**
- Full-stack web application with Azure services
- User authentication with Azure AD B2C
- Image upload and auto-tagging with AI Vision
- Searchable image database
- Serverless auto-processing with Azure Functions
- Multi-user support with data isolation

**Now I want to:**

1. **Document the project:**
   - Create a comprehensive README
   - Write a technical blog post
   - Create a demo video script
   - Portfolio description

2. **Prepare for presentation:**
   - Key achievements to highlight
   - Technical challenges overcome
   - Azure services used explanation
   - Demo flow script

3. **Calculate total learning:**
   - Azure services mastered: [list]
   - Skills learned: [list]
   - Code written: [estimate]
   - Time spent: [estimate]

4. **Next steps:**
   - What to learn next in Azure?
   - How to improve this project?
   - Other project ideas with similar stack?

5. **Shutdown or keep running:**
   - Should I keep it running?
   - How to show it to others without costs?
   - Create video demo for portfolio?

Please help me:
- Write a project README template
- Create a demo script (what to show, in what order)
- List key talking points for interviews
- Suggest improvements for version 2.0
- Recommend next Azure learning path

**My stats:**
- Duration: [X weeks]
- Lines of code: [estimate]
- Azure services used: [count]
- Free tier credit used: $[amount] of $100

**This is my first major Azure project - help me showcase it well!**
```

---

## 📖 End Note

These prompts are designed to be:
- ✅ **Self-contained**: Works with any AI assistant
- ✅ **Specific**: Includes your project context
- ✅ **Actionable**: Gets you concrete code and commands
- ✅ **Progressive**: Builds on previous modules
- ✅ **Comprehensive**: Covers development, deployment, debugging, and beyond

### How to Use This File:

1. **Bookmark this file** for easy reference
2. **Find your current module** in the table of contents
3. **Copy the entire prompt** (including context and questions)
4. **Fill in the [bracketed] placeholders** with your actual values
5. **Paste into your AI assistant** of choice
6. **Follow the instructions** you receive
7. **Come back for the next prompt** when ready

### Pro Tips:

- 💡 Keep a separate notes file with all your Azure resource names and connection strings
- 💡 Test commands in a non-production environment first
- 💡 Save successful AI responses for future reference
- 💡 Don't hesitate to ask follow-up questions
- 💡 Chain prompts for complex multi-step tasks

### Remember:

- Every prompt assumes you're on **Azure Student free tier**
- Always **replace placeholders** before submitting
- Use the **debugging prompt** when stuck
- **Cost monitoring** is your friend
- **Security** should never be an afterthought

---

**Happy building! 🚀**

If you complete this project, you'll have hands-on experience with:
- Azure App Service
- Azure Functions (Serverless)
- Azure Blob Storage
- Azure AI Vision
- Azure AI Search
- Azure Cosmos DB
- Azure AD B2C
- Python Flask
- REST APIs
- Cloud architecture
- DevOps (CI/CD basics)

That's a full Azure AI portfolio project! 🎓
