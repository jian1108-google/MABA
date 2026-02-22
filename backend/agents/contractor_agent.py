from typing import Dict, List, Any
from .base_agent import BaseAgent

class ContractorAgent(BaseAgent):
    """Agent for managing contractors and bids"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "bid_management",
            "contractor_coordination",
            "project_scheduling",
            "quality_assurance"
        ]
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process contractor requests"""
        try:
            if action == "get_contractors":
                return self.get_contractors()
            elif action == "get_bids":
                return self.get_bids()
            elif action == "submit_bid":
                return self.submit_bid(data)
            elif action == "evaluate_bids":
                return self.evaluate_bids(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def get_contractors(self) -> Dict[str, Any]:
        """Get all contractors"""
        contractors = [
            {
                "id": "contractor_001",
                "name": "ABC Construction",
                "specialty": "General Contractor",
                "rating": 4.5,
                "projects_completed": 150,
                "license_number": "NJ123456"
            },
            {
                "id": "contractor_002",
                "name": "XYZ Electrical",
                "specialty": "Electrical Contractor",
                "rating": 4.8,
                "projects_completed": 75,
                "license_number": "NJ789012"
            }
        ]
        return self.create_response(True, contractors)
    
    def get_bids(self) -> Dict[str, Any]:
        """Get all bids"""
        bids = [
            {
                "id": "bid_001",
                "contractor_id": "contractor_001",
                "project_id": "project_001",
                "amount": 50000,
                "status": "pending",
                "submitted_date": "2024-01-10"
            }
        ]
        return self.create_response(True, bids)
    
    def submit_bid(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Submit a new bid"""
        bid_data = {
            "id": f"bid_{len(data) + 1:03d}",
            "contractor_id": data.get("contractor_id"),
            "project_id": data.get("project_id"),
            "amount": data.get("amount"),
            "status": "submitted",
            "submitted_date": "2024-01-15"
        }
        return self.create_response(True, bid_data)
    
    def evaluate_bids(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluate submitted bids"""
        bids = data.get("bids", [])
        evaluation = {
            "total_bids": len(bids),
            "lowest_bid": min(bids, key=lambda x: x["amount"]) if bids else None,
            "average_bid": sum(b["amount"] for b in bids) / len(bids) if bids else 0,
            "recommendation": "Select lowest qualified bidder"
        }
        return self.create_response(True, evaluation)






