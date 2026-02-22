from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException, File, UploadFile
from pydantic import BaseModel

router = APIRouter()
construction_help_agent = None

class QuestionRequest(BaseModel):
    user_id: str
    title: str
    description: str
    category: str
    priority: str
    location: str
    project_type: str

class ExpertSearch(BaseModel):
    question_id: str
    expert_type: str
    location: str
    max_distance: int

@router.post("/ask-question")
async def ask_question(question: QuestionRequest):
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    result = construction_help_agent.process_request("ask_question", question.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/ask-question-with-images")
async def ask_question_with_images(
    user_id: str,
    title: str,
    description: str,
    category: str,
    priority: str,
    location: str,
    project_type: str,
    images: List[UploadFile] = File(...)
):
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    # Process uploaded images
    image_data = []
    for image in images:
        content = await image.read()
        image_data.append({
            "filename": image.filename,
            "content_type": image.content_type,
            "size": len(content)
        })
    
    result = construction_help_agent.process_request("ask_question_with_images", {
        "user_id": user_id,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "location": location,
        "project_type": project_type,
        "images": image_data
    })
    
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/recent-questions")
async def get_recent_questions():
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    result = construction_help_agent.process_request("get_recent_questions", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/find-experts")
async def find_experts(search: ExpertSearch):
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    result = construction_help_agent.process_request("find_experts", search.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/expert-network")
async def get_expert_network():
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    result = construction_help_agent.process_request("get_expert_network", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not construction_help_agent:
        raise HTTPException(status_code=500, detail="Construction help agent not initialized")
    
    return construction_help_agent.get_status()






