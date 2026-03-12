"""
SOURCE 2: FastAPI Mock Marketing Platform
Owns: Click events
Simulates a cloud marketing platform like Salesforce Marketing Cloud or HubSpot

Run:  uvicorn main:app --reload --port 8000
Docs: http://localhost:8000/docs
"""

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import uvicorn

app = FastAPI(
    title="SAB Mock Marketing Platform API",
    version="1.0.0"
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# ── RAW DATA: Clicks (5 records from presentation) ────────────────────────

CLICKS = [
    {"click_id": 1, "campaign_id": 1, "click_date": "2024-06-05", "user_id": 1001, "device_type": "Mobile",  "click_source": "Social Media"},
    {"click_id": 2, "campaign_id": 1, "click_date": "2024-06-06", "user_id": 1002, "device_type": "Desktop", "click_source": "Email"},
    {"click_id": 3, "campaign_id": 2, "click_date": "2024-12-10", "user_id": 1003, "device_type": "Tablet",  "click_source": "Search Engine"},
    {"click_id": 4, "campaign_id": 3, "click_date": "2024-03-15", "user_id": 1004, "device_type": "Mobile",  "click_source": "Social Media"},
    {"click_id": 5, "campaign_id": 4, "click_date": "2024-09-20", "user_id": 1005, "device_type": "Desktop", "click_source": "Direct"},
]

# ── Endpoints ─────────────────────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    return {
        "service": "SAB Mock Marketing Platform",
        "endpoints": ["/api/clicks"]
    }

@app.get("/api/clicks", tags=["Clicks"])
def get_clicks(
    campaign_id:  Optional[int] = Query(None, description="Filter by campaign ID"),
    user_id:      Optional[int] = Query(None, description="Filter by user ID"),
    device_type:  Optional[str] = Query(None, description="Mobile | Desktop | Tablet"),
    click_source: Optional[str] = Query(None, description="Social Media | Email | Search Engine | Direct"),
):
    """
    Returns raw click events from the marketing platform.
    Join keys: campaign_id → campaigns.csv | user_id → customers table in Supabase
    """
    data = CLICKS
    if campaign_id:
        data = [r for r in data if r["campaign_id"] == campaign_id]
    if user_id:
        data = [r for r in data if r["user_id"] == user_id]
    if device_type:
        data = [r for r in data if r["device_type"].lower() == device_type.lower()]
    if click_source:
        data = [r for r in data if r["click_source"].lower() == click_source.lower()]
    return {
        "source": "marketing_platform_api",
        "count": len(data),
        "data": data
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
