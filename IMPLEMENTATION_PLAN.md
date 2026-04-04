# Azure AI Image Search - Implementation Plan and Task List

## Project Goal
Build a student-friendly Azure AI image search application in 3 phases:
- Phase 1: Azure service setup and core AI pipeline
- Phase 2: Flask web app and deployment
- Phase 3: Authentication and multi-user data architecture

## Assumptions
- Azure Student subscription is active.
- Target region: Central India.
- Primary runtime: Python 3.11.
- Development OS: Windows (current environment).

## Naming Conventions
- Resource Group: `image-search-rg`
- Blob Container: `images`
- Search Index: `images-index`
- Cosmos DB Database: `imagedb`
- Cosmos DB Container: `metadata`

Use globally unique names where required:
- Storage account
- Azure AI Search service
- App Service app name

## High-Level Sequence
1. Create and verify Azure infrastructure (Storage -> Vision -> Search).
2. Build Python scripts for upload, analysis, indexing, and search.
3. Build Flask app for upload and search UX.
4. Deploy to Azure App Service (F1).
5. Add Azure AD B2C authentication.
6. Add Cosmos DB and multi-user data isolation.

---

## PHASE 1 - FOUNDATION (Week 1)

### Module 1: Azure Setup + Blob Storage
#### Objectives
- Install and validate Azure CLI access.
- Create storage resources.
- Upload one or more test images.

#### Tasks
- [x] Install Azure CLI and verify with `az version`.
- [x] Login with `az login` and set Student subscription.
- [x] Create resource group `image-search-rg`.
- [x] Create Storage Account (Standard_LRS, unique name).
- [x] Create private blob container `images`.
- [x] Retrieve storage key + connection string.
- [x] Store secrets safely in local `.env` (not committed).
- [x] Implement Python script to upload one image.
- [x] Extend script to upload all images from a folder.
- [x] Validate uploads by listing blobs.

#### Deliverables
- Storage account + container created.
- Working upload script with error handling.
- At least 3 images uploaded.

---

### Module 2: Azure AI Vision
#### Objectives
- Create Computer Vision service on free tier.
- Analyze image files/URLs for metadata.

#### Tasks
- [x] Create Azure AI Vision (Computer Vision, F0).
- [x] Get API key + endpoint and store in `.env`.
- [x] Verify service health and endpoint reachability.
- [x] Implement Python analyzer script for URL input.
- [x] Add support for local file input.
- [x] Extract and print tags, caption, categories.
- [x] Add robust API failure handling and retries (basic).
- [x] Test with Microsoft sample image URL.

#### Deliverables
- Vision service created and validated.
- Script producing readable metadata output.

---

### Module 3: Azure AI Search
#### Objectives
- Create free search service.
- Create index and test document retrieval.

#### Tasks
- [x] Create Azure AI Search service on free tier.
- [x] Confirm no conflicting free service in subscription.
- [x] Get admin key and endpoint.
- [x] Create `images-index` with required schema:
  - `id` (key)
  - `filename` (searchable)
  - `tags` (collection of strings, searchable)
  - `caption` (searchable)
  - `url` (retrievable)
  - `uploaded_at` (datetime)
- [x] Create script to upload sample documents (>=3).
- [x] Create script to query by tags and caption text.
- [x] Implement no-result handling in search output.

#### Deliverables
- Search service + index ready.
- End-to-end indexing + query scripts working.

---

## PHASE 2 - WEB APP (Week 2)

### Module 4: Flask Web App
#### Objectives
- Build upload + search UI and backend orchestration.

#### Tasks
- [x] Create Flask project structure.
- [x] Prepare `requirements.txt` with all dependencies.
- [x] Add `.env.template` for all service credentials.
- [x] Add `.gitignore` to protect secrets and local artifacts.
- [x] Build upload page (`index.html`) with image-only upload.
- [x] Build backend `POST /upload` route:
  - Upload to Blob Storage
  - Analyze via Vision
  - Index metadata in Azure AI Search
- [x] Return JSON response with tags/caption/errors.
- [x] Build `GET /search?q=` route.
- [x] Build `search.html` card grid for top 10 results.
- [x] Handle no-result and service-error states gracefully.
- [x] Local testing with virtual environment.

#### Deliverables
- Functional local Flask app.
- Upload and search flows working end-to-end.

---

### Module 5: Deploy to Azure App Service
#### Objectives
- Provision free infrastructure and deploy Flask app.

#### Tasks
- [ ] Create Linux App Service Plan (F1).
- [ ] Create Web App (Python 3.11, unique name).
- [ ] Configure app settings/environment variables.
- [ ] Build deployment zip excluding `.env`, `.git`, cache files.
- [ ] Deploy via ZIP deployment.
- [ ] Configure startup command if required.
- [ ] Validate app URL and health endpoint/page.
- [ ] Stream logs and resolve deployment/runtime errors.

#### Deliverables
- Public app URL live.
- Stable deployment with verified Azure integrations.

---

## PHASE 3 - ADVANCED MODULES (Week 3)

### Module 6: Azure AD B2C Authentication
#### Objectives
- Add user auth and protect upload routes.

#### Status: REVERTED - Module Ignored
- All B2C authentication code has been removed from the codebase.
- App has been rolled back to Module 5 state (anonymous usage).
- Upload and search routes are now public (no authentication required).
- This module is deprioritized and will not be implemented.

#### Deliverables
- None (module deferred indefinitely).

---

### Module 7: Cosmos DB Integration + Multi-user Isolation
#### Objectives
- Persist metadata with partitioning and optional user scoping.

#### Tasks
- [ ] Create Cosmos DB account (serverless).
- [ ] Create database `imagedb` and container `metadata`.
- [ ] Add Cosmos endpoint/key to `.env`.
- [ ] Update document schema to include optional `user_id` field (for future multi-user scenarios).
- [ ] On upload: persist metadata to Cosmos DB.
- [ ] On search: implement basic query logic.
- [ ] Update integration with current public upload/search (no authentication).
- [ ] Optional: Add `user_id` filtering if B2C is re-enabled later.

#### Status Note
- Module is now independent of B2C (Module 6 has been removed).
- Can be implemented with anonymous user tracking (session-based) if desired.

#### Deliverables
- Cosmos DB + Flask integration working for metadata persistence.

---

### Module 8: Azure Functions Auto-Processing
#### Objectives
- Automate image processing via Azure Functions.
- Process images uploaded directly to Blob Storage.

#### Tasks
- [x] Create storage account for Functions runtime.
- [x] Create Function App (Consumption plan, serverless).
- [x] Install Azure Functions Core Tools locally.
- [x] Create blob-triggered function.
- [x] Implement Vision API call within function.
- [x] Save metadata to Cosmos DB from function (if Module 7 exists).
- [x] Index results in Azure AI Search.
- [x] Deploy function to Azure.
- [x] Test with direct blob upload (via CLI or script).

#### Status Note
- Module is independent of B2C (Module 6 removed).
- Can integrate with public Flask app or standalone.
- Local Azure Functions scaffold has been added in `module8/`.
- Azure-side infrastructure is provisioned and function code is published.
- A direct blob upload test was executed to trigger the function.
- Function log streaming endpoint returned 404 in this environment, so trigger verification is currently based on successful deploy + trigger sync + test upload.
- Helper scripts added for local settings initialization and Function App publishing.
- Region policy blocked Central India for new resources, so Module 8 resources were provisioned in Southeast Asia.

#### Provisioned Resources (Module 8)
- Function Resource Group: `image-search-func-rg`
- Function Runtime Storage: `imgfunc26040402`
- Function App: `imgsearchfunc26040401`

#### Deliverables
- Serverless image processing pipeline.
- Automated metadata extraction and indexing for all uploads.

---

## Cross-Cutting Tasks
- [ ] Add structured logging for key operations.
- [ ] Centralize configuration loading from environment variables.
- [ ] Add input validation (file type, size).
- [ ] Add defensive error messages for all Azure calls.
- [ ] Document setup and run instructions in README.

## Suggested Milestones
- [x] Milestone A: Foundation scripts complete (end of Week 1).
- [x] Milestone B: Local web app complete (mid Week 2).
- [ ] Milestone C: Deployed app complete (end of Week 2).
- [ ] Milestone D: Auth + Cosmos multi-user complete (end of Week 3).
- [ ] Milestone E: Advanced automation complete (end of Week 3).

## Module Reference Guide

### Quick Links to Prompts
Each module in `azure-image-search-prompts.md` contains copy-paste prompts for AI assistance:
- **Module 1**: Prompts 1.1, 1.2, 1.3 (Setup, Upload Script, Verify)
- **Module 2**: Prompts 2.1, 2.2, 2.3 (Create Service, API Integration, Batch Analysis)
- **Module 3**: Prompts 3.1, 3.2, 3.3, 3.4 (Create Service, Index Schema, Upload Docs, Search)
- **Module 4**: Prompts 4.1, 4.2, 4.3, 4.4 (Setup, Upload Feature, Search Feature, Local Testing)
- **Module 5**: Prompts 5.1, 5.2, 5.3, 5.4 (Create App Service, Deploy, Debug, Custom Domain)
- **Module 6**: Prompts 6.1, 6.2, 6.3 (B2C Setup, Flask Integration, Data Isolation)
- **Module 7**: Prompts 7.1, 7.2, 7.3 (Create Cosmos, Python Integration, Flask Integration)
- **Module 8**: Prompts 8.1+ (Azure Functions, Blob Trigger)

## Next Action (Immediate)
**Module 6 (Azure AD B2C) has been reverted and removed from the codebase.**

Proceed with one of the following:

**Option A:** Complete Phase 2, Module 5 (Deploy to Azure App Service):
1. Resolve the SCM/Kudu timeout issue via GitHub Actions or FTPS deployment.
2. Deploy Flask app to public URL.
3. Test upload + search flows in production.

**Option B:** Continue with Phase 3 modules (Cosmos DB / Azure Functions):
1. Start Module 7 (Cosmos DB) for metadata persistence.
2. No authentication required; public upload/search flow.
3. Optionally add Module 8 (Azure Functions automation).

**Option C:** Re-enable B2C (if needed in future):
1. Recover B2C code from git history (previous commits).
2. Complete B2C tenant setup with proper admin role.
3. Integrate with current codebase once portal access restored.
