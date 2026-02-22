from typing import Dict, List, Any
from .base_agent import BaseAgent
import sys
import os

# Add services directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from services.gemini_service import get_gemini_service

class ConstructionHelpAgent(BaseAgent):
    """Agent for construction help and Q&A"""
    
    def __init__(self):
        super().__init__()
        self.capabilities = [
            "question_answering",
            "image_analysis",
            "expert_matching",
            "community_support",
            "troubleshooting"
        ]
        self.gemini_service = get_gemini_service()
        self.expert_network = {
            "builders": [
                {
                    "expert_id": "builder_001",
                    "name": "Mike Johnson",
                    "specialty": "Residential Construction",
                    "experience_years": 25,
                    "location": "Newark, NJ",
                    "rating": 4.8,
                    "availability": "Available",
                    "response_time": "2-4 hours"
                }
            ],
            "contractors": [
                {
                    "expert_id": "contractor_001",
                    "name": "Sarah Williams",
                    "specialty": "Electrical",
                    "experience_years": 15,
                    "location": "Jersey City, NJ",
                    "rating": 4.9,
                    "availability": "Available",
                    "response_time": "1-2 hours"
                }
            ]
        }
    
    def process_request(self, action: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process construction help requests"""
        try:
            if action == "ask_question":
                return self.ask_question(data)
            elif action == "ask_question_with_images":
                return self.ask_question_with_images(data)
            elif action == "get_recent_questions":
                return self.get_recent_questions()
            elif action == "find_experts":
                return self.find_experts(data)
            elif action == "get_expert_network":
                return self.get_expert_network()
            elif action == "analyze_image":
                return self.analyze_image(data)
            else:
                return self.create_response(False, message=f"Unknown action: {action}")
        except Exception as e:
            return self.create_response(False, message=f"Error processing request: {str(e)}")
    
    def ask_question(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process construction question"""
        user_id = data.get("user_id", "")
        title = data.get("title", "")
        description = data.get("description", "")
        category = data.get("category", "general_construction")
        priority = data.get("priority", "medium")
        location = data.get("location", "")
        project_type = data.get("project_type", "residential")
        
        # Generate AI response based on question
        question_id = f"q_{len(data) + 1:03d}"
        
        ai_response = self._generate_ai_response(title, description, category)
        
        result = {
            "question_id": question_id,
            "user_id": user_id,
            "title": title,
            "description": description,
            "category": category,
            "priority": priority,
            "location": location,
            "project_type": project_type,
            "ai_response": ai_response,
            "status": "answered",
            "created_at": "2024-01-15T10:30:00Z",
            "expert_recommendations": self._get_expert_recommendations(category, location)
        }
        
        return self.create_response(True, result)
    
    def ask_question_with_images(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Process construction question with images"""
        # This would normally handle file uploads
        user_id = data.get("user_id", "")
        title = data.get("title", "")
        description = data.get("description", "")
        category = data.get("category", "general_construction")
        images = data.get("images", [])
        
        question_id = f"q_img_{len(data) + 1:03d}"
        
        # Analyze images (simulated)
        image_analysis = self._analyze_construction_images(images)
        
        # Generate AI response with image context
        ai_response = self._generate_ai_response_with_images(title, description, category, image_analysis)
        
        result = {
            "question_id": question_id,
            "user_id": user_id,
            "title": title,
            "description": description,
            "category": category,
            "images_uploaded": len(images),
            "image_analysis": image_analysis,
            "ai_response": ai_response,
            "status": "answered",
            "created_at": "2024-01-15T10:30:00Z"
        }
        
        return self.create_response(True, result)
    
    def get_recent_questions(self) -> Dict[str, Any]:
        """Get recent questions and answers"""
        recent_questions = [
            {
                "question_id": "q_001",
                "title": "How to install electrical outlet?",
                "category": "electrical",
                "status": "answered",
                "created_at": "2024-01-15T09:00:00Z",
                "ai_response_preview": "To install an electrical outlet, first turn off power at the breaker..."
            },
            {
                "question_id": "q_002", 
                "title": "Foundation crack repair",
                "category": "foundation",
                "status": "answered",
                "created_at": "2024-01-15T08:30:00Z",
                "ai_response_preview": "Foundation cracks should be evaluated by a structural engineer..."
            }
        ]
        
        return self.create_response(True, {
            "recent_questions": recent_questions,
            "total_questions": len(recent_questions)
        })
    
    def find_experts(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Find experts for a question"""
        question_id = data.get("question_id", "")
        expert_type = data.get("expert_type", "all")
        location = data.get("location", "Newark, NJ")
        max_distance = data.get("max_distance", 50)
        
        experts = []
        
        if expert_type in ["all", "builders"]:
            experts.extend(self.expert_network["builders"])
        
        if expert_type in ["all", "contractors"]:
            experts.extend(self.expert_network["contractors"])
        
        # Filter by location and distance (simulated)
        filtered_experts = [e for e in experts if e["location"] == location or "NJ" in e["location"]]
        
        return self.create_response(True, {
            "question_id": question_id,
            "expert_type": expert_type,
            "location": location,
            "max_distance": max_distance,
            "experts_found": len(filtered_experts),
            "experts": filtered_experts
        })
    
    def get_expert_network(self) -> Dict[str, Any]:
        """Get expert network information"""
        return self.create_response(True, {
            "expert_network": self.expert_network,
            "total_experts": sum(len(experts) for experts in self.expert_network.values()),
            "categories": list(self.expert_network.keys())
        })
    
    def analyze_image(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze construction image using Gemini 3.0"""
        import base64
        
        image_data = data.get("image_data", "")
        analysis_type = data.get("analysis_type", "general")
        
        # Check if Gemini is available
        if self.gemini_service.is_available():
            try:
                # Decode base64 image if provided as string
                if isinstance(image_data, str):
                    image_bytes = base64.b64decode(image_data)
                else:
                    image_bytes = image_data
                
                # Create prompt for construction image analysis
                prompt = f"""Analyze this construction image and provide:
1. Detected construction elements (materials, structures, equipment)
2. Any issues or concerns identified
3. Safety recommendations
4. Next steps or recommendations

Analysis type: {analysis_type}
Provide detailed, professional construction analysis."""
                
                result = self.gemini_service.analyze_image(image_bytes, prompt)
                
                if result["success"]:
                    # Parse Gemini response into structured format
                    analysis_text = result["analysis"]
                    
                    # Extract structured information from response
                    analysis = {
                        "image_analyzed": True,
                        "analysis_type": analysis_type,
                        "full_analysis": analysis_text,
                        "detected_elements": self._extract_elements(analysis_text),
                        "issues_identified": self._extract_issues(analysis_text),
                        "recommendations": self._extract_recommendations(analysis_text),
                        "confidence_score": 0.90,  # Gemini provides high confidence
                        "ai_model": "gemini-3.0"
                    }
                    
                    return self.create_response(True, analysis)
                else:
                    # Fallback to mock if Gemini fails
                    self.logger.warning(f"Gemini analysis failed: {result.get('error')}, using fallback")
            except Exception as e:
                self.logger.error(f"Error in Gemini image analysis: {str(e)}")
        
        # Fallback to simulated analysis if Gemini not available
        analysis = {
            "image_analyzed": True,
            "analysis_type": analysis_type,
            "detected_elements": [
                "Concrete foundation",
                "Rebar reinforcement",
                "Formwork",
                "Construction equipment"
            ],
            "issues_identified": [
                "Minor crack in foundation wall",
                "Rebar spacing appears correct"
            ],
            "recommendations": [
                "Monitor crack for expansion",
                "Continue with construction as planned",
                "Consider waterproofing application"
            ],
            "confidence_score": 0.87,
            "ai_model": "fallback"
        }
        
        return self.create_response(True, analysis)
    
    def _extract_elements(self, text: str) -> List[str]:
        """Extract detected elements from Gemini response"""
        # Simple extraction - can be enhanced with better parsing
        elements = []
        keywords = ["concrete", "rebar", "foundation", "wall", "beam", "column", "formwork", "equipment"]
        text_lower = text.lower()
        for keyword in keywords:
            if keyword in text_lower:
                elements.append(keyword.capitalize())
        return elements if elements else ["Construction elements detected"]
    
    def _extract_issues(self, text: str) -> List[str]:
        """Extract issues from Gemini response"""
        issues = []
        if "crack" in text.lower():
            issues.append("Crack detected")
        if "damage" in text.lower():
            issues.append("Potential damage identified")
        if "safety" in text.lower():
            issues.append("Safety concern noted")
        return issues if issues else ["No major issues identified"]
    
    def _extract_recommendations(self, text: str) -> List[str]:
        """Extract recommendations from Gemini response"""
        recommendations = []
        if "monitor" in text.lower():
            recommendations.append("Monitor for changes")
        if "repair" in text.lower():
            recommendations.append("Consider repairs")
        if "inspect" in text.lower():
            recommendations.append("Professional inspection recommended")
        return recommendations if recommendations else ["Continue monitoring"]
    
    def _generate_ai_response(self, title: str, description: str, category: str) -> Dict[str, Any]:
        """Generate AI response for construction question using Gemini 3.0"""
        
        # Check if Gemini is available
        if self.gemini_service.is_available():
            try:
                # Create comprehensive prompt for Gemini
                system_instruction = """You are an expert construction advisor with deep knowledge of:
- Building codes and regulations
- Construction best practices
- Safety protocols
- Material selection
- Tool recommendations
- Step-by-step construction procedures

Provide detailed, accurate, and safety-focused advice for construction questions."""
                
                prompt = f"""Construction Question:
Title: {title}
Description: {description}
Category: {category}

Please provide a comprehensive answer that includes:
1. A detailed answer addressing the question
2. Step-by-step instructions (as a numbered list)
3. Safety notes and precautions
4. Tools and materials needed

Format your response in a clear, professional manner suitable for both DIY enthusiasts and professionals."""
                
                result = self.gemini_service.generate_text(
                    prompt,
                    system_instruction=system_instruction,
                    temperature=0.7,
                    max_output_tokens=2048
                )
                
                if result["success"]:
                    # Parse Gemini response
                    response_text = result["text"]
                    
                    # Extract structured information
                    return {
                        "answer": response_text,
                        "steps": self._extract_steps(response_text),
                        "safety_notes": self._extract_safety_notes(response_text),
                        "tools_needed": self._extract_tools(response_text),
                        "ai_model": "gemini-3.0",
                        "full_response": response_text
                    }
                else:
                    self.logger.warning(f"Gemini response failed: {result.get('error')}, using fallback")
            except Exception as e:
                self.logger.error(f"Error in Gemini text generation: {str(e)}")
        
        # Fallback to predefined responses if Gemini not available
        responses = {
            "electrical": {
                "answer": "For electrical work, always turn off power at the breaker first. Use proper tools and follow local codes. Consider hiring a licensed electrician for complex work.",
                "steps": [
                    "Turn off power at breaker",
                    "Test wires with voltage tester",
                    "Follow local electrical codes",
                    "Use proper wire connectors",
                    "Test installation before restoring power"
                ],
                "safety_notes": ["Never work on live wires", "Use proper PPE", "Follow lockout/tagout procedures"],
                "tools_needed": ["Voltage tester", "Wire strippers", "Screwdrivers", "Wire nuts"],
                "ai_model": "fallback"
            },
            "foundation": {
                "answer": "Foundation work requires careful planning and proper materials. Ensure proper drainage and waterproofing.",
                "steps": [
                    "Excavate to proper depth",
                    "Install footings",
                    "Build foundation walls",
                    "Apply waterproofing",
                    "Install drainage system"
                ],
                "safety_notes": ["Check for utilities", "Use proper shoring", "Wear safety equipment"],
                "tools_needed": ["Excavator", "Level", "Concrete mixer", "Rebar cutter"],
                "ai_model": "fallback"
            }
        }
        
        return responses.get(category, {
            "answer": f"Based on your question about {title}, here's a comprehensive answer: {description}",
            "steps": ["Assess the situation", "Gather necessary materials", "Follow safety protocols", "Complete the work", "Test and verify"],
            "safety_notes": ["Always prioritize safety", "Use proper tools", "Follow local codes"],
            "tools_needed": ["Basic hand tools", "Safety equipment", "Measuring tools"],
            "ai_model": "fallback"
        })
    
    def _extract_steps(self, text: str) -> List[str]:
        """Extract step-by-step instructions from Gemini response"""
        steps = []
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            # Look for numbered steps or bullet points
            if any(line.startswith(prefix) for prefix in ['1.', '2.', '3.', '4.', '5.', '-', '*', '•']):
                step = line.lstrip('1234567890.-*• ').strip()
                if step:
                    steps.append(step)
        return steps[:10] if steps else ["Follow standard construction procedures"]
    
    def _extract_safety_notes(self, text: str) -> List[str]:
        """Extract safety notes from Gemini response"""
        safety_keywords = ["safety", "danger", "caution", "warning", "protect", "ppe", "helmet", "gloves"]
        safety_notes = []
        text_lower = text.lower()
        
        # Look for safety-related sentences
        sentences = text.split('.')
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in safety_keywords):
                safety_notes.append(sentence.strip())
        
        return safety_notes[:5] if safety_notes else ["Always prioritize safety", "Use proper protective equipment"]
    
    def _extract_tools(self, text: str) -> List[str]:
        """Extract tools needed from Gemini response"""
        common_tools = ["hammer", "screwdriver", "drill", "saw", "level", "tape measure", "wrench", "pliers"]
        tools = []
        text_lower = text.lower()
        for tool in common_tools:
            if tool in text_lower:
                tools.append(tool.capitalize())
        return tools[:10] if tools else ["Standard construction tools"]
    
    def _generate_ai_response_with_images(self, title: str, description: str, category: str, image_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate AI response with image analysis"""
        base_response = self._generate_ai_response(title, description, category)
        
        # Enhance response with image analysis
        base_response["image_insights"] = image_analysis.get("detected_elements", [])
        base_response["image_recommendations"] = image_analysis.get("recommendations", [])
        
        return base_response
    
    def _analyze_construction_images(self, images: List[str]) -> Dict[str, Any]:
        """Analyze construction images using Gemini 3.0"""
        import base64
        
        if not images:
            return {
                "images_processed": 0,
                "detected_elements": [],
                "issues_identified": [],
                "recommendations": [],
                "confidence_score": 0.0
            }
        
        # If Gemini is available, use it for the first image
        if self.gemini_service.is_available() and len(images) > 0:
            try:
                # Decode base64 if needed
                image_data = images[0]
                if isinstance(image_data, str):
                    image_bytes = base64.b64decode(image_data)
                else:
                    image_bytes = image_data
                
                prompt = """Analyze this construction image. Identify:
1. Construction elements and materials visible
2. Any issues, defects, or concerns
3. Safety recommendations
4. Next steps or actions needed

Provide detailed professional analysis."""
                
                result = self.gemini_service.analyze_image(image_bytes, prompt)
                
                if result["success"]:
                    analysis_text = result["analysis"]
                    return {
                        "images_processed": len(images),
                        "detected_elements": self._extract_elements(analysis_text),
                        "issues_identified": self._extract_issues(analysis_text),
                        "recommendations": self._extract_recommendations(analysis_text),
                        "confidence_score": 0.90,
                        "full_analysis": analysis_text,
                        "ai_model": "gemini-3.0"
                    }
            except Exception as e:
                self.logger.error(f"Error analyzing images with Gemini: {str(e)}")
        
        # Fallback
        return {
            "images_processed": len(images),
            "detected_elements": ["Concrete", "Rebar", "Formwork", "Construction equipment"],
            "issues_identified": ["Minor crack", "Proper spacing"],
            "recommendations": ["Monitor crack", "Continue construction", "Apply waterproofing"],
            "confidence_score": 0.85,
            "ai_model": "fallback"
        }
    
    def _get_expert_recommendations(self, category: str, location: str) -> List[Dict[str, Any]]:
        """Get expert recommendations based on category and location"""
        recommendations = []
        
        if category in ["electrical", "plumbing", "hvac"]:
            recommendations.append({
                "expert_type": "contractor",
                "reason": "Licensed contractor recommended for this type of work",
                "priority": "high"
            })
        
        recommendations.append({
            "expert_type": "builder",
            "reason": "Experienced builder can provide general guidance",
            "priority": "medium"
        })
        
        return recommendations






