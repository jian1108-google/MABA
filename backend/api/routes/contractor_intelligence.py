from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel

router = APIRouter()
contractor_intelligence_agent = None

class ContractorSearch(BaseModel):
    state: str
    contractor_type: str
    location: str
    radius: int
    limit: int = None  # None means no limit, or set a high default like 100

class TopContractorsRequest(BaseModel):
    state: str
    location: str
    categories: List[str]

class ContractorAnalysis(BaseModel):
    contractor_id: str

class ReviewAnalysis(BaseModel):
    contractor_id: str
    review_source: str

class LicenseVerification(BaseModel):
    contractor_id: str
    state: str

class GetReviews(BaseModel):
    contractor_id: str
    limit: int = 20
    offset: int = 0

class FileSearchRequest(BaseModel):
    name: str = None
    zipcode: str = None
    phone: str = None
    contractor_type: str = None
    limit: int = None

class ReviewSearchRequest(BaseModel):
    contractor_name: str
    location: str = None
    zipcode: str = None
    limit: int = 20

class PhoneSearchRequest(BaseModel):
    contractor_name: str
    address: str = None
    city: str = None
    state: str = None
    zipcode: str = None

@router.post("/search")
async def search_contractors(search: ContractorSearch):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("search_contractors", search.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/top-contractors")
async def get_top_contractors(request: TopContractorsRequest):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("get_top_contractors", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/ai-analysis")
async def analyze_contractor(analysis: ContractorAnalysis):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("analyze_contractor", analysis.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/analyze-reviews")
async def analyze_reviews(analysis: ReviewAnalysis):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("analyze_reviews", analysis.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/reviews")
async def get_reviews(request: GetReviews):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("get_reviews", request.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/verify-license")
async def verify_license(verification: LicenseVerification):
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("verify_license", verification.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/nj-database-info")
async def get_nj_database_info():
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    result = contractor_intelligence_agent.process_request("get_nj_database_info", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    status = contractor_intelligence_agent.get_status()
    # Add AI status information
    if hasattr(contractor_intelligence_agent, 'ai_enabled'):
        status["ai_enabled"] = contractor_intelligence_agent.ai_enabled
        status["ai_available"] = contractor_intelligence_agent.gemini_service.is_available() if contractor_intelligence_agent.gemini_service else False
        if contractor_intelligence_agent.gemini_service:
            status["gemini_model"] = contractor_intelligence_agent.gemini_service.model_name
    return status

@router.post("/search-files")
async def search_contractors_from_files(request: FileSearchRequest):
    """Search contractors from files in contractors directory"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.contractor_service:
        raise HTTPException(status_code=500, detail="Contractor service not available")
    
    try:
        results = contractor_intelligence_agent.contractor_service.search_contractors_from_files(
            name=request.name,
            zipcode=request.zipcode,
            phone=request.phone,
            contractor_type=request.contractor_type,
            limit=request.limit
        )
        
        return {
            "success": True,
            "total_found": len(results),
            "contractors": results,
            "data_source": "contractor_files"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching files: {str(e)}")

@router.post("/search-reviews")
async def search_contractor_reviews(request: ReviewSearchRequest):
    """Search for reviews for a contractor by name"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.contractor_service:
        raise HTTPException(status_code=500, detail="Contractor service not available")
    
    try:
        review_data = contractor_intelligence_agent.contractor_service.get_contractor_reviews(
            contractor_name=request.contractor_name,
            location=request.location,
            zipcode=request.zipcode,
            limit=request.limit
        )
        
        return {
            "success": True,
            "data": review_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching reviews: {str(e)}")

@router.post("/enrich-with-reviews")
async def enrich_contractors_with_reviews(contractors: List[Dict[str, Any]] = Body(...)):
    """Add reviews to a list of contractors"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.contractor_service:
        raise HTTPException(status_code=500, detail="Contractor service not available")
    
    try:
        enriched = contractor_intelligence_agent.contractor_service.enrich_contractors_with_reviews(
            contractors, limit_per_contractor=10
        )
        
        return {
            "success": True,
            "total": len(enriched),
            "contractors": enriched
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enriching with reviews: {str(e)}")

@router.post("/search-phone")
async def search_contractor_phone(request: PhoneSearchRequest):
    """Search for phone number for a contractor by name and address"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.contractor_service:
        raise HTTPException(status_code=500, detail="Contractor service not available")
    
    try:
        phone = contractor_intelligence_agent.contractor_service.get_contractor_phone(
            contractor_name=request.contractor_name,
            address=request.address,
            city=request.city,
            state=request.state,
            zipcode=request.zipcode
        )
        
        return {
            "success": True,
            "phone": phone,
            "found": phone is not None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching for phone: {str(e)}")

@router.post("/enrich-with-phones")
async def enrich_contractors_with_phones(contractors: List[Dict[str, Any]] = Body(...), limit: int = None):
    """Add phone numbers to a list of contractors"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.contractor_service:
        raise HTTPException(status_code=500, detail="Contractor service not available")
    
    try:
        enriched = contractor_intelligence_agent.contractor_service.enrich_contractors_with_phones(
            contractors, limit=limit
        )
        
        return {
            "success": True,
            "total": len(enriched),
            "contractors": enriched
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enriching with phone numbers: {str(e)}")

@router.get("/test-ai")
async def test_ai_search():
    """Test endpoint to verify AI search is working"""
    if not contractor_intelligence_agent:
        raise HTTPException(status_code=500, detail="Contractor intelligence agent not initialized")
    
    if not contractor_intelligence_agent.ai_enabled:
        return {
            "success": False,
            "message": "AI is not enabled",
            "ai_enabled": False,
            "gemini_available": contractor_intelligence_agent.gemini_service.is_available() if contractor_intelligence_agent.gemini_service else False
        }
    
    # Test with a simple search
    test_data = {
        "state": "New Jersey",
        "contractor_type": "General Contractor",
        "location": "Newark, NJ",
        "radius": 25
    }
    
    result = contractor_intelligence_agent.search_contractors(test_data)
    
    return {
        "success": result.get("success", False),
        "data_source": result.get("data", {}).get("data_source", "unknown"),
        "contractors_found": len(result.get("data", {}).get("contractors", [])),
        "ai_enabled": contractor_intelligence_agent.ai_enabled,
        "full_result": result
    }



