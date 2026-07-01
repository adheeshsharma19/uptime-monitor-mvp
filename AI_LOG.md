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
