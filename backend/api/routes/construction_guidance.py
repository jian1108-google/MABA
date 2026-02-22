from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
construction_guidance_agent = None

class MaterialCalculation(BaseModel):
    material_type: str
    dimensions: Dict[str, float]

class CustomPlanRequest(BaseModel):
    house_size: str
    budget: str
    skill_level: str
    timeline: str
    location: str

@router.get("/phases")
async def get_construction_phases(house_size: str = "medium", project_type: str = "residential"):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("get_phases", {
        "house_size": house_size,
        "project_type": project_type
    })
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/phases/{phase_id}")
async def get_phase_details(phase_id: str):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("get_phase_details", {"phase_id": phase_id})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/materials/calculate")
async def calculate_materials(calculation: MaterialCalculation):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("calculate_materials", calculation.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/tools/recommendations")
async def get_tool_recommendations(skill_level: str = "beginner", budget: str = "moderate"):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("get_tool_recommendations", {
        "skill_level": skill_level,
        "budget": budget
    })
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/safety/protocols")
async def get_safety_protocols(phase_id: str = "foundation"):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("get_safety_protocols", {"phase_id": phase_id})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/custom-plan")
async def get_custom_plan(request: CustomPlanRequest):
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    result = construction_guidance_agent.process_request("get_custom_plan", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not construction_guidance_agent:
        raise HTTPException(status_code=500, detail="Construction guidance agent not initialized")
    
    return construction_guidance_agent.get_status()






