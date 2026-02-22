from typing import Dict, List, Any
from .base_agent import BaseAgent
import sys
import os
from datetime import datetime

# Add services directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from services.database_service import get_db_service

class TaskAgent(BaseAgent):
    """Agent for daily task tracking"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "task_management",
            "progress_tracking",
            "deadline_monitoring",
            "resource_scheduling"
        ]
        self.db_service = get_db_service()
        self.use_real_data = True  # Set to False to use mock data
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process task requests"""
        try:
            if action == "get_tasks":
                return self.get_tasks()
            elif action == "create_task":
                return self.create_task(data)
            elif action == "update_task":
                return self.update_task(data)
            elif action == "get_daily_tasks":
                return self.get_daily_tasks(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def get_tasks(self) -> Dict[str, Any]:
        """Get all tasks from database or fallback to mock data"""
        if self.use_real_data:
            try:
                tasks = self.db_service.get_tasks()
                if tasks:
                    return self.create_response(True, tasks)
                else:
                    # Database is empty, use mock data
                    self.logger.info("Database empty, using mock data for tasks")
            except Exception as e:
                self.logger.warning(f"Error getting tasks from database: {str(e)}, using mock data")
        
        # Fallback to mock data
        tasks = [
            {
                "id": "task_001",
                "title": "Foundation Excavation",
                "description": "Excavate foundation area",
                "status": "in_progress",
                "priority": "high",
                "due_date": "2024-01-20",
                "assigned_to": "Excavation Team",
                "progress": 60
            },
            {
                "id": "task_002",
                "title": "Electrical Rough-in",
                "description": "Install electrical wiring",
                "status": "pending",
                "priority": "medium",
                "due_date": "2024-02-15",
                "assigned_to": "Electrical Team",
                "progress": 0
            }
        ]
        return self.create_response(True, tasks)
    
    def create_task(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new task in database or return mock"""
        if self.use_real_data:
            try:
                # Parse due_date if string
                due_date = data.get("due_date")
                if due_date and isinstance(due_date, str):
                    try:
                        due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                    except:
                        due_date = None
                
                task_data = {
                    "title": data.get("title", "New Task"),
                    "description": data.get("description", ""),
                    "status": "pending",
                    "priority": data.get("priority", "medium"),
                    "due_date": due_date,
                    "assigned_to": data.get("assigned_to", ""),
                    "progress": 0.0,
                    "project_id": data.get("project_id", "")
                }
                
                task = self.db_service.create_task(task_data)
                return self.create_response(True, task)
            except Exception as e:
                self.logger.warning(f"Error creating task in database: {str(e)}, using mock response")
        
        # Fallback to mock
        task = {
            "id": f"task_{len(data) + 1:03d}",
            "title": data.get("title", "New Task"),
            "description": data.get("description", ""),
            "status": "pending",
            "priority": data.get("priority", "medium"),
            "due_date": data.get("due_date", "2024-01-30"),
            "assigned_to": data.get("assigned_to", ""),
            "progress": 0
        }
        return self.create_response(True, task)
    
    def update_task(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update task status or progress in database or return mock"""
        task_id = data.get("task_id", "")
        updates = data.get("updates", {})
        
        if self.use_real_data:
            try:
                updated_task = self.db_service.update_task(task_id, updates)
                if updated_task:
                    return self.create_response(True, updated_task)
                else:
                    self.logger.warning(f"Task {task_id} not found in database")
            except Exception as e:
                self.logger.warning(f"Error updating task in database: {str(e)}, using mock response")
        
        # Fallback to mock
        updated_task = {
            "id": task_id,
            "status": updates.get("status", "pending"),
            "progress": updates.get("progress", 0),
            "last_updated": datetime.now().isoformat()
        }
        return self.create_response(True, updated_task)
    
    def get_daily_tasks(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get tasks for a specific day from database or fallback to mock"""
        date_str = data.get("date", "2024-01-15")
        
        if self.use_real_data:
            try:
                # Parse date
                try:
                    date_obj = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                except:
                    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
                
                daily_tasks_list = self.db_service.get_daily_tasks(date_obj)
                
                if daily_tasks_list:
                    total_hours = sum(task.get("estimated_hours", 0) for task in daily_tasks_list)
                    completed_hours = sum(
                        task.get("estimated_hours", 0) 
                        for task in daily_tasks_list 
                        if task.get("status") == "completed"
                    )
                    
                    return self.create_response(True, {
                        "date": date_str,
                        "tasks": daily_tasks_list,
                        "total_hours": total_hours,
                        "completed_hours": completed_hours
                    })
                else:
                    self.logger.info(f"No tasks found for {date_str} in database, using mock data")
            except Exception as e:
                self.logger.warning(f"Error getting daily tasks from database: {str(e)}, using mock data")
        
        # Fallback to mock data
        daily_tasks = {
            "date": date_str,
            "tasks": [
                {
                    "id": "task_001",
                    "title": "Foundation Excavation",
                    "status": "in_progress",
                    "priority": "high",
                    "estimated_hours": 8
                },
                {
                    "id": "task_003",
                    "title": "Material Delivery",
                    "status": "pending",
                    "priority": "medium",
                    "estimated_hours": 2
                }
            ],
            "total_hours": 10,
            "completed_hours": 4
        }
        return self.create_response(True, daily_tasks)






