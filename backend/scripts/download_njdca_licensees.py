"""
Download and import NJDCA Standard Licensee Lists from Box.com

The NJ Division of Consumer Affairs provides official "Standard Licensee Lists" 
hosted on Box.com. This is the legal, most reliable way to get contractor data.

Repository: https://www.njconsumeraffairs.gov/verifylicense (look for Standard Files link)
Files are typically in CSV or Excel format.

Data Included:
- License/Registration Number (e.g., 13VH...)
- Full Name (Individual or Business)
- Mailing Address (Street, City, Zip, County)
- License Status (Active, Expired, Suspended)
- Issue and Expiration Dates

Data Excluded:
- Email addresses and phone numbers (purposely excluded to prevent spam)
"""

import sys
import os
import csv
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse, parse_qs
import re

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import httpx
from services.database_service import DatabaseService
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import pandas for Excel support (optional)
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    logger.warning("pandas not installed. Excel files will not be supported. Install with: pip install pandas openpyxl")


class NJDCALicenseeDownloader:
    """Download and parse NJDCA Standard Licensee Lists"""
    
    def __init__(self):
        self.database_service = DatabaseService()
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }
    
    def download_from_url(self, url: str, output_path: Optional[str] = None) -> str:
        """
        Download file from URL (supports direct links and Box.com shared links)
        
        Args:
            url: URL to download from (can be direct link or Box.com shared link)
            output_path: Optional path to save file. If None, uses temp directory.
            
        Returns:
            Path to downloaded file
        """
        if output_path is None:
            # Create temp directory
            temp_dir = Path(__file__).parent / "temp"
            temp_dir.mkdir(exist_ok=True)
            
            # Extract filename from URL or use default
            filename = "njdca_licensees"
            if "/" in url:
                filename = url.split("/")[-1].split("?")[0] or "njdca_licensees"
            
            output_path = str(temp_dir / filename)
        
        logger.info(f"Downloading from: {url}")
        logger.info(f"Saving to: {output_path}")
        
        try:
            with httpx.Client(headers=self.headers, timeout=30.0, follow_redirects=True) as client:
                response = client.get(url)
                response.raise_for_status()
                
                # Write to file
                with open(output_path, 'wb') as f:
                    f.write(response.content)
                
                logger.info(f"✅ Downloaded {len(response.content)} bytes to {output_path}")
                return output_path
                
        except httpx.HTTPError as e:
            logger.error(f"HTTP error downloading file: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Error downloading file: {str(e)}")
            raise
    
    def parse_csv_file(self, file_path: str) -> List[Dict[str, Any]]:
        """Parse CSV file and return list of contractor dictionaries"""
        logger.info(f"Parsing CSV file: {file_path}")
        
        contractors = []
        
        try:
            # Try different encodings
            encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
            
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding, newline='') as f:
                        # Try to detect delimiter
                        sample = f.read(1024)
                        f.seek(0)
                        sniffer = csv.Sniffer()
                        delimiter = sniffer.sniff(sample).delimiter
                        
                        reader = csv.DictReader(f, delimiter=delimiter)
                        
                        for row_num, row in enumerate(reader, start=2):
                            try:
                                contractor = self._parse_row(row, row_num)
                                if contractor:
                                    contractors.append(contractor)
                            except Exception as e:
                                logger.warning(f"Error parsing row {row_num}: {str(e)}")
                                continue
                    
                    logger.info(f"✅ Successfully parsed {len(contractors)} contractors from CSV")
                    return contractors
                    
                except UnicodeDecodeError:
                    continue
                except Exception as e:
                    logger.error(f"Error parsing CSV with encoding {encoding}: {str(e)}")
                    if encoding == encodings[-1]:
                        raise
                    continue
            
            raise Exception("Could not parse CSV with any encoding")
            
        except Exception as e:
            logger.error(f"Error parsing CSV file: {str(e)}")
            raise
    
    def parse_excel_file(self, file_path: str, sheet_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """Parse Excel file and return list of contractor dictionaries"""
        if not PANDAS_AVAILABLE:
            raise ImportError("pandas is required for Excel files. Install with: pip install pandas openpyxl")
        
        logger.info(f"Parsing Excel file: {file_path}")
        
        try:
            # Read Excel file
            if sheet_name:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
            else:
                df = pd.read_excel(file_path)
            
            contractors = []
            
            # Convert DataFrame to list of dicts
            for idx, row in df.iterrows():
                try:
                    contractor = self._parse_row(row.to_dict(), idx + 2)
                    if contractor:
                        contractors.append(contractor)
                except Exception as e:
                    logger.warning(f"Error parsing row {idx + 2}: {str(e)}")
                    continue
            
            logger.info(f"✅ Successfully parsed {len(contractors)} contractors from Excel")
            return contractors
            
        except Exception as e:
            logger.error(f"Error parsing Excel file: {str(e)}")
            raise
    
    def _parse_row(self, row: Dict[str, Any], row_num: int) -> Optional[Dict[str, Any]]:
        """
        Parse a single row from CSV/Excel into contractor dictionary
        
        Adapts to different column name variations in NJDCA files
        """
        # Normalize column names (case-insensitive, handle variations)
        normalized_row = {}
        for key, value in row.items():
            if key:
                normalized_key = key.strip().lower().replace('_', ' ').replace('-', ' ')
                normalized_row[normalized_key] = value
        
        # Extract license number (common variations)
        license_number = (
            normalized_row.get('license number') or
            normalized_row.get('license') or
            normalized_row.get('registration number') or
            normalized_row.get('reg number') or
            normalized_row.get('license no') or
            normalized_row.get('lic no') or
            ''
        )
        
        if not license_number or str(license_number).strip() == '':
            # Skip rows without license numbers
            return None
        
        license_number = str(license_number).strip()
        
        # Extract name (common variations)
        name = (
            normalized_row.get('name') or
            normalized_row.get('contractor name') or
            normalized_row.get('business name') or
            normalized_row.get('company name') or
            normalized_row.get('full name') or
            ''
        )
        name = str(name).strip() if name else ''
        
        if not name:
            # Try to construct from first/last name
            first_name = normalized_row.get('first name', '')
            last_name = normalized_row.get('last name', '')
            if first_name or last_name:
                name = f"{first_name} {last_name}".strip()
        
        # Extract address components
        street = (
            normalized_row.get('address') or
            normalized_row.get('street address') or
            normalized_row.get('street') or
            ''
        )
        city = normalized_row.get('city', '')
        state = normalized_row.get('state', 'NJ')
        zip_code = normalized_row.get('zip') or normalized_row.get('zip code') or normalized_row.get('postal code', '')
        county = normalized_row.get('county', '')
        
        # Build full address
        address_parts = [street, city, state, zip_code]
        address = ', '.join([str(p).strip() for p in address_parts if p and str(p).strip()])
        
        # Extract license status
        status = (
            normalized_row.get('status') or
            normalized_row.get('license status') or
            normalized_row.get('registration status') or
            'Unknown'
        )
        status = str(status).strip() if status else 'Unknown'
        
        # Extract dates
        issue_date = normalized_row.get('issue date') or normalized_row.get('issued date', '')
        expiration_date = (
            normalized_row.get('expiration date') or
            normalized_row.get('exp date') or
            normalized_row.get('expires') or
            ''
        )
        
        # Determine license type from specialty or other fields
        license_type = (
            normalized_row.get('license type') or
            normalized_row.get('type') or
            normalized_row.get('specialty') or
            'Home Improvement Contractor'  # Default for HIC files
        )
        
        # Create contractor dictionary
        contractor = {
            "contractor_id": f"nj_{license_number.replace(' ', '_').replace('-', '_')}",
            "name": name,
            "specialty": str(license_type).strip() if license_type else "Home Improvement Contractor",
            "license_number": license_number,
            "address": address,
            "license_status": status,
            "expiration_date": str(expiration_date).strip() if expiration_date else "",
            "issue_date": str(issue_date).strip() if issue_date else "",
            "county": str(county).strip() if county else "",
            "state": "New Jersey",
            "data_source": "njdca_official"
        }
        
        return contractor
    
    def import_to_database(self, contractors: List[Dict[str, Any]], update_existing: bool = False) -> Dict[str, int]:
        """
        Import contractors into database
        
        Args:
            contractors: List of contractor dictionaries
            update_existing: If True, update existing contractors. If False, skip duplicates.
            
        Returns:
            Dictionary with import statistics
        """
        stats = {
            "total": len(contractors),
            "imported": 0,
            "updated": 0,
            "skipped": 0,
            "errors": 0
        }
        
        logger.info(f"Importing {len(contractors)} contractors to database...")
        
        # Get existing contractors for duplicate checking
        existing_contractors = {c.get("license_number", ""): c for c in self.database_service.get_contractors()}
        
        for contractor in contractors:
            try:
                license_number = contractor.get("license_number", "")
                
                # Check if already exists
                if license_number in existing_contractors:
                    if update_existing:
                        # Update existing contractor
                        existing_id = existing_contractors[license_number].get("contractor_id")
                        # Note: Update functionality would need to be added to DatabaseService
                        logger.info(f"⏭️  Skipping {contractor.get('name')} (already exists, update not implemented)")
                        stats["skipped"] += 1
                    else:
                        logger.info(f"⏭️  Skipping {contractor.get('name')} (already exists)")
                        stats["skipped"] += 1
                    continue
                
                # Create new contractor
                result = self.database_service.create_contractor(contractor)
                if result:
                    stats["imported"] += 1
                    logger.info(f"✅ Imported: {contractor.get('name')} ({license_number})")
                else:
                    stats["errors"] += 1
                    
            except Exception as e:
                stats["errors"] += 1
                logger.error(f"❌ Error importing {contractor.get('name', 'Unknown')}: {str(e)}")
        
        logger.info(f"\n📊 Import Statistics:")
        logger.info(f"  Total: {stats['total']}")
        logger.info(f"  Imported: {stats['imported']}")
        logger.info(f"  Skipped: {stats['skipped']}")
        logger.info(f"  Errors: {stats['errors']}")
        
        return stats


def download_and_import(file_url: str, file_path: Optional[str] = None, update_existing: bool = False):
    """
    Download NJDCA licensee file and import to database
    
    Args:
        file_url: URL to download file from (Box.com link or direct download)
        file_path: Optional local file path (if file already downloaded)
        update_existing: If True, update existing contractors
    """
    downloader = NJDCALicenseeDownloader()
    
    # Download file if URL provided
    if file_url and not file_path:
        file_path = downloader.download_from_url(file_url)
    
    if not file_path or not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Determine file type and parse
    file_ext = Path(file_path).suffix.lower()
    
    if file_ext == '.csv' or file_ext == '.txt':
        contractors = downloader.parse_csv_file(file_path)
    elif file_ext in ['.xlsx', '.xls']:
        contractors = downloader.parse_excel_file(file_path)
    else:
        # Try CSV first, then Excel
        try:
            contractors = downloader.parse_csv_file(file_path)
        except:
            if PANDAS_AVAILABLE:
                contractors = downloader.parse_excel_file(file_path)
            else:
                raise ValueError(f"Unknown file type: {file_ext}. Install pandas for Excel support.")
    
    # Import to database
    stats = downloader.import_to_database(contractors, update_existing=update_existing)
    
    return stats


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Download and import NJDCA Standard Licensee Lists",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download and import from URL
  python download_njdca_licensees.py --url "https://box.com/shared/static/..."

  # Import from local file
  python download_njdca_licensees.py --file "hic_licensees.csv"

  # Update existing contractors
  python download_njdca_licensees.py --file "hic_licensees.csv" --update

Note: Find the official NJDCA Standard Licensee Lists at:
  https://www.njconsumeraffairs.gov/verifylicense
  (Look for "Standard Files" or "Standard Licensee Lists" link)
        """
    )
    
    parser.add_argument("--url", type=str, help="URL to download file from (Box.com link)")
    parser.add_argument("--file", type=str, help="Local file path (if already downloaded)")
    parser.add_argument("--update", action="store_true", help="Update existing contractors (default: skip duplicates)")
    
    args = parser.parse_args()
    
    if not args.url and not args.file:
        parser.print_help()
        print("\n❌ Error: Either --url or --file must be provided")
        sys.exit(1)
    
    try:
        stats = download_and_import(
            file_url=args.url,
            file_path=args.file,
            update_existing=args.update
        )
        
        print(f"\n✅ Successfully imported {stats['imported']} contractors")
        if stats['skipped'] > 0:
            print(f"⏭️  Skipped {stats['skipped']} duplicates")
        if stats['errors'] > 0:
            print(f"❌ {stats['errors']} errors occurred")
            
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        sys.exit(1)








