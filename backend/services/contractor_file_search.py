"""
Contractor File Search Service
Searches contractors from files in the contractors directory
"""

import os
import csv
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
import re

logger = logging.getLogger(__name__)


class ContractorFileSearch:
    """Search contractors from files in the contractors directory"""
    
    def __init__(self, contractors_dir: Optional[str] = None):
        """
        Initialize file-based contractor search
        
        Args:
            contractors_dir: Path to directory containing contractor files (default: auto-detect)
        """
        if contractors_dir is None:
            # Auto-detect contractors directory
            # Try relative to current file, then relative to project root
            current_file = Path(__file__)
            # Try ../contractors (from backend/services/)
            candidates = [
                current_file.parent.parent.parent / "contractors",  # From backend/services/ to project root
                current_file.parent.parent / "contractors",  # From backend/ to project root
                Path("../contractors"),  # Relative to current working directory
                Path("contractors"),  # In current directory
            ]
            
            for candidate in candidates:
                if candidate.exists() and candidate.is_dir():
                    self.contractors_dir = candidate
                    logger.info(f"✅ Found contractors directory: {self.contractors_dir}")
                    break
            else:
                # Default fallback
                self.contractors_dir = Path("../contractors")
                logger.warning(f"⚠️ Contractors directory not found, using default: {self.contractors_dir}")
        else:
            self.contractors_dir = Path(contractors_dir)
        
        self._file_cache = {}  # Cache loaded files to avoid reloading
        self._index_cache = {}  # Cache search indexes
    
    def search_by_name(
        self, 
        name: str, 
        exact_match: bool = False,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search contractors by name
        
        Args:
            name: Contractor name to search for
            exact_match: If True, require exact match; if False, partial match
            limit: Maximum number of results (default: 100 to prevent timeouts)
            
        Returns:
            List of matching contractors
        """
        if not name or not name.strip():
            return []
        
        # Default limit to prevent timeouts on large files
        if limit is None:
            limit = 100
        
        results = []
        name_lower = name.lower().strip()
        
        # Get all contractor files
        contractor_files = self._get_contractor_files()
        
        if not contractor_files:
            logger.debug("No contractor files found to search")
            return []
        
        for file_path in contractor_files:
            try:
                # Calculate remaining limit for this file
                remaining_limit = None
                if limit:
                    remaining_limit = limit - len(results)
                    if remaining_limit <= 0:
                        break
                
                file_results = self._search_file_by_name(
                    file_path, name_lower, exact_match, remaining_limit
                )
                results.extend(file_results)
                
                if limit and len(results) >= limit:
                    break
            except Exception as e:
                logger.warning(f"Error searching {file_path.name}: {str(e)}")
                continue
        
        # Remove duplicates based on license number
        seen_licenses = set()
        unique_results = []
        for contractor in results:
            license_no = contractor.get("license_number", "")
            if license_no and license_no not in seen_licenses:
                seen_licenses.add(license_no)
                unique_results.append(contractor)
                if limit and len(unique_results) >= limit:
                    break
        
        return unique_results[:limit] if limit else unique_results
    
    def search_by_zipcode(
        self,
        zipcode: str,
        contractor_type: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search contractors by zip code
        
        Args:
            zipcode: Zip code to search for
            contractor_type: Optional filter by contractor type/specialty
            limit: Maximum number of results (default: 100 to prevent timeouts)
            
        Returns:
            List of matching contractors
        """
        if not zipcode or not zipcode.strip():
            return []
        
        # Default limit to prevent timeouts on large files
        if limit is None:
            limit = 100
        
        results = []
        zipcode_clean = zipcode.strip()
        
        contractor_files = self._get_contractor_files()
        
        if not contractor_files:
            logger.debug("No contractor files found to search")
            return []
        
        for file_path in contractor_files:
            try:
                # Calculate remaining limit for this file
                remaining_limit = None
                if limit:
                    remaining_limit = limit - len(results)
                    if remaining_limit <= 0:
                        break
                
                file_results = self._search_file_by_zipcode(
                    file_path, zipcode_clean, contractor_type, remaining_limit
                )
                results.extend(file_results)
                
                if limit and len(results) >= limit:
                    break
            except Exception as e:
                logger.warning(f"Error searching {file_path.name}: {str(e)}")
                continue
        
        # Remove duplicates
        seen_licenses = set()
        unique_results = []
        for contractor in results:
            license_no = contractor.get("license_number", "")
            if license_no and license_no not in seen_licenses:
                seen_licenses.add(license_no)
                unique_results.append(contractor)
                if limit and len(unique_results) >= limit:
                    break
        
        return unique_results[:limit] if limit else unique_results
    
    def search_by_name_and_zipcode(
        self,
        name: str,
        zipcode: str,
        exact_match: bool = False,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search contractors by both name and zip code
        
        Args:
            name: Contractor name
            zipcode: Zip code
            exact_match: If True, require exact name match
            limit: Maximum number of results
            
        Returns:
            List of matching contractors
        """
        # First search by name
        name_results = self.search_by_name(name, exact_match, limit=None)
        
        # Then filter by zipcode
        zipcode_clean = zipcode.strip()
        filtered_results = []
        
        for contractor in name_results:
            address = contractor.get("address", "")
            zipcode_in_address = zipcode_clean in address or address.endswith(zipcode_clean)
            
            # Also check zipcode field if available
            contractor_zip = contractor.get("zipcode", "")
            if zipcode_in_address or contractor_zip == zipcode_clean:
                filtered_results.append(contractor)
                if limit and len(filtered_results) >= limit:
                    break
        
        return filtered_results[:limit] if limit else filtered_results
    
    def search_by_phone(
        self,
        phone: str,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Search contractors by phone number
        
        Args:
            phone: Phone number to search for (can be partial)
            limit: Maximum number of results
            
        Returns:
            List of matching contractors
        """
        results = []
        # Normalize phone number (remove spaces, dashes, parentheses)
        phone_clean = re.sub(r'[\s\-\(\)]', '', phone.strip())
        
        contractor_files = self._get_contractor_files()
        
        for file_path in contractor_files:
            try:
                file_results = self._search_file_by_phone(file_path, phone_clean)
                results.extend(file_results)
                
                if limit and len(results) >= limit:
                    break
            except Exception as e:
                logger.warning(f"Error searching {file_path.name}: {str(e)}")
                continue
        
        # Remove duplicates
        seen_licenses = set()
        unique_results = []
        for contractor in results:
            license_no = contractor.get("license_number", "")
            if license_no and license_no not in seen_licenses:
                seen_licenses.add(license_no)
                unique_results.append(contractor)
                if limit and len(unique_results) >= limit:
                    break
        
        return unique_results[:limit] if limit else unique_results
    
    def _get_contractor_files(self) -> List[Path]:
        """Get all contractor files from the directory"""
        if not self.contractors_dir or not self.contractors_dir.exists():
            logger.warning(f"Contractors directory not found: {self.contractors_dir}")
            return []
        
        files = []
        try:
            for txt_file in self.contractors_dir.glob("*.txt"):
                # Check if it's a contractor file by reading first line
                try:
                    with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
                        first_line = f.readline()
                        if 'license_no' in first_line and 'full_name' in first_line:
                            files.append(txt_file)
                except Exception as e:
                    logger.debug(f"Error checking file {txt_file.name}: {str(e)}")
                    continue
        except Exception as e:
            logger.error(f"Error reading contractors directory: {str(e)}")
            return []
        
        logger.debug(f"Found {len(files)} contractor files in {self.contractors_dir}")
        return sorted(files)
    
    def _search_file_by_name(
        self,
        file_path: Path,
        name_lower: str,
        exact_match: bool,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Search a single file by name"""
        results = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.DictReader(f, delimiter='|')
                
                for row in reader:
                    # Early exit if we have enough results
                    if limit and len(results) >= limit:
                        break
                    
                    # Get name from row
                    full_name = row.get('full_name', '').strip()
                    if not full_name:
                        # Construct from parts
                        first = row.get('first_name', '').strip()
                        middle = row.get('middle_name', '').strip()
                        last = row.get('last_name', '').strip()
                        suffix = row.get('name_suffix', '').strip()
                        name_parts = [first, middle, last, suffix]
                        full_name = ' '.join([p for p in name_parts if p])
                    
                    if not full_name:
                        continue
                    
                    # Check match
                    full_name_lower = full_name.lower()
                    if exact_match:
                        if full_name_lower == name_lower:
                            contractor = self._parse_row(row, file_path.name)
                            if contractor:
                                results.append(contractor)
                    else:
                        if name_lower in full_name_lower or full_name_lower in name_lower:
                            contractor = self._parse_row(row, file_path.name)
                            if contractor:
                                results.append(contractor)
        
        except Exception as e:
            logger.error(f"Error reading {file_path}: {str(e)}")
        
        return results
    
    def _search_file_by_zipcode(
        self,
        file_path: Path,
        zipcode: str,
        contractor_type: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """Search a single file by zipcode (zipcode can be empty to search all)"""
        results = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.DictReader(f, delimiter='|')
                
                for row in reader:
                    # Early exit if we have enough results
                    if limit and len(results) >= limit:
                        break
                    
                    # Check zipcode (if provided)
                    if zipcode:
                        row_zipcode = row.get('addr_zipcode', '').strip()
                        if not (zipcode in row_zipcode or row_zipcode == zipcode):
                            continue
                    
                    # Check contractor type if specified
                    if contractor_type:
                        profession = row.get('profession_name', '').strip()
                        license_type = row.get('license_type_name', '').strip()
                        # More flexible matching
                        profession_lower = profession.lower()
                        license_type_lower = license_type.lower()
                        type_lower = contractor_type.lower()
                        
                        type_match = (
                            type_lower in profession_lower or
                            type_lower in license_type_lower or
                            profession_lower in type_lower or
                            license_type_lower in type_lower
                        )
                        if not type_match:
                            continue
                    
                    contractor = self._parse_row(row, file_path.name)
                    if contractor:
                        results.append(contractor)
        
        except Exception as e:
            logger.error(f"Error reading {file_path}: {str(e)}")
        
        return results
    
    def _search_file_by_phone(
        self,
        file_path: Path,
        phone_clean: str
    ) -> List[Dict[str, Any]]:
        """Search a single file by phone number"""
        results = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.DictReader(f, delimiter='|')
                
                for row in reader:
                    # Check if phone column exists (may not be in all files)
                    phone = row.get('phone', '').strip() or row.get('addr_phone', '').strip()
                    if phone:
                        phone_normalized = re.sub(r'[\s\-\(\)]', '', phone)
                        if phone_clean in phone_normalized:
                            contractor = self._parse_row(row, file_path.name)
                            if contractor:
                                results.append(contractor)
        
        except Exception as e:
            logger.error(f"Error reading {file_path}: {str(e)}")
        
        return results
    
    def _parse_row(self, row: Dict[str, str], source_file: str) -> Optional[Dict[str, Any]]:
        """Parse a row from contractor file into contractor dictionary"""
        # Get license number - required
        license_no = row.get('license_no', '').strip()
        if not license_no:
            return None
        
        # Get name
        name = row.get('full_name', '').strip()
        if not name:
            first = row.get('first_name', '').strip()
            middle = row.get('middle_name', '').strip()
            last = row.get('last_name', '').strip()
            suffix = row.get('name_suffix', '').strip()
            name_parts = [first, middle, last, suffix]
            name = ' '.join([p for p in name_parts if p])
        
        if not name:
            return None
        
        # Get specialty
        specialty = row.get('profession_name', '').strip()
        if not specialty:
            specialty = row.get('license_type_name', '').strip()
        if not specialty:
            specialty = 'Contractor'
        
        # Build address
        addr_parts = []
        if row.get('addr_line_1'):
            addr_parts.append(row.get('addr_line_1').strip())
        if row.get('addr_line_2'):
            addr_parts.append(row.get('addr_line_2').strip())
        
        city = row.get('addr_city', '').strip()
        state = row.get('addr_state', '').strip() or 'NJ'
        zipcode = row.get('addr_zipcode', '').strip()
        county = row.get('addr_county', '').strip()
        
        address_components = []
        if addr_parts:
            address_components.append(', '.join(addr_parts))
        if city:
            address_components.append(city)
        if state:
            address_components.append(state)
        if zipcode:
            address_components.append(zipcode)
        
        address = ', '.join(address_components) if address_components else ''
        
        # Get other fields
        email = row.get('addr_email', '').strip()
        phone = row.get('phone', '').strip() or row.get('addr_phone', '').strip()
        license_status = row.get('license_status_name', '').strip() or 'Unknown'
        
        contractor = {
            "contractor_id": f"file_{license_no.replace(' ', '_').replace('-', '_')}",
            "name": name,
            "specialty": specialty,
            "license_number": license_no,
            "rating": 0.0,  # Will be populated from reviews
            "phone": phone,
            "email": email,
            "address": address,
            "zipcode": zipcode,
            "city": city,
            "state": state,
            "county": county,
            "years_experience": 0,
            "insurance_status": license_status,
            "bonded": False,
            "issue_date": row.get('issue_date', '').strip(),
            "expiration_date": row.get('expiration_date', '').strip(),
            "data_source": "contractor_files",
            "source_file": source_file
        }
        
        return contractor

