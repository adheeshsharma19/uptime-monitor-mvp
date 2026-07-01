import asyncio
import time
from typing import Dict, List, Optional
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI(title="Uptime Monitor MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TargetStats(BaseModel):
    url: str
    status: str = "UNKNOWN"
    latency_ms: Optional[float] = None
    last_checked: Optional[float] = None

class AddTargetRequest(BaseModel):
    url: str

class TargetResponse(BaseModel):
    url: str
    status: str
    latency_ms: Optional[float]
    last_checked: Optional[float]

# In-memory state: maps URL to its current stats
targets: Dict[str, TargetStats] = {}

def normalize_url(url: str) -> str:
    """Auto-adds https:// if no protocol is specified."""
    if not url.startswith("http://") and not url.startswith("https://"):
        return f"https://{url}"
    return url

@app.post("/targets", response_model=TargetResponse)
async def add_target(req: AddTargetRequest):
    url = normalize_url(req.url)
    if url in targets:
        raise HTTPException(status_code=400, detail="Target already exists")
    
    targets[url] = TargetStats(url=url)
    return targets[url]

@app.delete("/targets")
async def remove_target(url: str):
    url = normalize_url(url)
    if url not in targets:
        raise HTTPException(status_code=404, detail="Target not found")
    
    del targets[url]
    return {"message": "Target removed successfully"}

@app.get("/targets", response_model=List[TargetResponse])
async def list_targets():
    return list(targets.values())

async def ping_target(client: httpx.AsyncClient, url: str):
    start_time = time.time()
    try:
        # Pinging the URL
        response = await client.get(url, timeout=10.0, follow_redirects=True)
        latency = (time.time() - start_time) * 1000
        
        # Consider any 2xx or 3xx as UP, others as DOWN (or customize as needed)
        targets[url].status = "UP" if response.status_code < 400 else "DOWN"
        targets[url].latency_ms = round(latency, 2)
    except httpx.RequestError:
        # Catch network/connection errors gracefully
        targets[url].status = "DOWN"
        targets[url].latency_ms = None
    finally:
        targets[url].last_checked = time.time()

async def ping_worker():
    async with httpx.AsyncClient() as client:
        while True:
            if targets:
                # Ping all targets concurrently
                tasks = [ping_target(client, url) for url in targets.keys()]
                await asyncio.gather(*tasks)
            # Loop every 30 seconds
            await asyncio.sleep(30)

@app.on_event("startup")
async def startup_event():
    # Start the background worker
    asyncio.create_task(ping_worker())

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
