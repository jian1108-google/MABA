"""
Contractor Service
Provides real contractor data from database, files, and external APIs (Google Places)
"""

import os
import logging
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import httpx
from math import radians, sin, cos, sqrt, atan2

load_dotenv()

logger = logging.getLogger(__name__)


class ContractorService:
    """Service for retrieving real contractor data"""
    
    def __init__(self, database_service=None):
        """
        Initialize contractor service
        
        Args:
            database_service: Optional database service instance for querying stored contractors
        """
        self.database_service = database_service
        self.google_places_api_key = os.getenv("GOOGLE_PLACES_API_KEY")
        self.google_places_enabled = bool(self.google_places_api_key)
        
        # Initialize file-based search
        try:
            from services.contractor_file_search import ContractorFileSearch
            self.file_search = ContractorFileSearch()
            if self.file_search.contractors_dir.exists():
                logger.info(f"✅ Contractor file search enabled (dir: {self.file_search.contractors_dir})")
            else:
                logger.warning(f"⚠️ Contractor file search directory not found: {self.file_search.contractors_dir}")
                self.file_search = None
        except Exception as e:
            logger.warning(f"Contractor file search not available: {str(e)}", exc_info=True)
            self.file_search = None
        
        # Initialize review search
        try:
            from services.contractor_review_search import ContractorReviewSearch
            self.review_search = ContractorReviewSearch()
        except Exception as e:
            logger.warning(f"Review search not available: {str(e)}")
            self.review_search = None
        
        # Initialize phone search
        try:
            from services.contractor_phone_search import ContractorPhoneSearch
            self.phone_search = ContractorPhoneSearch()
        except Exception as e:
            logger.warning(f"Phone search not available: {str(e)}")
            self.phone_search = None
        
        # Initialize NJ License Service for license verification
        try:
            from services.nj_license_service import NJLicenseService
            self.nj_license_service = NJLicenseService()
        except Exception as e:
            logger.warning(f"NJ License Service not available: {str(e)}")
            self.nj_license_service = None
        
        if self.google_places_enabled:
            logger.info("✅ Google Places API enabled for contractor search")
        else:
            logger.info("⚠️ Google Places API key not found. Set GOOGLE_PLACES_API_KEY in .env to enable")
    
    def search_contractors(
        self, 
        state: str,
        contractor_type: str,
        location: str,
        radius: int,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search for contractors using multiple data sources
        
        Priority order:
        1. File-based search (contractor files) - PRIMARY SOURCE
        2. Database (if available)
        3. Google Places API (if enabled)
        
        Args:
            state: State name (e.g., "New Jersey")
            contractor_type: Type of contractor (e.g., "General Contractor")
            location: Location string (e.g., "Newark, NJ" or "Princeton, 08540")
            radius: Search radius in miles
            limit: Maximum number of results to return
            
        Returns:
            List of contractor dictionaries
        """
        results = []
        
        # 1. Try file-based search FIRST (PRIMARY SOURCE - your contractor files)
        if self.file_search:
            try:
                # Extract zipcode from location if possible
                zipcode = None
                if location:
                    import re
                    zip_match = re.search(r'\b\d{5}\b', location)
                    if zip_match:
                        zipcode = zip_match.group()
                
                # Map contractor_type to file search terms
                file_search_type = None
                if contractor_type:
                    type_lower = contractor_type.lower()
                    if 'plumb' in type_lower:
                        file_search_type = "Master Plumbers"
                    elif 'electric' in type_lower:
                        file_search_type = "Electrical Contractors"
                    elif 'hvac' in type_lower or 'heating' in type_lower or 'cooling' in type_lower:
                        file_search_type = "HVACR"
                    elif 'landscap' in type_lower:
                        file_search_type = "Landscape"
                    elif 'interior' in type_lower or 'design' in type_lower:
                        file_search_type = "Interior"
                    else:
                        file_search_type = contractor_type
                
                # Search files
                if zipcode:
                    file_results = self.file_search.search_by_zipcode(
                        zipcode, file_search_type, limit
                    )
                    logger.info(f"📁 Searched contractor files by zipcode {zipcode} and type {file_search_type}")
                elif file_search_type:
                    # Search all files for this type (no zipcode filter)
                    file_results = self.file_search.search_by_zipcode(
                        "", file_search_type, limit
                    )
                    logger.info(f"📁 Searched contractor files by type {file_search_type} (all locations)")
                else:
                    file_results = []
                
                if file_results:
                    logger.info(f"📁 Found {len(file_results)} contractors from YOUR FILES")
                    # Mark as from files
                    for result in file_results:
                        result["data_source"] = "contractor_files"
                    results.extend(file_results)
                    # If we have enough results from files, return early
                    if limit and len(results) >= limit:
                        return results[:limit]
            except Exception as e:
                logger.error(f"Error searching files: {str(e)}", exc_info=True)
        
        # 2. Try database (if we need more results)
        if (limit is None or len(results) < limit) and self.database_service:
            try:
                db_results = self._search_database(state, contractor_type, location, radius)
                if db_results:
                    logger.info(f"📊 Found {len(db_results)} contractors in database")
                    results.extend(db_results)
            except Exception as e:
                logger.error(f"Error searching database: {str(e)}")
        
        # 3. Try Google Places API if we need more results
        places_limit = limit if limit else 60
        if (limit is None or len(results) < limit) and self.google_places_enabled:
            try:
                remaining_limit = places_limit - len(results) if limit else places_limit
                places_results = self._search_google_places(
                    contractor_type, location, state, radius, remaining_limit
                )
                if places_results:
                    logger.info(f"🗺️ Found {len(places_results)} contractors from Google Places")
                    results.extend(places_results)
            except Exception as e:
                logger.error(f"Error searching Google Places: {str(e)}")
        
        # Enrich results with license information if available
        if self.nj_license_service:
            enriched_results = []
            for contractor in results:
                # Only enrich if we have a license number or can look it up
                if contractor.get("license_number") or contractor.get("name"):
                    try:
                        enriched = self.nj_license_service.enrich_contractor_with_license(contractor)
                        enriched_results.append(enriched)
                    except Exception as e:
                        logger.debug(f"Error enriching contractor {contractor.get('name')}: {str(e)}")
                        enriched_results.append(contractor)
                else:
                    enriched_results.append(contractor)
            results = enriched_results
        if (limit is None or len(results) < limit) and self.file_search:
            try:
                # Extract zipcode from location if possible
                zipcode = None
                if location:
                    # Try to extract zipcode (5 digits)
                    import re
                    zip_match = re.search(r'\b\d{5}\b', location)
                    if zip_match:
                        zipcode = zip_match.group()
                
                # Map contractor_type to file search terms
                # The files use profession_name like "Master Plumbers", "Electrical Contractors", etc.
                file_search_type = None
                if contractor_type:
                    type_lower = contractor_type.lower()
                    if 'plumb' in type_lower:
                        file_search_type = "Master Plumbers"
                    elif 'electric' in type_lower:
                        file_search_type = "Electrical Contractors"
                    elif 'hvac' in type_lower or 'heating' in type_lower or 'cooling' in type_lower:
                        file_search_type = "HVACR"
                    elif 'landscap' in type_lower:
                        file_search_type = "Landscape"
                    elif 'interior' in type_lower or 'design' in type_lower:
                        file_search_type = "Interior"
                    else:
                        file_search_type = contractor_type
                
                # Search files - prioritize zipcode if available, otherwise search by type
                file_results = []
                remaining_limit = limit - len(results) if limit else None
                
                if zipcode:
                    # Search by zipcode and type
                    file_results = self.file_search.search_by_zipcode(
                        zipcode, file_search_type, 
                        remaining_limit
                    )
                    logger.info(f"📁 Searched files by zipcode {zipcode} and type {file_search_type}")
                elif file_search_type:
                    # If no zipcode but we have a type, search all files for that type
                    # This will search through all files but filter by type
                    file_results = self.file_search.search_by_zipcode(
                        "", file_search_type, remaining_limit
                    )
                    logger.info(f"📁 Searched files by type {file_search_type} (no zipcode)")
                
                if file_results:
                    logger.info(f"📁 Found {len(file_results)} contractors from files")
                    # Mark these as from files
                    for result in file_results:
                        result["data_source"] = "contractor_files"
                    
                    # Enrich with phone numbers from Google Places if available
                    if self.phone_search:
                        try:
                            # Only enrich first 50 to avoid rate limits
                            file_results = self.phone_search.enrich_contractors_with_phones(
                                file_results, limit=50
                            )
                            logger.info("📞 Enriched contractors with phone numbers from Google Places")
                        except Exception as e:
                            logger.warning(f"Error enriching with phone numbers: {str(e)}")
                    
                    results.extend(file_results)
                else:
                    logger.debug("No contractors found in files")
            except Exception as e:
                logger.error(f"Error searching files: {str(e)}", exc_info=True)
        
        # Limit results if limit is specified
        if limit:
            return results[:limit]
        return results
    
    def search_contractors_from_files(
        self,
        name: Optional[str] = None,
        zipcode: Optional[str] = None,
        phone: Optional[str] = None,
        contractor_type: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search contractors from files in contractors directory
        
        Args:
            name: Contractor name (partial or exact)
            zipcode: Zip code
            phone: Phone number
            contractor_type: Type of contractor
            limit: Maximum results (default: 100 to prevent timeouts)
            
        Returns:
            List of contractors from files
        """
        if not self.file_search:
            logger.warning("File search not available")
            return []
        
        # Default limit to prevent timeouts on large files
        if limit is None:
            limit = 100
        
        results = []
        
        try:
            if name and zipcode:
                # Search by both name and zipcode
                results = self.file_search.search_by_name_and_zipcode(
                    name, zipcode, exact_match=False, limit=limit
                )
            elif name:
                # Search by name
                results = self.file_search.search_by_name(
                    name, exact_match=False, limit=limit
                )
            elif zipcode:
                # Search by zipcode
                results = self.file_search.search_by_zipcode(
                    zipcode, contractor_type, limit=limit
                )
            elif phone:
                # Search by phone
                results = self.file_search.search_by_phone(phone, limit=limit)
            else:
                logger.warning("No search criteria provided")
                return []
            
            logger.info(f"📁 Found {len(results)} contractors from files")
            return results
        
        except Exception as e:
            logger.error(f"Error searching files: {str(e)}", exc_info=True)
            return []
    
    def get_contractor_reviews(
        self,
        contractor_name: str,
        location: Optional[str] = None,
        zipcode: Optional[str] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """
        Get reviews for a contractor by name
        
        Args:
            contractor_name: Name of contractor
            location: Optional location
            zipcode: Optional zip code
            limit: Maximum reviews to return
            
        Returns:
            Dictionary with reviews and rating info
        """
        if not self.review_search:
            return {
                "contractor_name": contractor_name,
                "rating": 0.0,
                "total_reviews": 0,
                "reviews": [],
                "found": False
            }
        
        try:
            return self.review_search.search_reviews_by_name(
                contractor_name, location, zipcode, limit
            )
        except Exception as e:
            logger.error(f"Error getting reviews: {str(e)}")
            return {
                "contractor_name": contractor_name,
                "rating": 0.0,
                "total_reviews": 0,
                "reviews": [],
                "found": False
            }
    
    def enrich_contractors_with_reviews(
        self,
        contractors: List[Dict[str, Any]],
        limit_per_contractor: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Add reviews to a list of contractors
        
        Args:
            contractors: List of contractor dictionaries
            limit_per_contractor: Max reviews per contractor
            
        Returns:
            List of contractors with reviews added
        """
        if not self.review_search:
            return contractors
        
        try:
            return self.review_search.search_reviews_for_multiple_contractors(
                contractors, limit_per_contractor
            )
        except Exception as e:
            logger.error(f"Error enriching with reviews: {str(e)}")
            return contractors
    
    def get_contractor_phone(
        self,
        contractor_name: str,
        address: Optional[str] = None,
        city: Optional[str] = None,
        state: Optional[str] = None,
        zipcode: Optional[str] = None
    ) -> Optional[str]:
        """
        Get phone number for a contractor by name and address
        
        Args:
            contractor_name: Name of contractor
            address: Full address or street address
            city: City name
            state: State name
            zipcode: Zip code
            
        Returns:
            Phone number string or None if not found
        """
        if not self.phone_search:
            return None
        
        try:
            return self.phone_search.search_phone_by_name_and_address(
                contractor_name, address, city, state, zipcode
            )
        except Exception as e:
            logger.error(f"Error getting phone number: {str(e)}")
            return None
    
    def enrich_contractors_with_phones(
        self,
        contractors: List[Dict[str, Any]],
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Add phone numbers to a list of contractors
        
        Args:
            contractors: List of contractor dictionaries
            limit: Maximum number to enrich (None = all)
            
        Returns:
            List of contractors with phone numbers added
        """
        if not self.phone_search:
            return contractors
        
        try:
            return self.phone_search.enrich_contractors_with_phones(contractors, limit)
        except Exception as e:
            logger.error(f"Error enriching with phone numbers: {str(e)}")
            return contractors
    
    def _search_database(
        self,
        state: str,
        contractor_type: str,
        location: str,
        radius: int
    ) -> List[Dict[str, Any]]:
        """Search contractors in database"""
        if not self.database_service:
            return []
        
        try:
            # Get all contractors from database
            all_contractors = self.database_service.get_contractors()
            
            # Filter by specialty/type
            filtered = []
            for contractor in all_contractors:
                # Match contractor type
                if contractor_type.lower() in contractor.get("specialty", "").lower():
                    # Basic location matching (could be enhanced with geocoding)
                    if state.lower() in contractor.get("address", "").lower():
                        filtered.append(self._format_contractor_from_db(contractor))
            
            return filtered
        except Exception as e:
            logger.error(f"Database search error: {str(e)}")
            return []
    
    def _format_contractor_from_db(self, contractor: Dict[str, Any]) -> Dict[str, Any]:
        """Format contractor from database to standard format - preserves all real data"""
        # Preserve all real data from database - don't overwrite with defaults
        return {
            "contractor_id": contractor.get("contractor_id", ""),
            "name": contractor.get("name", "Unknown"),
            "license_number": contractor.get("license_number", ""),  # Real from database
            "license_type": contractor.get("specialty", ""),
            "license_status": "Active",  # Assume active if in database
            "address": contractor.get("address", ""),  # Real from database
            "phone": contractor.get("phone", ""),  # Real from database
            "email": contractor.get("email", ""),  # Real from database
            "years_experience": contractor.get("years_experience", 0),  # Real from database
            "rating": contractor.get("rating", 0.0),  # Real from database
            "total_reviews": 0,  # Not stored in current model - could add later
            "insurance_status": contractor.get("insurance_status", "Unknown"),  # Real from database
            "bonded": contractor.get("bonded", False),  # Real from database
            "specialties": [contractor.get("specialty", "")],
            "certifications": [],
            "distance_miles": 0,  # Would need geocoding to calculate
            "data_source": "database"
        }
    
    def _search_google_places(
        self,
        contractor_type: str,
        location: str,
        state: str,
        radius: int,
        limit: int
    ) -> List[Dict[str, Any]]:
        """Search contractors using Google Places API"""
        if not self.google_places_enabled:
            return []
        
        try:
            # Geocode location to get coordinates
            location_coords = self._geocode_location(f"{location}, {state}")
            if not location_coords:
                logger.warning(f"Could not geocode location: {location}, {state}")
                return []
            
            lat, lng = location_coords
            
            # Convert radius from miles to meters
            radius_meters = radius * 1609.34
            
            # Build search query
            query = f"{contractor_type} {location} {state}"
            
            # Search using Places API Text Search
            url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
            params = {
                "query": query,
                "key": self.google_places_api_key,
                "type": "establishment"
            }
            
            with httpx.Client() as client:
                response = client.get(url, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") != "OK":
                logger.warning(f"Google Places API error: {data.get('status')}")
                return []
            
            # Process results (Google Places returns up to 20 per page)
            contractors = []
            results = data.get("results", [])
            
            # Google Places Text Search returns up to 20 results per query
            # If limit is None, use all available results (up to 20)
            # If limit is specified, use that (but max 20 per API call)
            max_results = min(limit if limit else 20, 20)
            
            # Get detailed information for each place using Place Details API
            for place in results[:max_results]:
                place_id = place.get("place_id")
                if place_id:
                    # Fetch detailed information including phone, website, etc.
                    detailed_place = self._get_place_details(place_id)
                    if detailed_place:
                        # Merge detailed info with basic info (detailed takes precedence)
                        place.update(detailed_place)
                
                contractor = self._format_place_to_contractor(place, contractor_type, lat, lng)
                if contractor:
                    contractors.append(contractor)
            
            # Note: To get more than 20 results, you'd need to implement pagination
            # using next_page_token from the API response
            # This would require additional API calls with a delay
            
            return contractors
            
        except Exception as e:
            logger.error(f"Google Places API error: {str(e)}")
            return []
    
    def _geocode_location(self, location: str) -> Optional[tuple]:
        """Geocode a location string to coordinates"""
        if not self.google_places_api_key:
            return None
        
        try:
            url = "https://maps.googleapis.com/maps/api/geocode/json"
            params = {
                "address": location,
                "key": self.google_places_api_key
            }
            
            with httpx.Client() as client:
                response = client.get(url, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "OK" and data.get("results"):
                location_data = data["results"][0]["geometry"]["location"]
                return (location_data["lat"], location_data["lng"])
            
            return None
        except Exception as e:
            logger.error(f"Geocoding error: {str(e)}")
            return None
    
    def _get_place_details(self, place_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a place using Place Details API"""
        if not self.google_places_api_key:
            return None
        
        try:
            url = "https://maps.googleapis.com/maps/api/place/details/json"
            params = {
                "place_id": place_id,
                "key": self.google_places_api_key,
                "fields": "formatted_phone_number,international_phone_number,website,opening_hours,reviews,rating,user_ratings_total,formatted_address"
            }
            
            with httpx.Client() as client:
                response = client.get(url, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "OK" and data.get("result"):
                return data.get("result", {})
            
            return None
        except Exception as e:
            logger.debug(f"Error fetching place details for {place_id}: {str(e)}")
            return None
    
    def _format_place_to_contractor(
        self,
        place: Dict[str, Any],
        contractor_type: str,
        search_lat: float,
        search_lng: float
    ) -> Optional[Dict[str, Any]]:
        """Format Google Places result to contractor format"""
        try:
            # Calculate distance
            place_location = place.get("geometry", {}).get("location", {})
            place_lat = place_location.get("lat", 0)
            place_lng = place_location.get("lng", 0)
            distance = self._calculate_distance(search_lat, search_lng, place_lat, place_lng)
            
            # Extract rating and reviews (use detailed data if available)
            rating = place.get("rating", 0.0)
            user_ratings_total = place.get("user_ratings_total", 0)
            
            # Extract address
            address = place.get("formatted_address", "")
            
            # Extract phone (from Place Details API)
            phone = place.get("formatted_phone_number", "") or place.get("international_phone_number", "")
            
            # Extract website
            website = place.get("website", "")
            
            # Try to extract email from website (some businesses have contact pages)
            email = ""
            # Note: Google Places API doesn't provide email directly
            # You could scrape from website, but that's beyond scope here
            
            return {
                "contractor_id": f"places_{place.get('place_id', '')}",
                "name": place.get("name", "Unknown"),
                "license_number": "",  # Not available from Places API - would need state database
                "license_type": contractor_type,
                "license_status": "Unknown",  # Would need state database to verify
                "address": address,
                "phone": phone,
                "email": email,  # Not available from Places API
                "years_experience": 0,  # Not available from Places API
                "rating": rating,
                "total_reviews": user_ratings_total,
                "insurance_status": "Unknown",  # Would need state database
                "bonded": False,  # Would need state database
                "specialties": [contractor_type],
                "certifications": [],
                "distance_miles": round(distance, 1),
                "website": website,
                "data_source": "google_places"
            }
        except Exception as e:
            logger.error(f"Error formatting place: {str(e)}")
            return None
    
    def _calculate_distance(self, lat1: float, lng1: float, lat2: float, lng2: float) -> float:
        """Calculate distance between two coordinates in miles using Haversine formula"""
        R = 3959  # Earth radius in miles
        
        lat1_rad = radians(lat1)
        lat2_rad = radians(lat2)
        delta_lat = radians(lat2 - lat1)
        delta_lng = radians(lng2 - lng1)
        
        a = sin(delta_lat / 2) ** 2 + cos(lat1_rad) * cos(lat2_rad) * sin(delta_lng / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        
        return R * c
    
    def import_contractor(self, contractor_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Import a contractor into the database
        
        Args:
            contractor_data: Contractor data dictionary
            
        Returns:
            Created contractor dictionary
        """
        if not self.database_service:
            raise ValueError("Database service not available")
        
        return self.database_service.create_contractor(contractor_data)

