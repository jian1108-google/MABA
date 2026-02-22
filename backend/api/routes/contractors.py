from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
contractor_agent = None

class BidSubmission(BaseModel):
    contractor_id: str
    project_id: str
    amount: float

@router.get("/contractors")
async def get_contractors():
    if not contractor_agent:
        raise HTTPException(status_code=500, detail="Contractor agent not initialized")
    
    result = contractor_agent.process_request("get_contractors", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/bids")
async def get_bids():
    if not contractor_agent:
        raise HTTPException(status_code=500, detail="Contractor agent not initialized")
    
    result = contractor_agent.process_request("get_bids", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/bids")
async def submit_bid(bid: BidSubmission):
    if not contractor_agent:
        raise HTTPException(status_code=500, detail="Contractor agent not initialized")
    
    result = contractor_agent.process_request("submit_bid", bid.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not contractor_agent:
        raise HTTPException(status_code=500, detail="Contractor agent not initialized")
    
    return contractor_agent.get_status()






