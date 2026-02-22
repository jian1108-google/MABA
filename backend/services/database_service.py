"""
Database Service
Provides helper functions for database operations across agents
"""

from database.models import (
    SessionLocal, Permit, Contractor, Project, Task, Bid, 
    DailyTask, GanttTask, Resource, create_tables
)
from datetime import datetime
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class DatabaseService:
    """Service for database operations"""
    
    def __init__(self):
        # Ensure tables exist
        create_tables()
        self.db = SessionLocal()
    
    def get_session(self):
        """Get database session"""
        return self.db
    
    # Task Operations
    def get_tasks(self, project_id: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get tasks from database"""
        try:
            query = self.db.query(Task)
            if project_id:
                query = query.filter(Task.project_id == project_id)
            if status:
                query = query.filter(Task.status == status)
            
            tasks = query.all()
            return [self._task_to_dict(task) for task in tasks]
        except Exception as e:
            logger.error(f"Error getting tasks: {str(e)}")
            return []
    
    def get_task(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get single task by ID"""
        try:
            task = self.db.query(Task).filter(Task.task_id == task_id).first()
            return self._task_to_dict(task) if task else None
        except Exception as e:
            logger.error(f"Error getting task: {str(e)}")
            return None
    
    def create_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new task"""
        try:
            task = Task(
                task_id=task_data.get("task_id", f"task_{datetime.now().timestamp()}"),
                title=task_data.get("title", ""),
                description=task_data.get("description", ""),
                status=task_data.get("status", "pending"),
                priority=task_data.get("priority", "medium"),
                due_date=task_data.get("due_date"),
                assigned_to=task_data.get("assigned_to", ""),
                progress=task_data.get("progress", 0.0),
                project_id=task_data.get("project_id", "")
            )
            self.db.add(task)
            self.db.commit()
            self.db.refresh(task)
            return self._task_to_dict(task)
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error creating task: {str(e)}")
            raise
    
    def update_task(self, task_id: str, task_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Update existing task"""
        try:
            task = self.db.query(Task).filter(Task.task_id == task_id).first()
            if not task:
                return None
            
            for key, value in task_data.items():
                if hasattr(task, key) and key != "id" and key != "task_id":
                    setattr(task, key, value)
            
            self.db.commit()
            self.db.refresh(task)
            return self._task_to_dict(task)
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error updating task: {str(e)}")
            raise
    
    def get_daily_tasks(self, date: datetime) -> List[Dict[str, Any]]:
        """Get tasks for a specific date"""
        try:
            tasks = self.db.query(DailyTask).filter(
                DailyTask.date == date.date()
            ).all()
            return [self._daily_task_to_dict(task) for task in tasks]
        except Exception as e:
            logger.error(f"Error getting daily tasks: {str(e)}")
            return []
    
    # Project Operations
    def get_projects(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get projects from database"""
        try:
            query = self.db.query(Project)
            if status:
                query = query.filter(Project.status == status)
            
            projects = query.all()
            return [self._project_to_dict(project) for project in projects]
        except Exception as e:
            logger.error(f"Error getting projects: {str(e)}")
            return []
    
    def get_project(self, project_id: str) -> Optional[Dict[str, Any]]:
        """Get single project by ID"""
        try:
            project = self.db.query(Project).filter(Project.project_id == project_id).first()
            return self._project_to_dict(project) if project else None
        except Exception as e:
            logger.error(f"Error getting project: {str(e)}")
            return None
    
    def create_project(self, project_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new project"""
        try:
            project = Project(
                project_id=project_data.get("project_id", f"project_{datetime.now().timestamp()}"),
                name=project_data.get("name", ""),
                status=project_data.get("status", "planning"),
                start_date=project_data.get("start_date"),
                end_date=project_data.get("end_date"),
                budget=project_data.get("budget", 0.0),
                progress=project_data.get("progress", 0.0),
                description=project_data.get("description", "")
            )
            self.db.add(project)
            self.db.commit()
            self.db.refresh(project)
            return self._project_to_dict(project)
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error creating project: {str(e)}")
            raise
    
    # Contractor Operations
    def get_contractors(self, specialty: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get contractors from database"""
        try:
            query = self.db.query(Contractor)
            if specialty:
                query = query.filter(Contractor.specialty == specialty)
            
            contractors = query.all()
            return [self._contractor_to_dict(contractor) for contractor in contractors]
        except Exception as e:
            logger.error(f"Error getting contractors: {str(e)}")
            return []
    
    def create_contractor(self, contractor_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new contractor"""
        try:
            contractor = Contractor(
                contractor_id=contractor_data.get("contractor_id", f"contractor_{datetime.now().timestamp()}"),
                name=contractor_data.get("name", ""),
                specialty=contractor_data.get("specialty", ""),
                license_number=contractor_data.get("license_number", ""),
                rating=contractor_data.get("rating", 0.0),
                phone=contractor_data.get("phone", ""),
                email=contractor_data.get("email", ""),
                address=contractor_data.get("address", ""),
                years_experience=contractor_data.get("years_experience", 0),
                insurance_status=contractor_data.get("insurance_status", ""),
                bonded=contractor_data.get("bonded", False)
            )
            self.db.add(contractor)
            self.db.commit()
            self.db.refresh(contractor)
            return self._contractor_to_dict(contractor)
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error creating contractor: {str(e)}")
            raise
    
    # Permit Operations
    def get_permits(self, township: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get permits from database"""
        try:
            query = self.db.query(Permit)
            if township:
                query = query.filter(Permit.township == township)
            if status:
                query = query.filter(Permit.status == status)
            
            permits = query.all()
            return [self._permit_to_dict(permit) for permit in permits]
        except Exception as e:
            logger.error(f"Error getting permits: {str(e)}")
            return []
    
    def create_permit(self, permit_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new permit"""
        try:
            permit = Permit(
                permit_id=permit_data.get("permit_id", f"permit_{datetime.now().timestamp()}"),
                permit_type=permit_data.get("permit_type", ""),
                status=permit_data.get("status", "pending"),
                township=permit_data.get("township", ""),
                submitted_date=permit_data.get("submitted_date"),
                expires_date=permit_data.get("expires_date"),
                applicant_name=permit_data.get("applicant_name", ""),
                project_address=permit_data.get("project_address", "")
            )
            self.db.add(permit)
            self.db.commit()
            self.db.refresh(permit)
            return self._permit_to_dict(permit)
        except Exception as e:
            self.db.rollback()
            logger.error(f"Error creating permit: {str(e)}")
            raise
    
    # Helper methods to convert models to dicts
    def _task_to_dict(self, task: Task) -> Dict[str, Any]:
        """Convert Task model to dictionary"""
        return {
            "id": task.task_id,
            "task_id": task.task_id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "assigned_to": task.assigned_to,
            "progress": task.progress,
            "project_id": task.project_id
        }
    
    def _daily_task_to_dict(self, task: DailyTask) -> Dict[str, Any]:
        """Convert DailyTask model to dictionary"""
        return {
            "id": task.task_id,
            "task_id": task.task_id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "assigned_to": task.assigned_to,
            "progress": task.progress,
            "date": task.date.isoformat() if task.date else None
        }
    
    def _project_to_dict(self, project: Project) -> Dict[str, Any]:
        """Convert Project model to dictionary"""
        return {
            "id": project.project_id,
            "project_id": project.project_id,
            "name": project.name,
            "status": project.status,
            "start_date": project.start_date.isoformat() if project.start_date else None,
            "end_date": project.end_date.isoformat() if project.end_date else None,
            "budget": project.budget,
            "progress": project.progress,
            "description": project.description
        }
    
    def _contractor_to_dict(self, contractor: Contractor) -> Dict[str, Any]:
        """Convert Contractor model to dictionary"""
        return {
            "id": contractor.contractor_id,
            "contractor_id": contractor.contractor_id,
            "name": contractor.name,
            "specialty": contractor.specialty,
            "license_number": contractor.license_number,
            "rating": contractor.rating,
            "phone": contractor.phone,
            "email": contractor.email,
            "address": contractor.address,
            "years_experience": contractor.years_experience,
            "insurance_status": contractor.insurance_status,
            "bonded": contractor.bonded
        }
    
    def _permit_to_dict(self, permit: Permit) -> Dict[str, Any]:
        """Convert Permit model to dictionary"""
        return {
            "id": permit.permit_id,
            "permit_id": permit.permit_id,
            "permit_type": permit.permit_type,
            "status": permit.status,
            "township": permit.township,
            "submitted_date": permit.submitted_date.isoformat() if permit.submitted_date else None,
            "expires_date": permit.expires_date.isoformat() if permit.expires_date else None,
            "applicant_name": permit.applicant_name,
            "project_address": permit.project_address
        }
    
    def close(self):
        """Close database session"""
        self.db.close()


# Global instance
_db_service = None

def get_db_service() -> DatabaseService:
    """Get or create global database service instance"""
    global _db_service
    if _db_service is None:
        _db_service = DatabaseService()
    return _db_service

