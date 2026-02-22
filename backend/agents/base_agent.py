from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging
from datetime import datetime

class BaseAgent(ABC):
    """Base class for all MABA agents"""
    
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.capabilities = []
        self.status = "initialized"
        self.created_at = datetime.now()
    
    @abstractmethod
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process a request from the API"""
        pass
    
    def get_status(self) -> Dict[str, Any]:
        """Get agent status and metrics"""
        return {
            "agent_type": self.__class__.__name__,
            "status": self.status,
            "capabilities": self.capabilities,
            "created_at": self.created_at.isoformat(),
            "uptime": str(datetime.now() - self.created_at)
        }
    
    def create_response(self, success: bool, data: Any = None, message: str = "") -> Dict[str, Any]:
        """Create a standardized response"""
        return {
            "success": success,
            "data": data,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
    
    def validate_request(self, required_fields: list, data: Dict[str, Any]) -> bool:
        """Validate that required fields are present in request data"""
        return all(field in data for field in required_fields)

