from typing import Dict, List, Any
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
task_agent = None

class TaskCreation(BaseModel):
    title: str
    description: str
    priority: str
    due_date: str
    assigned_to: str

@router.get("/tasks")
async def get_tasks():
    if not task_agent:
        raise HTTPException(status_code=500, detail="Task agent not initialized")
    
    result = task_agent.process_request("get_tasks", {})
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.post("/tasks")
async def create_task(task: TaskCreation):
    if not task_agent:
        raise HTTPException(status_code=500, detail="Task agent not initialized")
    
    result = task_agent.process_request("create_task", task.dict())
    if result["success"]:
        return result
    else:
        raise HTTPException(status_code=400, detail=result["message"])

@router.get("/status")
async def get_agent_status():
    if not task_agent:
        raise HTTPException(status_code=500, detail="Task agent not initialized")
    
    return task_agent.get_status()






