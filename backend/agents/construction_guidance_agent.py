from typing import Dict, List, Any
from .base_agent import BaseAgent

class ConstructionGuidanceAgent(BaseAgent):
    """Agent for providing step-by-step construction guidance"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "construction_phases",
            "step_by_step_instructions",
            "material_calculations",
            "tool_recommendations",
            "safety_protocols"
        ]
        self.construction_phases = {
            "residential": [
                {
                    "phase_id": "foundation",
                    "name": "Foundation",
                    "description": "Building the foundation and basement",
                    "duration_weeks": 2,
                    "steps": [
                        "Site preparation and excavation",
                        "Footing installation",
                        "Foundation wall construction",
                        "Waterproofing and drainage",
                        "Backfill and compaction"
                    ],
                    "tools": ["Excavator", "Concrete mixer", "Rebar cutter", "Level"],
                    "materials": ["Concrete", "Rebar", "Gravel", "Waterproofing membrane"],
                    "safety_notes": ["Wear hard hats", "Check for utilities", "Proper shoring"]
                },
                {
                    "phase_id": "framing",
                    "name": "Framing",
                    "description": "Building the structural frame",
                    "duration_weeks": 3,
                    "steps": [
                        "Floor framing",
                        "Wall framing",
                        "Roof framing",
                        "Sheathing installation",
                        "Window and door rough openings"
                    ],
                    "tools": ["Circular saw", "Nail gun", "Level", "Square"],
                    "materials": ["Lumber", "Plywood", "Nails", "Hardware"],
                    "safety_notes": ["Fall protection", "Proper lifting techniques", "Eye protection"]
                }
            ]
        }
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process construction guidance requests"""
        try:
            if action == "get_phases":
                return self.get_construction_phases(data)
            elif action == "get_phase_details":
                return self.get_phase_details(data)
            elif action == "calculate_materials":
                return self.calculate_materials(data)
            elif action == "get_tool_recommendations":
                return self.get_tool_recommendations(data)
            elif action == "get_safety_protocols":
                return self.get_safety_protocols(data)
            elif action == "get_custom_plan":
                return self.get_custom_plan(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def get_construction_phases(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get construction phases for project type"""
        project_type = data.get("project_type", "residential")
        house_size = data.get("house_size", "medium")
        
        phases = self.construction_phases.get(project_type, self.construction_phases["residential"])
        
        # Adjust duration based on house size
        size_multipliers = {"small": 0.8, "medium": 1.0, "large": 1.3}
        multiplier = size_multipliers.get(house_size, 1.0)
        
        adjusted_phases = []
        for phase in phases:
            adjusted_phase = phase.copy()
            adjusted_phase["duration_weeks"] = int(phase["duration_weeks"] * multiplier)
            adjusted_phases.append(adjusted_phase)
        
        return self.create_response(True, {
            "project_type": project_type,
            "house_size": house_size,
            "phases": adjusted_phases,
            "total_duration_weeks": sum(p["duration_weeks"] for p in adjusted_phases)
        })
    
    def get_phase_details(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get detailed information for a specific phase"""
        phase_id = data.get("phase_id", "foundation")
        
        for phase_type in self.construction_phases.values():
            for phase in phase_type:
                if phase["phase_id"] == phase_id:
                    return self.create_response(True, phase)
        
        return self.create_response(False, message=f"Phase {phase_id} not found")
    
    def calculate_materials(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate materials needed for construction"""
        material_type = data.get("material_type", "concrete")
        dimensions = data.get("dimensions", {})
        
        length = dimensions.get("length", 20)
        width = dimensions.get("width", 30)
        depth = dimensions.get("depth", 0.5)
        
        calculations = {
            "concrete": {
                "volume_cubic_yards": (length * width * depth) / 27,
                "bags_80lb": int((length * width * depth) / 27 * 45),
                "cost_estimate": (length * width * depth) / 27 * 120
            },
            "lumber": {
                "studs_2x4": int(length * width / 16) * 2,
                "plates_2x4": int(length * 2 + width * 2),
                "cost_estimate": int(length * width / 16) * 2 * 3.50
            },
            "insulation": {
                "batts_needed": int(length * width / 16),
                "rolls_needed": int(length * width / 100),
                "cost_estimate": int(length * width / 16) * 1.50
            }
        }
        
        result = calculations.get(material_type, calculations["concrete"])
        result["material_type"] = material_type
        result["dimensions"] = dimensions
        
        return self.create_response(True, result)
    
    def get_tool_recommendations(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get tool recommendations for construction"""
        skill_level = data.get("skill_level", "beginner")
        budget = data.get("budget", "moderate")
        
        tool_sets = {
            "beginner": {
                "essential": ["Hammer", "Screwdriver set", "Level", "Tape measure", "Utility knife"],
                "recommended": ["Circular saw", "Drill", "Square", "Chalk line"],
                "budget_range": "$200-500"
            },
            "intermediate": {
                "essential": ["Circular saw", "Drill", "Level", "Square", "Nail gun"],
                "recommended": ["Miter saw", "Table saw", "Router", "Sander"],
                "budget_range": "$500-1500"
            },
            "advanced": {
                "essential": ["Table saw", "Miter saw", "Router", "Nail gun", "Compressor"],
                "recommended": ["Planer", "Jointer", "Dust collection", "Air tools"],
                "budget_range": "$1500-5000"
            }
        }
        
        recommendations = tool_sets.get(skill_level, tool_sets["beginner"])
        recommendations["skill_level"] = skill_level
        recommendations["budget"] = budget
        
        return self.create_response(True, recommendations)
    
    def get_safety_protocols(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get safety protocols for construction"""
        phase_id = data.get("phase_id", "general")
        
        safety_protocols = {
            "general": [
                "Always wear hard hats on construction sites",
                "Use proper lifting techniques",
                "Keep work areas clean and organized",
                "Follow lockout/tagout procedures",
                "Report unsafe conditions immediately"
            ],
            "foundation": [
                "Check for underground utilities before digging",
                "Use proper shoring for excavations",
                "Wear steel-toed boots",
                "Ensure proper ventilation in confined spaces"
            ],
            "framing": [
                "Use fall protection when working above 6 feet",
                "Ensure proper bracing of walls",
                "Use proper ladder safety",
                "Wear eye protection when cutting"
            ]
        }
        
        protocols = safety_protocols.get(phase_id, safety_protocols["general"])
        
        return self.create_response(True, {
            "phase_id": phase_id,
            "safety_protocols": protocols,
            "emergency_contacts": ["911", "Site Supervisor", "Safety Officer"]
        })
    
    def get_custom_plan(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get custom construction plan based on requirements"""
        house_size = data.get("house_size", "medium")
        budget = data.get("budget", "moderate")
        skill_level = data.get("skill_level", "beginner")
        timeline = data.get("timeline", "flexible")
        location = data.get("location", "Newark, NJ")
        
        # Generate custom plan based on inputs
        plan = {
            "project_overview": {
                "house_size": house_size,
                "budget": budget,
                "skill_level": skill_level,
                "timeline": timeline,
                "location": location
            },
            "phases": self.get_construction_phases({"project_type": "residential", "house_size": house_size})["data"]["phases"],
            "recommendations": {
                "contractor_hiring": "Consider hiring licensed contractors for electrical and plumbing",
                "permits": "Obtain all required permits before starting",
                "inspections": "Schedule inspections at each phase completion",
                "budget_tips": "Set aside 10-20% for unexpected costs"
            },
            "timeline_adjustments": {
                "beginner": "Add 25% more time for learning",
                "intermediate": "Standard timeline applies",
                "advanced": "May complete 15% faster"
            }
        }
        
        return self.create_response(True, plan)






