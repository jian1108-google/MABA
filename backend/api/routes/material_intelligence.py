from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
material_intelligence_agent = None

class MaterialSearch(BaseModel):
    category: str = ""
    keywords: List[str] = []
    specifications: Dict[str, Any] = {}
    location: str
    budget_range: Dict[str, float]

class MaterialRecommendations(BaseModel):
    project_type: str
    budget: str
    quality_preference: str
    location: str
    requirements: Dict[str, Any]

class PriceComparison(BaseModel):
    material_ids: List[str]
    location: str
    quantity: int

class CostOptimization(BaseModel):
    material_requirements: List[Dict[str, Any]]
    location: str
    budget_limit: float

@router.post("/search")
async def search_materials(search: MaterialSearch):
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    result = material_intelligence_agent.process_request("search_materials", search.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/recommendations")
async def get_material_recommendations(request: MaterialRecommendations):
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    result = material_intelligence_agent.process_request("get_recommendations", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/suppliers")
async def get_suppliers():
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    result = material_intelligence_agent.process_request("get_suppliers", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/compare-prices")
async def compare_prices(comparison: PriceComparison):
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    result = material_intelligence_agent.process_request("compare_prices", comparison.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/optimize-costs")
async def optimize_costs(optimization: CostOptimization):
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    result = material_intelligence_agent.process_request("optimize_costs", optimization.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not material_intelligence_agent:
        raise HTTPException(status_code=500, detail="Material intelligence agent not initialized")
    
    return material_intelligence_agent.get_status()






