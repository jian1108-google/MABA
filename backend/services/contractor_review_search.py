"""
Contractor Review Search Service
Searches for reviews and ratings for contractors by name
"""

import os
import logging
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import httpx

load_dotenv()

logger = logging.getLogger(__name__)


class ContractorReviewSearch:
    """Search for contractor reviews using Google Places API and web scraping"""
    
    def __init__(self):
        """Initialize review search service"""
        self.google_places_api_key = os.getenv("GOOGLE_PLACES_API_KEY")
        self.google_places_enabled = bool(self.google_places_api_key)
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        if self.google_places_enabled:
            logger.info("✅ Google Places API enabled for review search")
        else:
            logger.info("⚠️ Google Places API key not found. Review search will be limited")
    
    def search_reviews_by_name(
        self,
        contractor_name: str,
        location: Optional[str] = None,
        zipcode: Optional[str] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """
        Search for reviews for a contractor by name
        
        Args:
            contractor_name: Name of the contractor/business
            location: Optional location (city, state or full address)
            zipcode: Optional zip code
            limit: Maximum number of reviews to return
            
        Returns:
            Dictionary with contractor info, rating, and reviews
        """
        # Try Google Places API first
        if self.google_places_enabled:
            try:
                result = self._search_google_places(contractor_name, location, zipcode, limit)
                if result:
                    return result
            except Exception as e:
                logger.warning(f"Google Places search failed: {str(e)}")
        
        # Fallback: Try web scraping
        try:
            result = self._search_web(contractor_name, location, zipcode, limit)
            if result:
                return result
        except Exception as e:
            logger.warning(f"Web search failed: {str(e)}")
        
        # Return empty result if all methods fail
        return {
            "contractor_name": contractor_name,
            "rating": 0.0,
            "total_reviews": 0,
            "reviews": [],
            "sources": [],
            "found": False
        }
    
    def _search_google_places(
        self,
        name: str,
        location: Optional[str],
        zipcode: Optional[str],
        limit: int
    ) -> Optional[Dict[str, Any]]:
        """Search using Google Places API"""
        if not self.google_places_enabled:
            return None
        
        try:
            # Build search query
            query = name
            if location:
                query += f" {location}"
            elif zipcode:
                query += f" {zipcode}"
            
            # Text Search API
            url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
            params = {
                "query": query,
                "key": self.google_places_api_key,
                "type": "establishment"
            }
            
            with httpx.Client(timeout=10.0) as client:
                response = client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") != "OK" or not data.get("results"):
                return None
            
            # Get the first result (most relevant)
            place = data["results"][0]
            place_id = place.get("place_id")
            
            if not place_id:
                return None
            
            # Get place details including reviews
            details = self._get_place_details(place_id)
            if not details:
                return None
            
            # Format reviews
            reviews = []
            for review in details.get("reviews", [])[:limit]:
                reviews.append({
                    "review_id": f"google_{review.get('time', 0)}",
                    "reviewer_name": review.get("author_name", "Anonymous"),
                    "rating": review.get("rating", 0),
                    "review_text": review.get("text", ""),
                    "date": self._format_review_date(review.get("time", 0)),
                    "source": "Google",
                    "verified": True,
                    "helpful_count": 0
                })
            
            return {
                "contractor_name": details.get("name", name),
                "rating": details.get("rating", 0.0),
                "total_reviews": details.get("user_ratings_total", 0),
                "reviews": reviews,
                "address": details.get("formatted_address", ""),
                "phone": details.get("formatted_phone_number", ""),
                "website": details.get("website", ""),
                "sources": ["Google Places"],
                "found": True,
                "place_id": place_id
            }
        
        except Exception as e:
            logger.error(f"Google Places API error: {str(e)}")
            return None
    
    def _get_place_details(self, place_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a place including reviews"""
        if not self.google_places_api_key:
            return None
        
        try:
            url = "https://maps.googleapis.com/maps/api/place/details/json"
            params = {
                "place_id": place_id,
                "key": self.google_places_api_key,
                "fields": "name,rating,user_ratings_total,reviews,formatted_address,formatted_phone_number,website"
            }
            
            with httpx.Client(timeout=10.0) as client:
                response = client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "OK":
                return data.get("result", {})
            
            return None
        
        except Exception as e:
            logger.error(f"Error getting place details: {str(e)}")
            return None
    
    def _search_web(
        self,
        name: str,
        location: Optional[str],
        zipcode: Optional[str],
        limit: int
    ) -> Optional[Dict[str, Any]]:
        """
        Fallback web search for reviews
        This is a basic implementation - can be enhanced with actual web scraping
        """
        # For now, return None - can be enhanced with web scraping libraries
        # like BeautifulSoup, Selenium, etc. to scrape Google, Yelp, etc.
        return None
    
    def _format_review_date(self, timestamp: int) -> str:
        """Format timestamp to date string"""
        try:
            from datetime import datetime
            dt = datetime.fromtimestamp(timestamp)
            return dt.strftime("%Y-%m-%d")
        except:
            return ""
    
    def search_reviews_for_multiple_contractors(
        self,
        contractors: List[Dict[str, Any]],
        limit_per_contractor: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Search reviews for multiple contractors
        
        Args:
            contractors: List of contractor dictionaries (must have 'name' field)
            limit_per_contractor: Maximum reviews per contractor
            
        Returns:
            List of contractors with reviews added
        """
        results = []
        
        for contractor in contractors:
            name = contractor.get("name", "")
            if not name:
                continue
            
            location = contractor.get("address", "") or contractor.get("city", "")
            zipcode = contractor.get("zipcode", "")
            
            try:
                review_data = self.search_reviews_by_name(
                    name, location, zipcode, limit_per_contractor
                )
                
                # Merge review data into contractor
                contractor_with_reviews = contractor.copy()
                contractor_with_reviews.update({
                    "rating": review_data.get("rating", contractor.get("rating", 0.0)),
                    "total_reviews": review_data.get("total_reviews", 0),
                    "reviews": review_data.get("reviews", []),
                    "reviews_found": review_data.get("found", False)
                })
                
                results.append(contractor_with_reviews)
            
            except Exception as e:
                logger.warning(f"Error searching reviews for {name}: {str(e)}")
                results.append(contractor)
        
        return results

