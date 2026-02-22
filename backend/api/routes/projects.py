from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
project_agent = None

class ProjectCreation(BaseModel):
    name: str
    start_date: str
    end_date: str
    budget: float
    project_type: str = "residential"

class ProjectBreakdown(BaseModel):
    project_type: str

@router.get("/projects")
async def get_projects():
    if not project_agent:
        raise HTTPException(status_code=500, detail="Project agent not initialized")
    
    result = project_agent.process_request("get_projects", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/projects")
async def create_project(project: ProjectCreation):
    if not project_agent:
        raise HTTPException(status_code=500, detail="Project agent not initialized")
    
    result = project_agent.process_request("create_project", project.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/timeline")
async def get_timeline(project_id: str, project_type: str = "residential", start_date: str = None):
    if not project_agent:
        raise HTTPException(status_code=500, detail="Project agent not initialized")
    
    timeline_data = {"project_id": project_id, "project_type": project_type}
    if start_date:
        timeline_data["start_date"] = start_date
    
    result = project_agent.process_request("get_timeline", timeline_data)
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/breakdown")
async def breakdown_project(project_data: ProjectBreakdown):
    if not project_agent:
        raise HTTPException(status_code=500, detail="Project agent not initialized")
    
    result = project_agent.process_request("breakdown_project", project_data.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not project_agent:
        raise HTTPException(status_code=500, detail="Project agent not initialized")
    
    return project_agent.get_status()



