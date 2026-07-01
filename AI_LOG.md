# AI Collaboration Log

**AI Tooling Stack:** Anti-gravity (Primary LLM)

## Development Log & Prompts

### 1. Backend Core & Async Worker
**Goal:** Build a fast, non-blocking API to handle the pings without overcomplicating the infrastructure.

**Prompt Snippet:** 
> *"building a quick uptime monitor MVP. need a python fastapi backend using httpx. no db, just keep state in memory to keep it lightweight. need an endpoint to add a URL... make sure to auto add https:// if it's missing so the pinger doesn't choke..."*

**Course Corrections & Troubleshooting:**
* **Environment Setup:** Encountered an `externally-managed-environment` block on Linux when installing dependencies. Rather than bypassing system packages with `--break-system-packages`, I enforced standard Python isolation by wrapping the backend in a `venv` and adding appropriate `.gitignore` rules before committing.
* **Port Management:** Hit an `[Errno 98] Address already in use` error during Uvicorn testing due to a hanging background process on port 8000. Force-killed the TCP connection to free the port and ensure clean local orchestration moving forward.

### 2. Frontend UI & Dashboard
**Goal:** Deliver a lightweight, aesthetically polished UI without heavy build steps.

**Prompt Snippet:** 
> *"okay backend is solid. let's knock out the frontend now. skip react or any heavy build steps, just generate a single vanilla index.html... for the UI, i want to match a sleek fintech aesthetic..."*

**Course Corrections & Troubleshooting:**
* **CORS Middleware Integration:** During the frontend generation, the AI proactively identified that serving the UI statically would trigger Cross-Origin Resource Sharing (CORS) blocks when polling the backend API on port 8000. It successfully updated `backend/main.py` to inject FastAPI's `CORSMiddleware`, ensuring seamless decoupled testing prior to Docker network orchestration.

### 3. Containerization & Orchestration
**Goal:** Ensure the entire ecosystem spins up locally via a single `docker compose up` command.

**Prompt Snippet:** 
> *"this looks great. the frontend and backend are talking perfectly. let's wrap this up with the containerization. give me a simple Dockerfile for the python fastapi backend, a minimal Dockerfile using nginx for the static frontend, and the docker-compose.yml... expose the frontend on port 80 to my local host."*

**Course Corrections & Troubleshooting:**
* **Docker Port Conflicts:** Encountered `Bind for 0.0.0.0:8000 failed` during initial `docker compose up` testing due to zombie containers running in the background from earlier detached tests. Executed a hard teardown (`docker kill $(docker ps -q)` and `docker compose down --remove-orphans`) to clear the Docker network bridge and ensure a pristine startup environment.
