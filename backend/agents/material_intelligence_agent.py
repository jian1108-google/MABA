from typing import Dict, List, Any
from .base_agent import BaseAgent

class MaterialIntelligenceAgent(BaseAgent):
    """Agent for material intelligence and supplier analysis"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "material_search",
            "supplier_analysis",
            "price_comparison",
            "quality_assessment",
            "ai_ranking"
        ]
        self.suppliers = {
            "home_depot": {
                "name": "The Home Depot",
                "website": "homedepot.com",
                "locations": ["Newark, NJ", "Jersey City, NJ", "Paterson, NJ"],
                "rating": 4.2,
                "delivery": True,
                "bulk_discounts": True
            },
            "lowes": {
                "name": "Lowe's",
                "website": "lowes.com", 
                "locations": ["Newark, NJ", "Union, NJ", "Clifton, NJ"],
                "rating": 4.1,
                "delivery": True,
                "bulk_discounts": True
            },
            "menards": {
                "name": "Menards",
                "website": "menards.com",
                "locations": ["Paramus, NJ", "Wayne, NJ"],
                "rating": 4.0,
                "delivery": True,
                "bulk_discounts": True
            }
        }
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process material intelligence requests"""
        try:
            if action == "search_materials":
                return self.search_materials(data)
            elif action == "get_recommendations":
                return self.get_recommendations(data)
            elif action == "get_suppliers":
                return self.get_suppliers()
            elif action == "compare_prices":
                return self.compare_prices(data)
            elif action == "optimize_costs":
                return self.optimize_costs(data)
            elif action == "analyze_quality":
                return self.analyze_quality(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def search_materials(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Search for materials"""
        category = data.get("category", "")
        keywords = data.get("keywords", [])
        location = data.get("location", "Newark, NJ")
        budget_range = data.get("budget_range", {"min": 0, "max": 1000})
        
        # Simulate material search
        materials = [
            {
                "material_id": "lumber_2x4_001",
                "name": "2x4 Pressure Treated Lumber",
                "category": "lumber",
                "description": "8ft 2x4 pressure treated pine lumber",
                "supplier": "home_depot",
                "price_per_unit": 8.97,
                "unit": "each",
                "availability": "In Stock",
                "quality_rating": 4.2,
                "customer_reviews": 127,
                "specifications": {
                    "length": "8ft",
                    "width": "3.5in", 
                    "thickness": "1.5in",
                    "grade": "Construction Grade",
                    "treatment": "Pressure Treated"
                }
            },
            {
                "material_id": "concrete_mix_001",
                "name": "Quikrete Concrete Mix",
                "category": "concrete",
                "description": "80lb bag of concrete mix",
                "supplier": "lowes",
                "price_per_unit": 6.47,
                "unit": "bag",
                "availability": "In Stock",
                "quality_rating": 4.5,
                "customer_reviews": 89,
                "specifications": {
                    "weight": "80lb",
                    "coverage": "0.6 cubic feet",
                    "strength": "4000 PSI",
                    "set_time": "24 hours"
                }
            }
        ]
        
        # Filter by category and keywords
        filtered_materials = materials
        if category:
            filtered_materials = [m for m in filtered_materials if category.lower() in m["category"].lower()]
        
        if keywords:
            keyword_filtered = []
            for material in filtered_materials:
                for keyword in keywords:
                    if keyword.lower() in material["name"].lower() or keyword.lower() in material["description"].lower():
                        keyword_filtered.append(material)
                        break
            filtered_materials = keyword_filtered
        
        return self.create_response(True, {
            "search_criteria": {
                "category": category,
                "keywords": keywords,
                "location": location,
                "budget_range": budget_range
            },
            "total_found": len(filtered_materials),
            "materials": filtered_materials
        })
    
    def get_recommendations(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Get material recommendations"""
        project_type = data.get("project_type", "residential")
        budget = data.get("budget", "moderate")
        quality_preference = data.get("quality_preference", "balanced")
        location = data.get("location", "Newark, NJ")
        
        recommendations = {
            "project_type": project_type,
            "budget": budget,
            "quality_preference": quality_preference,
            "recommended_materials": [
                {
                    "category": "Foundation",
                    "materials": [
                        {"name": "Concrete Mix", "brand": "Quikrete", "reason": "Reliable strength and consistency"},
                        {"name": "Rebar", "brand": "Generic", "reason": "Good value for reinforcement"}
                    ]
                },
                {
                    "category": "Framing",
                    "materials": [
                        {"name": "2x4 Lumber", "brand": "Home Depot", "reason": "Good quality-price ratio"},
                        {"name": "Plywood Sheathing", "brand": "OSB", "reason": "Cost-effective structural sheathing"}
                    ]
                }
            ],
            "budget_breakdown": {
                "foundation": "25%",
                "framing": "30%",
                "mep": "20%",
                "finishing": "25%"
            }
        }
        
        return self.create_response(True, recommendations)
    
    def get_suppliers(self) -> Dict[str, Any]:
        """Get all suppliers"""
        return self.create_response(True, {
            "suppliers": self.suppliers,
            "total_suppliers": len(self.suppliers)
        })
    
    def compare_prices(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Compare prices across suppliers"""
        material_ids = data.get("material_ids", [])
        location = data.get("location", "Newark, NJ")
        quantity = data.get("quantity", 1)
        
        comparisons = []
        for material_id in material_ids:
            comparison = {
                "material_id": material_id,
                "material_name": f"Material {material_id}",
                "suppliers": [
                    {
                        "supplier": "home_depot",
                        "price": 8.97 * quantity,
                        "total_cost": 8.97 * quantity,
                        "delivery_cost": 79 if quantity > 10 else 0,
                        "availability": "In Stock",
                        "rating": 4.2
                    },
                    {
                        "supplier": "lowes",
                        "price": 9.25 * quantity,
                        "total_cost": 9.25 * quantity,
                        "delivery_cost": 75 if quantity > 10 else 0,
                        "availability": "In Stock",
                        "rating": 4.1
                    }
                ]
            }
            comparisons.append(comparison)
        
        return self.create_response(True, {
            "location": location,
            "quantity": quantity,
            "comparisons": comparisons
        })
    
    def optimize_costs(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize material costs"""
        material_requirements = data.get("material_requirements", [])
        location = data.get("location", "Newark, NJ")
        budget_limit = data.get("budget_limit", 2000)
        
        optimization = {
            "total_estimated_cost": 1850,
            "budget_limit": budget_limit,
            "savings_opportunities": [
                {
                    "material": "2x4 Lumber",
                    "current_supplier": "home_depot",
                    "recommended_supplier": "menards",
                    "savings": 15.50,
                    "reason": "Bulk discount available"
                },
                {
                    "material": "Concrete Mix",
                    "current_supplier": "lowes",
                    "recommended_supplier": "home_depot",
                    "savings": 8.75,
                    "reason": "Sale price this week"
                }
            ],
            "total_savings": 24.25,
            "optimized_cost": 1825.75,
            "recommendations": [
                "Buy lumber in bulk from Menards",
                "Take advantage of Home Depot's concrete sale",
                "Consider delivery for large orders to save on multiple trips"
            ]
        }
        
        return self.create_response(True, optimization)
    
    def analyze_quality(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze material quality"""
        material_id = data.get("material_id", "")
        
        analysis = {
            "material_id": material_id,
            "quality_score": 87,
            "durability_rating": 4.3,
            "customer_satisfaction": 4.1,
            "value_rating": 4.0,
            "analysis_summary": "Good quality material with solid performance characteristics and positive customer feedback",
            "strengths": [
                "Consistent quality across batches",
                "Good durability for intended use",
                "Positive customer reviews",
                "Reliable supplier"
            ],
            "considerations": [
                "Price point is mid-range",
                "May require additional treatment for extreme conditions"
            ],
            "recommendation": "Recommended for standard construction applications"
        }
        
        return self.create_response(True, analysis)






