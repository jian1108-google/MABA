"""
Contractor Phone Number Search Service
Searches for phone numbers for contractors using Google Places API
"""

import os
import logging
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import httpx

load_dotenv()

logger = logging.getLogger(__name__)


class ContractorPhoneSearch:
    """Search for contractor phone numbers using Google Places API"""
    
    def __init__(self):
        """Initialize phone search service"""
        self.google_places_api_key = os.getenv("GOOGLE_PLACES_API_KEY")
        self.google_places_enabled = bool(self.google_places_api_key)
        
        if self.google_places_enabled:
            logger.info("✅ Google Places API enabled for phone number search")
        else:
            logger.info("⚠️ Google Places API key not found. Phone search will be limited")
    
    def search_phone_by_name_and_address(
        self,
        contractor_name: str,
        address: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zipcode: Optional[str] = None
    ) -> Optional[str]:
        """
        Search for phone number for a contractor by name and address
        
        Args:
            contractor_name: Name of the contractor/business
            address: Full address or street address
            city: City name
            state: State name
            zipcode: Zip code
            
        Returns:
            Phone number string or None if not found
        """
        if not self.google_places_enabled:
            return None
        
        try:
            # Build search query
            query = contractor_name
            if address:
                query += f" {address}"
            elif city:
                query += f" {city}"
            if state:
                query += f" {state}"
            if zipcode:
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
                logger.debug(f"No Google Places results for: {contractor_name}")
                return None
            
            # Get the first result (most relevant)
            place = data["results"][0]
            place_id = place.get("place_id")
            
            if not place_id:
                return None
            
            # Get place details including phone number
            phone = self._get_phone_from_place_id(place_id)
            return phone
        
        except Exception as e:
            logger.warning(f"Error searching for phone number: {str(e)}")
            return None
    
    def _get_phone_from_place_id(self, place_id: str) -> Optional[str]:
        """Get phone number from place ID using Place Details API"""
        if not self.google_places_api_key:
            return None
        
        try:
            url = "https://maps.googleapis.com/maps/api/place/details/json"
            params = {
                "place_id": place_id,
                "key": self.google_places_api_key,
                "fields": "formatted_phone_number,international_phone_number"
            }
            
            with httpx.Client(timeout=10.0) as client:
                response = client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "OK":
                result = data.get("result", {})
                # Prefer formatted_phone_number, fallback to international_phone_number
                phone = result.get("formatted_phone_number") or result.get("international_phone_number")
                if phone:
                    logger.debug(f"Found phone number: {phone}")
                    return phone
            
            return None
        
        except Exception as e:
            logger.error(f"Error getting phone from place ID: {str(e)}")
            return None
    
    def enrich_contractors_with_phones(
        self,
        contractors: List[Dict[str, Any]],
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Add phone numbers to a list of contractors
        
        Args:
            contractors: List of contractor dictionaries (must have 'name' and 'address' fields)
            limit: Maximum number of contractors to enrich (None = all)
            
        Returns:
            List of contractors with phone numbers added
        """
        if not self.google_places_enabled:
            logger.warning("Google Places API not enabled, skipping phone enrichment")
            return contractors
        
        enriched = []
        count = 0
        
        for contractor in contractors:
            # Skip if already has phone number
            if contractor.get("phone") and contractor.get("phone").strip():
                enriched.append(contractor)
                continue
            
            # Check limit
            if limit and count >= limit:
                enriched.append(contractor)
                continue
            
            name = contractor.get("name", "")
            if not name:
                enriched.append(contractor)
                continue
            
            # Get address components
            address = contractor.get("address", "")
            city = contractor.get("city", "")
            state = contractor.get("state", "")
            zipcode = contractor.get("zipcode", "")
            
            try:
                phone = self.search_phone_by_name_and_address(
                    contractor_name=name,
                    address=address,
                    city=city,
                    state=state,
                    zipcode=zipcode
                )
                
                if phone:
                    contractor["phone"] = phone
                    contractor["phone_source"] = "google_places"
                    count += 1
                    logger.debug(f"Found phone for {name}: {phone}")
                else:
                    logger.debug(f"No phone found for {name}")
            
            except Exception as e:
                logger.warning(f"Error searching phone for {name}: {str(e)}")
            
            enriched.append(contractor)
        
        if count > 0:
            logger.info(f"📞 Enriched {count} contractors with phone numbers")
        
        return enriched

