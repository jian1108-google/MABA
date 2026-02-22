from typing import Dict, List, Any
from .base_agent import BaseAgent

class ProjectAgent(BaseAgent):
    """Agent for project division and management"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "project_breakdown",
            "task_division",
            "resource_allocation",
            "timeline_management"
        ]
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process project requests"""
        try:
            if action == "get_projects":
                return self.get_projects()
            elif action == "create_project":
                return self.create_project(data)
            elif action == "breakdown_project":
                return self.breakdown_project(data)
            elif action == "get_timeline":
                return self.get_timeline(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def get_projects(self) -> Dict[str, Any]:
        """Get all projects"""
        projects = [
            {
                "id": "project_001",
                "name": "Residential House Construction",
                "status": "planning",
                "start_date": "2024-02-01",
                "end_date": "2024-08-01",
                "budget": 300000,
                "progress": 0
            }
        ]
        return self.create_response(True, projects)
    
    def create_project(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new project"""
        project = {
            "id": f"project_{len(data) + 1:03d}",
            "name": data.get("name", "New Project"),
            "status": "planning",
            "start_date": data.get("start_date", "2024-02-01"),
            "end_date": data.get("end_date", "2024-08-01"),
            "budget": data.get("budget", 0),
            "project_type": data.get("project_type", "residential"),
            "progress": 0
        }
        return self.create_response(True, project)
    
    def breakdown_project(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Break down project into tasks based on project type"""
        project_type = data.get("project_type", "residential")
        
        phases = {
            "residential": [
                {"phase": "Foundation", "duration_days": 14, "tasks": ["Excavation", "Footings", "Foundation walls"]},
                {"phase": "Framing", "duration_days": 21, "tasks": ["Floor framing", "Wall framing", "Roof framing"]},
                {"phase": "MEP", "duration_days": 28, "tasks": ["Electrical rough-in", "Plumbing rough-in", "HVAC installation"]},
                {"phase": "Finishing", "duration_days": 35, "tasks": ["Drywall", "Painting", "Flooring", "Fixtures"]}
            ],
            "bathroom_remodeling": [
                {"phase": "Demolition", "duration_days": 3, "tasks": ["Remove old fixtures", "Remove tiles", "Remove drywall"]},
                {"phase": "Plumbing & Electrical", "duration_days": 5, "tasks": ["Rough-in plumbing", "Rough-in electrical", "Install new pipes"]},
                {"phase": "Framing & Drywall", "duration_days": 4, "tasks": ["Frame walls", "Install drywall", "Tape and mud"]},
                {"phase": "Tile & Flooring", "duration_days": 7, "tasks": ["Install shower tiles", "Install floor tiles", "Grout and seal"]},
                {"phase": "Fixtures & Finishing", "duration_days": 5, "tasks": ["Install vanity", "Install toilet", "Install shower fixtures", "Paint"]}
            ],
            "kitchen_rebuild": [
                {"phase": "Demolition", "duration_days": 4, "tasks": ["Remove cabinets", "Remove appliances", "Remove flooring", "Remove drywall"]},
                {"phase": "Plumbing & Electrical", "duration_days": 6, "tasks": ["Rough-in plumbing", "Rough-in electrical", "Install gas lines"]},
                {"phase": "Framing & Drywall", "duration_days": 5, "tasks": ["Frame walls", "Install drywall", "Tape and mud"]},
                {"phase": "Cabinets & Countertops", "duration_days": 8, "tasks": ["Install base cabinets", "Install wall cabinets", "Install countertops"]},
                {"phase": "Appliances & Finishing", "duration_days": 5, "tasks": ["Install appliances", "Install backsplash", "Install flooring", "Paint"]}
            ],
            "roofing": [
                {"phase": "Preparation", "duration_days": 2, "tasks": ["Remove old shingles", "Inspect decking", "Repair decking"]},
                {"phase": "Underlayment", "duration_days": 2, "tasks": ["Install ice and water shield", "Install underlayment"]},
                {"phase": "Shingles", "duration_days": 4, "tasks": ["Install starter strip", "Install shingles", "Install ridge cap"]},
                {"phase": "Finishing", "duration_days": 2, "tasks": ["Install flashing", "Clean up", "Final inspection"]}
            ],
            "electrical": [
                {"phase": "Planning", "duration_days": 2, "tasks": ["Design electrical layout", "Obtain permits", "Mark locations"]},
                {"phase": "Rough-in", "duration_days": 5, "tasks": ["Run wires", "Install boxes", "Install conduit"]},
                {"phase": "Service Panel", "duration_days": 3, "tasks": ["Install panel", "Connect circuits", "Label circuits"]},
                {"phase": "Finishing", "duration_days": 4, "tasks": ["Install outlets", "Install switches", "Install fixtures", "Final inspection"]}
            ],
            "plumbing": [
                {"phase": "Planning", "duration_days": 2, "tasks": ["Design plumbing layout", "Obtain permits", "Mark locations"]},
                {"phase": "Rough-in", "duration_days": 6, "tasks": ["Run supply lines", "Run drain lines", "Install vents"]},
                {"phase": "Fixtures", "duration_days": 4, "tasks": ["Install sinks", "Install toilets", "Install showers", "Install faucets"]},
                {"phase": "Testing", "duration_days": 2, "tasks": ["Pressure test", "Leak test", "Final inspection"]}
            ],
            "hvac": [
                {"phase": "Planning", "duration_days": 2, "tasks": ["Design HVAC layout", "Calculate load", "Obtain permits"]},
                {"phase": "Ductwork", "duration_days": 5, "tasks": ["Install supply ducts", "Install return ducts", "Seal ducts"]},
                {"phase": "Equipment", "duration_days": 4, "tasks": ["Install furnace", "Install AC unit", "Install thermostat"]},
                {"phase": "Testing", "duration_days": 2, "tasks": ["Test system", "Balance airflow", "Final inspection"]}
            ],
            "flooring": [
                {"phase": "Preparation", "duration_days": 2, "tasks": ["Remove old flooring", "Level subfloor", "Clean surface"]},
                {"phase": "Installation", "duration_days": 5, "tasks": ["Install underlayment", "Install flooring", "Cut and fit"]},
                {"phase": "Finishing", "duration_days": 2, "tasks": ["Install baseboards", "Install transitions", "Clean up"]}
            ],
            "painting": [
                {"phase": "Preparation", "duration_days": 3, "tasks": ["Remove fixtures", "Repair walls", "Sand surfaces", "Prime"]},
                {"phase": "Painting", "duration_days": 4, "tasks": ["Cut in edges", "Roll walls", "Paint trim", "Second coat"]},
                {"phase": "Finishing", "duration_days": 1, "tasks": ["Reinstall fixtures", "Touch up", "Clean up"]}
            ],
            "deck_patio": [
                {"phase": "Planning", "duration_days": 2, "tasks": ["Design layout", "Obtain permits", "Mark locations"]},
                {"phase": "Foundation", "duration_days": 4, "tasks": ["Dig footings", "Pour concrete", "Install posts"]},
                {"phase": "Framing", "duration_days": 5, "tasks": ["Install beams", "Install joists", "Install decking"]},
                {"phase": "Finishing", "duration_days": 3, "tasks": ["Install railings", "Install stairs", "Stain/seal"]}
            ]
        }
        
        breakdown = phases.get(project_type, phases["residential"])
        return self.create_response(True, breakdown)
    
    def get_timeline(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get project timeline based on project type"""
        project_id = data.get("project_id", "project_001")
        project_type = data.get("project_type", "residential")
        start_date_str = data.get("start_date", "2024-02-01")
        
        # Get the breakdown for this project type
        breakdown_data = self.breakdown_project({"project_type": project_type})
        if not breakdown_data["success"]:
            breakdown_data = self.breakdown_project({"project_type": "residential"})
        
        phases_data = breakdown_data["data"]
        
        # Calculate timeline dates based on project start date
        from datetime import datetime, timedelta
        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        except:
            start_date = datetime(2024, 2, 1)
        current_date = start_date
        
        timeline_phases = []
        total_duration = 0
        
        for phase in phases_data:
            phase_start = current_date.strftime("%Y-%m-%d")
            phase_end = (current_date + timedelta(days=phase["duration_days"])).strftime("%Y-%m-%d")
            total_duration += phase["duration_days"]
            
            timeline_phases.append({
                "phase": phase["phase"],
                "start": phase_start,
                "end": phase_end,
                "status": "pending",
                "duration_days": phase["duration_days"]
            })
            
            current_date = current_date + timedelta(days=phase["duration_days"])
        
        timeline = {
            "project_id": project_id,
            "total_duration": total_duration,
            "phases": timeline_phases
        }
        return self.create_response(True, timeline)



