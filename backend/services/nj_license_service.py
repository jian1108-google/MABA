"""
New Jersey Contractor License Service
Provides integration with NJ Division of Consumer Affairs contractor license database

Note: NJ doesn't provide a public API, so this service uses:
1. Database (official NJDCA Standard Licensee Lists - recommended)
2. Third-party APIs (Cobalt Intelligence, etc.)
3. Web scraping (if website structure allows)
4. Manual verification endpoints
"""

import os
import logging
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import httpx
import re
from urllib.parse import quote

load_dotenv()

logger = logging.getLogger(__name__)


class NJLicenseService:
    """Service for accessing NJ contractor license information"""
    
    def __init__(self, database_service=None):
        """
        Initialize NJ License Service
        
        Options:
        - Database: Official NJDCA Standard Licensee Lists (recommended, free)
        - COBALT_API_KEY: For Cobalt Intelligence API (paid service)
        - Use web scraping as fallback
        """
        self.cobalt_api_key = os.getenv("COBALT_API_KEY")
        self.cobalt_enabled = bool(self.cobalt_api_key)
        
        # Database service for official NJDCA data
        self.database_service = database_service
        if self.database_service is None:
            try:
                from services.database_service import DatabaseService
                self.database_service = DatabaseService()
                logger.info("✅ Database service initialized for NJDCA official data")
            except Exception as e:
                logger.warning(f"Could not initialize database service: {str(e)}")
                self.database_service = None
        
        # NJ License Verification URLs
        self.nj_license_search_url = "https://www.njconsumeraffairs.gov/contractors"
        self.nj_license_verify_url = "https://www.njconsumeraffairs.gov/verifylicense"
        
        if self.cobalt_enabled:
            logger.info("✅ Cobalt Intelligence API enabled for NJ license data")
        elif self.database_service:
            logger.info("✅ Using database (NJDCA official data) for NJ license data")
        else:
            logger.info("⚠️ No data source configured. Using web scraping fallback")
    
    def verify_license(self, license_number: str, contractor_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Verify a contractor license number
        
        Priority order:
        1. Database (official NJDCA Standard Licensee Lists)
        2. Cobalt API (if enabled)
        3. Web scraping (fallback)
        
        Args:
            license_number: NJ contractor license number
            contractor_name: Optional contractor name for verification
            
        Returns:
            License information dictionary or None if not found
        """
        # Try database first (official NJDCA data)
        if self.database_service:
            try:
                result = self._verify_with_database(license_number, contractor_name)
                if result:
                    return result
            except Exception as e:
                logger.debug(f"Database verification failed: {str(e)}")
        
        # Try Cobalt API if available
        if self.cobalt_enabled:
            try:
                result = self._verify_with_cobalt(license_number, contractor_name)
                if result:
                    return result
            except Exception as e:
                logger.warning(f"Cobalt API verification failed: {str(e)}")
        
        # Fallback to web scraping
        try:
            return self._verify_with_scraping(license_number, contractor_name)
        except Exception as e:
            logger.error(f"License verification failed: {str(e)}")
            return None
    
    def search_by_name(self, name: str, license_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for contractors by name
        
        Priority order:
        1. Database (official NJDCA Standard Licensee Lists)
        2. Cobalt API (if enabled)
        3. Web scraping (fallback)
        
        Args:
            name: Contractor name to search
            license_type: Optional license type filter
            
        Returns:
            List of matching contractors with license info
        """
        # Try database first (official NJDCA data)
        if self.database_service:
            try:
                results = self._search_with_database(name, license_type)
                if results:
                    return results
            except Exception as e:
                logger.debug(f"Database search failed: {str(e)}")
        
        # Try Cobalt API if available
        if self.cobalt_enabled:
            try:
                results = self._search_with_cobalt(name, license_type)
                if results:
                    return results
            except Exception as e:
                logger.warning(f"Cobalt API search failed: {str(e)}")
        
        # Fallback to web scraping
        try:
            return self._search_with_scraping(name, license_type)
        except Exception as e:
            logger.error(f"License search failed: {str(e)}")
            return []
    
    def get_license_details(self, license_number: str) -> Optional[Dict[str, Any]]:
        """
        Get full license details including violations, complaints, etc.
        
        Args:
            license_number: NJ contractor license number
            
        Returns:
            Detailed license information
        """
        # Try Cobalt API first
        if self.cobalt_enabled:
            try:
                return self._get_details_with_cobalt(license_number)
            except Exception as e:
                logger.warning(f"Cobalt API details failed: {str(e)}")
        
        # Fallback to web scraping
        try:
            return self._get_details_with_scraping(license_number)
        except Exception as e:
            logger.error(f"Getting license details failed: {str(e)}")
            return None
    
    def _verify_with_database(self, license_number: str, contractor_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Verify license using database (official NJDCA Standard Licensee Lists)"""
        if not self.database_service:
            return None
        
        try:
            # Search contractors by license number
            contractors = self.database_service.get_contractors()
            
            # Normalize license number for comparison
            license_normalized = license_number.strip().upper().replace('-', '').replace(' ', '')
            
            for contractor in contractors:
                contractor_license = contractor.get("license_number", "").strip().upper().replace('-', '').replace(' ', '')
                
                if contractor_license == license_normalized:
                    # Optional: verify name matches if provided
                    if contractor_name:
                        contractor_name_normalized = contractor_name.strip().upper()
                        contractor_db_name = contractor.get("name", "").strip().upper()
                        if contractor_name_normalized not in contractor_db_name and contractor_db_name not in contractor_name_normalized:
                            logger.debug(f"License number matches but name doesn't: {contractor_name} vs {contractor.get('name')}")
                            continue
                    
                    # Convert database contractor to license info format
                    return {
                        "license_number": contractor.get("license_number", license_number),
                        "license_status": contractor.get("license_status", "Unknown"),
                        "license_type": contractor.get("specialty", ""),
                        "contractor_name": contractor.get("name", contractor_name or ""),
                        "expiration_date": contractor.get("expiration_date", ""),
                        "address": contractor.get("address", ""),
                        "insurance_status": contractor.get("insurance_status", "Unknown"),
                        "bond_status": contractor.get("bonded", False) and "Active" or "Unknown",
                        "violations": 0,  # Not in standard lists
                        "complaints": 0,  # Not in standard lists
                        "verified": True,
                        "data_source": "njdca_official"
                    }
            
            return None
        except Exception as e:
            logger.error(f"Database verification error: {str(e)}")
            return None
    
    def _search_with_database(self, name: str, license_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search contractors using database (official NJDCA Standard Licensee Lists)"""
        if not self.database_service:
            return []
        
        try:
            contractors = self.database_service.get_contractors()
            results = []
            
            # Normalize search name
            name_normalized = name.strip().upper()
            
            for contractor in contractors:
                contractor_name = contractor.get("name", "").strip().upper()
                
                # Check if name matches (partial match)
                if name_normalized in contractor_name or contractor_name in name_normalized:
                    # Optional: filter by license type
                    if license_type:
                        contractor_specialty = contractor.get("specialty", "").strip().upper()
                        license_type_normalized = license_type.strip().upper()
                        if license_type_normalized not in contractor_specialty:
                            continue
                    
                    # Convert to search result format
                    results.append({
                        "contractor_id": contractor.get("contractor_id", ""),
                        "name": contractor.get("name", ""),
                        "license_number": contractor.get("license_number", ""),
                        "license_type": contractor.get("specialty", ""),
                        "license_status": contractor.get("license_status", "Unknown"),
                        "address": contractor.get("address", ""),
                        "expiration_date": contractor.get("expiration_date", ""),
                        "insurance_status": contractor.get("insurance_status", "Unknown"),
                        "bond_status": contractor.get("bonded", False) and "Active" or "Unknown",
                        "violations": 0,
                        "complaints": 0,
                        "data_source": "njdca_official"
                    })
            
            return results
        except Exception as e:
            logger.error(f"Database search error: {str(e)}")
            return []
    
    def _verify_with_cobalt(self, license_number: str, contractor_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Verify license using Cobalt Intelligence API"""
        if not self.cobalt_enabled:
            return None
        
        try:
            url = "https://api.cobaltintelligence.com/v1/contractor/verify"
            headers = {
                "Authorization": f"Bearer {self.cobalt_api_key}",
                "Content-Type": "application/json"
            }
            params = {
                "license_number": license_number,
                "state": "NJ"
            }
            if contractor_name:
                params["name"] = contractor_name
            
            with httpx.Client() as client:
                response = client.get(url, headers=headers, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "success":
                return {
                    "license_number": license_number,
                    "license_status": data.get("status", "Unknown"),
                    "license_type": data.get("license_type", ""),
                    "contractor_name": data.get("name", contractor_name or ""),
                    "expiration_date": data.get("expiration_date", ""),
                    "insurance_status": data.get("insurance_status", "Unknown"),
                    "bond_status": data.get("bond_status", "Unknown"),
                    "violations": data.get("violations", 0),
                    "complaints": data.get("complaints", 0),
                    "verified": True,
                    "data_source": "cobalt_api"
                }
            
            return None
        except Exception as e:
            logger.error(f"Cobalt API error: {str(e)}")
            return None
    
    def _verify_with_scraping(self, license_number: str, contractor_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Verify license by scraping NJ state website
        
        Note: This is a basic implementation. The actual website structure may vary.
        You may need to use Selenium for dynamic content.
        
        See scripts/nj_license_scraper_example.py for implementation template.
        """
        try:
            # Check if BeautifulSoup is available
            try:
                from bs4 import BeautifulSoup
            except ImportError:
                logger.warning("BeautifulSoup4 not installed. Install with: pip install beautifulsoup4")
                return None
            
            # Build verification URL (adapt to actual NJ website structure)
            # This is a placeholder - you need to inspect the actual website
            url = f"{self.nj_license_verify_url}?license={quote(license_number)}"
            
            logger.info(f"Attempting to scrape license verification from: {url}")
            
            with httpx.Client() as client:
                response = client.get(url, timeout=15.0, follow_redirects=True)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # TODO: Adapt these selectors to match the actual NJ website structure
                # You need to inspect the page HTML to find the correct selectors
                
                license_info = {
                    "license_number": license_number,
                    "license_status": "Unknown",
                    "license_type": "",
                    "contractor_name": contractor_name or "",
                    "expiration_date": "",
                    "insurance_status": "Unknown",
                    "bond_status": "Unknown",
                    "violations": 0,
                    "complaints": 0,
                    "data_source": "web_scraping"
                }
                
                # Example selectors (you must adapt these):
                # status_elem = soup.find('div', {'class': 'license-status'})
                # if status_elem:
                #     license_info["license_status"] = status_elem.get_text(strip=True)
                
                # name_elem = soup.find('span', {'id': 'contractor-name'})
                # if name_elem:
                #     license_info["contractor_name"] = name_elem.get_text(strip=True)
                
                logger.warning("Web scraping selectors need to be adapted to actual NJ website structure")
                logger.info("See scripts/nj_license_scraper_example.py for implementation template")
                
                # For now, return None to indicate scraping needs implementation
                return None
                
        except Exception as e:
            logger.error(f"Scraping error: {str(e)}")
            return None
    
    def _search_with_cobalt(self, name: str, license_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search contractors using Cobalt Intelligence API"""
        if not self.cobalt_enabled:
            return []
        
        try:
            url = "https://api.cobaltintelligence.com/v1/contractor/search"
            headers = {
                "Authorization": f"Bearer {self.cobalt_api_key}",
                "Content-Type": "application/json"
            }
            params = {
                "name": name,
                "state": "NJ"
            }
            if license_type:
                params["license_type"] = license_type
            
            with httpx.Client() as client:
                response = client.get(url, headers=headers, params=params, timeout=10.0)
                response.raise_for_status()
                data = response.json()
            
            if data.get("status") == "success":
                contractors = []
                for item in data.get("results", []):
                    contractors.append({
                        "contractor_id": f"nj_{item.get('license_number', '')}",
                        "name": item.get("name", ""),
                        "license_number": item.get("license_number", ""),
                        "license_type": item.get("license_type", ""),
                        "license_status": item.get("status", "Unknown"),
                        "address": item.get("address", ""),
                        "phone": item.get("phone", ""),
                        "expiration_date": item.get("expiration_date", ""),
                        "insurance_status": item.get("insurance_status", "Unknown"),
                        "bond_status": item.get("bond_status", "Unknown"),
                        "violations": item.get("violations", 0),
                        "complaints": item.get("complaints", 0),
                        "data_source": "cobalt_api"
                    })
                return contractors
            
            return []
        except Exception as e:
            logger.error(f"Cobalt API search error: {str(e)}")
            return []
    
    def _search_with_scraping(self, name: str, license_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search contractors by scraping NJ website"""
        # Placeholder - would need actual scraping implementation
        logger.info(f"Web scraping search not fully implemented. Would search for: {name}")
        return []
    
    def _get_details_with_cobalt(self, license_number: str) -> Optional[Dict[str, Any]]:
        """Get detailed license information from Cobalt API"""
        return self._verify_with_cobalt(license_number)
    
    def _get_details_with_scraping(self, license_number: str) -> Optional[Dict[str, Any]]:
        """Get detailed license information by scraping"""
        return self._verify_with_scraping(license_number)
    
    def enrich_contractor_with_license(self, contractor: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enrich a contractor dictionary with license information
        
        Args:
            contractor: Contractor dictionary (may have license_number)
            
        Returns:
            Contractor dictionary with license information added
        """
        license_number = contractor.get("license_number", "")
        if not license_number:
            return contractor
        
        license_info = self.verify_license(license_number, contractor.get("name"))
        if license_info:
            # Merge license info into contractor
            contractor.update({
                "license_status": license_info.get("license_status", contractor.get("license_status", "Unknown")),
                "license_type": license_info.get("license_type", contractor.get("license_type", "")),
                "expiration_date": license_info.get("expiration_date", ""),
                "insurance_status": license_info.get("insurance_status", contractor.get("insurance_status", "Unknown")),
                "bond_status": license_info.get("bond_status", "Unknown"),
                "violations": license_info.get("violations", 0),
                "complaints": license_info.get("complaints", 0),
                "license_verified": True
            })
        
        return contractor

