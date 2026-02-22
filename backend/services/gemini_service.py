"""
Gemini 3.0 AI Service
Provides integration with Google's Gemini 3.0 API for AI-powered features
"""

import os
from typing import Dict, List, Any, Optional
import logging
from dotenv import load_dotenv

load_dotenv()

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    logging.warning("Google Generative AI SDK not installed. Install with: pip install google-generativeai")

logger = logging.getLogger(__name__)


class GeminiService:
    """Service for interacting with Google Gemini 3.0 API"""
    
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        # Default to stable free-tier model (gemini-pro)
        # This is the most widely available model that works with v1beta API
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-pro")
        # Free tier models (v1beta API compatible):
        # - gemini-pro (stable, free tier - DEFAULT - works with v1beta)
        # - gemini-1.5-pro (more capable, free tier - if available)
        # - gemini-2.0-flash-exp (experimental, free tier - if available)
        # Gemini 2.5 models (generally available, may require paid plan):
        # - gemini-2.5-pro (complex reasoning, coding, multimodal - recommended)
        # - gemini-2.5-flash (fast and efficient)
        # - gemini-2.5-flash-lite (most cost-efficient, fastest)
        # Paid tier models (require subscription):
        # - gemini-3-pro-preview (Gemini 3 Pro - requires paid plan)
        # - gemini-3.0-flash (if available - requires paid plan)
        # - gemini-3.0-pro (if available - requires paid plan)
        self.client = None
        
        # Print model name for debugging (always visible)
        print(f"🔧 Gemini Service: Attempting to use model: {self.model_name}")
        logger.info(f"Gemini Service: Attempting to use model: {self.model_name}")
        
        if not GEMINI_AVAILABLE:
            logger.error("Google Generative AI SDK not available")
            return
            
        if not self.api_key:
            logger.warning("GEMINI_API_KEY not found in environment variables")
            return
        
        try:
            genai.configure(api_key=self.api_key)
            
            # Try to list available models first (for debugging)
            try:
                available_models = [m.name for m in genai.list_models()]
                logger.debug(f"Available models: {available_models[:5]}...")  # Log first 5
            except:
                pass  # Ignore if listing fails
            
            self.client = genai.GenerativeModel(self.model_name)
            # Print success message (always visible)
            print(f"✅ Gemini service initialized with model: {self.model_name}")
            logger.info(f"✅ Gemini service initialized with model: {self.model_name}")
        except Exception as e:
            error_msg = str(e)
            # Print error message (always visible)
            print(f"⚠️ Failed to initialize with model '{self.model_name}': {error_msg}")
            logger.warning(f"⚠️ Failed to initialize with model '{self.model_name}': {error_msg}")
            
            # Check if it's a quota/access error for paid models
            is_quota_error = "quota" in error_msg.lower() or "violations" in error_msg.lower() or "limit" in error_msg.lower()
            is_paid_model = "3" in self.model_name or "pro-preview" in self.model_name or "2.5" in self.model_name
            is_model_not_found = "not found" in error_msg.lower() or "404" in error_msg
            # gemini-1.5-flash is not available with v1beta API, so treat it as not found
            is_incompatible_model = "1.5-flash" in self.model_name
            
            # Try different fallback models in order (v1beta compatible)
            fallback_models = [
                "gemini-2.5-pro",  # Gemini 2.5 Pro - recommended for best performance
                "gemini-2.5-flash",  # Gemini 2.5 Flash - fast and efficient
                "gemini-2.5-flash-lite",  # Gemini 2.5 Flash-Lite - most cost-efficient
                "gemini-pro",  # Stable model that works with v1beta API
                "gemini-1.5-pro",  # Alternative if available
                "gemini-2.0-flash-exp",  # Experimental if available
            ]
            
            # Try fallback models
            if is_paid_model or is_quota_error or is_model_not_found or is_incompatible_model:
                for fallback_model in fallback_models:
                    print(f"🔄 Attempting fallback to: {fallback_model}")
                    logger.info(f"🔄 Attempting fallback to {fallback_model}")
                    try:
                        self.client = genai.GenerativeModel(fallback_model)
                        self.model_name = fallback_model
                        print(f"✅ Successfully initialized with model: {fallback_model}")
                        logger.info(f"✅ Successfully initialized with fallback model: {fallback_model}")
                        break
                    except Exception as fallback_error:
                        print(f"   ❌ {fallback_model} failed: {str(fallback_error)[:100]}")
                        logger.debug(f"Fallback {fallback_model} failed: {str(fallback_error)}")
                        continue
                else:
                    # All fallbacks failed
                    print(f"❌ All model attempts failed. Please check your API key and available models.")
                    logger.error(f"❌ All fallback models failed")
                    self.client = None
            else:
                self.client = None
    
    def is_available(self) -> bool:
        """Check if Gemini service is available"""
        return GEMINI_AVAILABLE and self.client is not None and self.api_key is not None
    
    def generate_text(self, prompt: str, system_instruction: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """
        Generate text response using Gemini
        
        Args:
            prompt: The user prompt/question
            system_instruction: Optional system instruction for the model
            **kwargs: Additional generation parameters (temperature, max_tokens, etc.)
        
        Returns:
            Dict with 'success', 'text', 'error' keys
        """
        if not self.is_available():
            return {
                "success": False,
                "text": None,
                "error": "Gemini service not available. Check API key and SDK installation."
            }
        
        # Fallback models to try if the current model fails
        fallback_models = [
            "gemini-2.5-pro",  # Gemini 2.5 Pro - recommended for best performance
            "gemini-2.5-flash",  # Gemini 2.5 Flash - fast and efficient
            "gemini-2.5-flash-lite",  # Gemini 2.5 Flash-Lite - most cost-efficient
            "gemini-pro",  # Stable model that works with v1beta API
            "gemini-1.5-pro",  # Alternative if available
            "gemini-2.0-flash-exp",  # Experimental if available
        ]
        
        # Try the current model first, then fallbacks if it fails
        models_to_try = [self.model_name] + [m for m in fallback_models if m != self.model_name]
        
        last_error = None
        for model_name_to_try in models_to_try:
            try:
                generation_config = {
                    "temperature": kwargs.get("temperature", 0.7),
                    "top_p": kwargs.get("top_p", 0.95),
                    "top_k": kwargs.get("top_k", 40),
                    "max_output_tokens": kwargs.get("max_output_tokens", 8192),
                }
                
                if system_instruction:
                    model = genai.GenerativeModel(
                        model_name=model_name_to_try,
                        system_instruction=system_instruction,
                        generation_config=generation_config
                    )
                else:
                    model = genai.GenerativeModel(
                        model_name=model_name_to_try,
                        generation_config=generation_config
                    )
                
                response = model.generate_content(prompt)
                
                # If we used a fallback model, update self.model_name for future calls
                if model_name_to_try != self.model_name:
                    logger.info(f"Successfully used fallback model: {model_name_to_try}")
                    self.model_name = model_name_to_try
                
                return {
                    "success": True,
                    "text": response.text,
                    "usage": {
                        "prompt_tokens": response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else None,
                        "completion_tokens": response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else None,
                    }
                }
            except Exception as e:
                error_msg = str(e)
                last_error = error_msg
                is_model_not_found = "not found" in error_msg.lower() or "404" in error_msg
                is_incompatible = "1.5-flash" in model_name_to_try
                is_quota_error = "quota" in error_msg.lower() or "violations" in error_msg.lower() or "limit" in error_msg.lower()
                
                # If it's a model not found error, incompatible model, or quota error, try next fallback
                if is_model_not_found or is_incompatible or is_quota_error:
                    error_type = "quota limit" if is_quota_error else ("not found" if is_model_not_found else "incompatible")
                    logger.warning(f"Model {model_name_to_try} failed ({error_type}): {error_msg[:150]}, trying next fallback...")
                    continue
                else:
                    # For other errors, log and return
                    logger.error(f"Error generating text with Gemini model {model_name_to_try}: {error_msg}")
                    break
        
        # All models failed
        logger.error(f"Error generating text with Gemini: {last_error}")
        return {
            "success": False,
            "text": None,
            "error": last_error or "All model attempts failed"
        }
    
    def analyze_image(self, image_data: bytes, prompt: str, mime_type: str = "image/jpeg") -> Dict[str, Any]:
        """
        Analyze image using Gemini vision capabilities
        
        Args:
            image_data: Image bytes
            prompt: Question or instruction about the image
            mime_type: MIME type of the image (image/jpeg, image/png, etc.)
        
        Returns:
            Dict with 'success', 'analysis', 'error' keys
        """
        if not self.is_available():
            return {
                "success": False,
                "analysis": None,
                "error": "Gemini service not available. Check API key and SDK installation."
            }
        
        # Fallback models to try if the current model fails
        fallback_models = [
            "gemini-2.5-pro",  # Gemini 2.5 Pro - recommended for best performance
            "gemini-2.5-flash",  # Gemini 2.5 Flash - fast and efficient
            "gemini-2.5-flash-lite",  # Gemini 2.5 Flash-Lite - most cost-efficient
            "gemini-pro",  # Stable model that works with v1beta API
            "gemini-1.5-pro",  # Alternative if available
            "gemini-2.0-flash-exp",  # Experimental if available
        ]
        
        # Try the current model first, then fallbacks if it fails
        models_to_try = [self.model_name] + [m for m in fallback_models if m != self.model_name]
        
        last_error = None
        for model_name_to_try in models_to_try:
            try:
                import PIL.Image
                import io
                
                # Convert bytes to PIL Image
                image = PIL.Image.open(io.BytesIO(image_data))
                
                model = genai.GenerativeModel(model_name_to_try)
                response = model.generate_content([prompt, image])
                
                # If we used a fallback model, update self.model_name for future calls
                if model_name_to_try != self.model_name:
                    logger.info(f"Successfully used fallback model for image analysis: {model_name_to_try}")
                    self.model_name = model_name_to_try
                
                return {
                    "success": True,
                    "analysis": response.text,
                    "usage": {
                        "prompt_tokens": response.usage_metadata.prompt_token_count if hasattr(response, 'usage_metadata') else None,
                        "completion_tokens": response.usage_metadata.candidates_token_count if hasattr(response, 'usage_metadata') else None,
                    }
                }
            except Exception as e:
                error_msg = str(e)
                last_error = error_msg
                is_model_not_found = "not found" in error_msg.lower() or "404" in error_msg
                is_incompatible = "1.5-flash" in model_name_to_try
                is_quota_error = "quota" in error_msg.lower() or "violations" in error_msg.lower() or "limit" in error_msg.lower()
                
                # If it's a model not found error, incompatible model, or quota error, try next fallback
                if is_model_not_found or is_incompatible or is_quota_error:
                    error_type = "quota limit" if is_quota_error else ("not found" if is_model_not_found else "incompatible")
                    logger.warning(f"Model {model_name_to_try} failed for image analysis ({error_type}): {error_msg[:150]}, trying next fallback...")
                    continue
                else:
                    # For other errors, log and return
                    logger.error(f"Error analyzing image with Gemini model {model_name_to_try}: {error_msg}")
                    break
        
        # All models failed
        logger.error(f"Error analyzing image with Gemini: {last_error}")
        return {
            "success": False,
            "analysis": None,
            "error": last_error or "All model attempts failed"
        }
    
    def generate_structured_response(self, prompt: str, format_instruction: str) -> Dict[str, Any]:
        """
        Generate structured response (e.g., JSON) from Gemini
        
        Args:
            prompt: The user prompt
            format_instruction: Instructions on the expected format
        
        Returns:
            Dict with structured response
        """
        full_prompt = f"{prompt}\n\nFormat your response as: {format_instruction}"
        return self.generate_text(full_prompt)
    
    def chat(self, messages: List[Dict[str, str]], system_instruction: Optional[str] = None) -> Dict[str, Any]:
        """
        Chat with Gemini using conversation history
        
        Args:
            messages: List of message dicts with 'role' and 'content' keys
            system_instruction: Optional system instruction
        
        Returns:
            Dict with 'success', 'text', 'error' keys
        """
        if not self.is_available():
            return {
                "success": False,
                "text": None,
                "error": "Gemini service not available"
            }
        
        try:
            # Build conversation context
            conversation_prompt = "\n".join([
                f"{msg['role'].upper()}: {msg['content']}" 
                for msg in messages
            ])
            
            return self.generate_text(conversation_prompt, system_instruction)
        except Exception as e:
            logger.error(f"Error in chat with Gemini: {str(e)}")
            return {
                "success": False,
                "text": None,
                "error": str(e)
            }


# Global instance
_gemini_service = None

def get_gemini_service() -> GeminiService:
    """Get or create global Gemini service instance"""
    global _gemini_service
    if _gemini_service is None:
        _gemini_service = GeminiService()
    return _gemini_service

