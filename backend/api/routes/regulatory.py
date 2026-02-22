from typing import Dict, List, Any, Optional
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

router = APIRouter()

# Global agent instance (injected by main.py)
regulatory_agent = None

# Pydantic models
class TownshipDocumentRequest(BaseModel):
    township_name: str
    project_type: str
    project_address: str

class PermitApplicationSubmission(BaseModel):
    permit_id: str
    township_name: str
    documents: List[Dict[str, Any]]
    applicant_info: Dict[str, Any]

class InspectionSchedule(BaseModel):
    permit_id: str
    township_name: str
    inspection_type: str
    contact_info: Dict[str, Any]

class TownshipRequirementsRequest(BaseModel):
    township_name: str
    project_type: str

class PermitStatusCheck(BaseModel):
    permit_id: str
    township_name: str

# API endpoints
@router.get("/permits")
async def get_permits():
    """Get all permits"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = regulatory_agent.process_request("get_permits", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/compliance-status")
async def get_compliance_status():
    """Get compliance status"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = regulatory_agent.process_request("get_compliance_status", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/township/documents")
async def request_township_documents(request: TownshipDocumentRequest):
    """Request township documents"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = await regulatory_agent.process_request("request_township_documents", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/township/submit-permit")
async def submit_permit_application(request: PermitApplicationSubmission):
    """Submit permit application"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = await regulatory_agent.process_request("submit_permit_application", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/township/schedule-inspection")
async def schedule_inspection(request: InspectionSchedule):
    """Schedule inspection"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = await regulatory_agent.process_request("schedule_inspection", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/township/requirements")
async def get_township_requirements(township_name: str, project_type: str):
    """Get township requirements"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = regulatory_agent.process_request("get_township_requirements", {
        "township_name": township_name,
        "project_type": project_type
    })
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/township/permit-status")
async def check_permit_status(permit_id: str, township_name: str):
    """Check permit status"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    result = await regulatory_agent.process_request("check_permit_status", {
        "permit_id": permit_id,
        "township_name": township_name
    })
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    """Get regulatory agent status"""
    if not regulatory_agent:
        raise HTTPException(status_code=500, detail="Regulatory agent not initialized")
    
    return regulatory_agent.get_status()






