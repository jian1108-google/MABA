"""
Import NJ contractor data from pipe-delimited text files

This script reads pipe-delimited contractor files and imports them into the database.
Supports importing single files, multiple files, or all contractor files in a directory.

Files:
- All_contractor.txt: All active contractors
- Plumber.txt, electric_1.txt, HVAC.txt, etc.: Specialty-specific contractors
"""

import sys
import os
import csv
import logging
import glob
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from services.database_service import DatabaseService
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Default contractor file patterns
DEFAULT_CONTRACTOR_FILES = [
    "All_contractor.txt",
    "Plumber.txt",
    "electric_1.txt",
    "HVAC.txt",
    "HVAC_2.txt",
    "Landscaper.txt",
    "Interior_design.txt",
    "Apprasial.txt"
]


def parse_contractor_row(row: Dict[str, str], row_num: int) -> Optional[Dict[str, Any]]:
    """
    Parse a single row from the contractor file into database format
    
    Args:
        row: Dictionary with column names as keys
        row_num: Row number for error reporting
        
    Returns:
        Contractor dictionary or None if row should be skipped
    """
    # Get license number - required field
    license_no = row.get('license_no', '').strip()
    if not license_no:
        return None
    
    # Get name - prefer full_name, fallback to constructing from parts
    name = row.get('full_name', '').strip()
    if not name:
        first = row.get('first_name', '').strip()
        middle = row.get('middle_name', '').strip()
        last = row.get('last_name', '').strip()
        suffix = row.get('name_suffix', '').strip()
        
        name_parts = [first, middle, last, suffix]
        name = ' '.join([p for p in name_parts if p])
    
    if not name:
        # Skip rows without names
        return None
    
    # Get specialty - prefer profession_name, fallback to license_type_name
    specialty = row.get('profession_name', '').strip()
    if not specialty:
        specialty = row.get('license_type_name', '').strip()
    if not specialty:
        specialty = 'Contractor'  # Default
    
    # Build address from components
    addr_parts = []
    if row.get('addr_line_1'):
        addr_parts.append(row.get('addr_line_1').strip())
    if row.get('addr_line_2'):
        addr_parts.append(row.get('addr_line_2').strip())
    
    city = row.get('addr_city', '').strip()
    state = row.get('addr_state', '').strip() or 'NJ'
    zipcode = row.get('addr_zipcode', '').strip()
    county = row.get('addr_county', '').strip()
    
    # Build full address string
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
    
    # Get email
    email = row.get('addr_email', '').strip()
    
    # Get license status
    license_status = row.get('license_status_name', '').strip() or 'Unknown'
    
    # Generate contractor_id from license number
    contractor_id = f"nj_{license_no.replace(' ', '_').replace('-', '_')}"
    
    # Create contractor dictionary
    contractor = {
        "contractor_id": contractor_id,
        "name": name,
        "specialty": specialty,
        "license_number": license_no,
        "rating": 0.0,  # Not available in source data
        "phone": "",  # Not available in source data
        "email": email,
        "address": address,
        "years_experience": 0,  # Not available in source data
        "insurance_status": license_status,  # Use license status as proxy
        "bonded": False,  # Not available in source data
        # Additional metadata we can store in notes or separate fields
        "county": county,
        "issue_date": row.get('issue_date', '').strip(),
        "expiration_date": row.get('expiration_date', '').strip(),
    }
    
    return contractor


def find_contractor_files(directory: str = "..") -> List[str]:
    """
    Find all contractor files in the directory
    
    Args:
        directory: Directory to search (default: parent directory)
        
    Returns:
        List of file paths
    """
    files = []
    dir_path = Path(directory)
    
    # Look for known contractor files
    for filename in DEFAULT_CONTRACTOR_FILES:
        file_path = dir_path / filename
        if file_path.exists():
            files.append(str(file_path))
    
    # Also look for any .txt files that might be contractor files
    # (but exclude node_modules and other non-contractor files)
    for txt_file in dir_path.glob("*.txt"):
        if txt_file.name not in DEFAULT_CONTRACTOR_FILES:
            # Check if it has the contractor file header
            try:
                with open(txt_file, 'r', encoding='utf-8', errors='ignore') as f:
                    first_line = f.readline()
                    if 'license_no' in first_line and 'full_name' in first_line:
                        files.append(str(txt_file))
            except:
                pass
    
    return sorted(files)


def import_contractors_from_file(file_path: str, existing_contractors: Dict[str, Any],
                                 update_existing: bool = False, 
                                 limit: Optional[int] = None, 
                                 skip_rows: int = 0) -> Dict[str, int]:
    """
    Import contractors from pipe-delimited file
    
    Args:
        file_path: Path to the pipe-delimited file
        existing_contractors: Dictionary of existing contractors (by license_number) - will be updated
        update_existing: If True, update existing contractors (not implemented yet)
        limit: Maximum number of contractors to import (None = all)
        skip_rows: Number of rows to skip at the start (for resuming)
        
    Returns:
        Dictionary with import statistics
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_name = Path(file_path).name
    logger.info(f"\n{'='*60}")
    logger.info(f"📄 Processing: {file_name}")
    logger.info(f"{'='*60}")
    
    database_service = DatabaseService()
    
    stats = {
        "total": 0,
        "imported": 0,
        "skipped": 0,
        "errors": 0,
        "duplicates": 0
    }
    
    try:
        # Read pipe-delimited file
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            # Use csv reader with pipe delimiter
            reader = csv.DictReader(f, delimiter='|')
            
            rows_processed = 0
            rows_skipped = 0
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                # Skip rows if resuming
                if row_num <= skip_rows:
                    continue
                
                # Check limit
                if limit and stats["imported"] >= limit:
                    logger.info(f"Reached import limit of {limit}")
                    break
                
                try:
                    # Parse row
                    contractor = parse_contractor_row(row, row_num)
                    if not contractor:
                        rows_skipped += 1
                        continue
                    
                    stats["total"] += 1
                    rows_processed += 1
                    
                    # Check for duplicates
                    license_number = contractor.get("license_number", "")
                    if license_number in existing_contractors:
                        stats["duplicates"] += 1
                        if rows_processed % 1000 == 0:
                            logger.info(f"Processed {rows_processed} rows... (skipped {stats['duplicates']} duplicates)")
                        continue
                    
                    # Import to database
                    try:
                        result = database_service.create_contractor(contractor)
                        if result:
                            stats["imported"] += 1
                            existing_contractors[license_number] = contractor  # Add to cache
                            
                            # Log progress every 100 imports
                            if stats["imported"] % 100 == 0:
                                logger.info(f"Imported {stats['imported']} contractors...")
                        else:
                            stats["errors"] += 1
                    except Exception as e:
                        stats["errors"] += 1
                        if stats["errors"] <= 10:  # Only log first 10 errors
                            logger.warning(f"Error importing row {row_num} ({contractor.get('name', 'Unknown')}): {str(e)}")
                
                except Exception as e:
                    stats["errors"] += 1
                    if stats["errors"] <= 10:  # Only log first 10 errors
                        logger.warning(f"Error parsing row {row_num}: {str(e)}")
                    continue
    
    except Exception as e:
        logger.error(f"Error reading file: {str(e)}")
        raise
    
    # Final statistics for this file
    logger.info(f"\n📊 {file_name} Statistics:")
    logger.info(f"  Total rows processed: {stats['total']}")
    logger.info(f"  Successfully imported: {stats['imported']}")
    logger.info(f"  Duplicates skipped: {stats['duplicates']}")
    logger.info(f"  Errors: {stats['errors']}")
    logger.info(f"  Rows skipped (no data): {rows_skipped}")
    
    return stats


def import_all_contractor_files(directory: str = "..", 
                                file_patterns: Optional[List[str]] = None,
                                limit: Optional[int] = None,
                                update_existing: bool = False) -> Dict[str, Any]:
    """
    Import all contractor files from a directory
    
    Args:
        directory: Directory containing contractor files
        file_patterns: Optional list of specific files to import (if None, imports all found)
        limit: Maximum number of contractors to import per file (None = all)
        update_existing: If True, update existing contractors
        
    Returns:
        Dictionary with overall import statistics
    """
    # Find all contractor files
    if file_patterns:
        files = [Path(directory) / f for f in file_patterns if (Path(directory) / f).exists()]
        files = [str(f) for f in files]
    else:
        files = find_contractor_files(directory)
    
    if not files:
        logger.warning(f"No contractor files found in {directory}")
        return {"total_files": 0, "total_imported": 0, "total_duplicates": 0, "total_errors": 0}
    
    logger.info(f"\n{'='*60}")
    logger.info(f"🚀 Starting batch import of {len(files)} files")
    logger.info(f"{'='*60}")
    
    # Load existing contractors once for all files
    database_service = DatabaseService()
    existing_contractors = {}
    try:
        existing_list = database_service.get_contractors()
        existing_contractors = {c.get("license_number", ""): c for c in existing_list}
        logger.info(f"Found {len(existing_contractors)} existing contractors in database")
    except Exception as e:
        logger.warning(f"Could not load existing contractors: {str(e)}")
    
    # Overall statistics
    overall_stats = {
        "total_files": len(files),
        "files_processed": 0,
        "total_imported": 0,
        "total_duplicates": 0,
        "total_errors": 0,
        "file_stats": {}
    }
    
    # Process each file
    for file_path in files:
        try:
            file_stats = import_contractors_from_file(
                file_path=file_path,
                existing_contractors=existing_contractors,
                update_existing=update_existing,
                limit=limit,
                skip_rows=0
            )
            
            overall_stats["files_processed"] += 1
            overall_stats["total_imported"] += file_stats["imported"]
            overall_stats["total_duplicates"] += file_stats["duplicates"]
            overall_stats["total_errors"] += file_stats["errors"]
            overall_stats["file_stats"][Path(file_path).name] = file_stats
            
        except Exception as e:
            logger.error(f"❌ Error processing {Path(file_path).name}: {str(e)}")
            overall_stats["total_errors"] += 1
            continue
    
    # Final summary
    logger.info(f"\n{'='*60}")
    logger.info("🎉 BATCH IMPORT COMPLETE")
    logger.info(f"{'='*60}")
    logger.info(f"Files processed: {overall_stats['files_processed']} / {overall_stats['total_files']}")
    logger.info(f"Total imported: {overall_stats['total_imported']}")
    logger.info(f"Total duplicates: {overall_stats['total_duplicates']}")
    logger.info(f"Total errors: {overall_stats['total_errors']}")
    logger.info(f"{'='*60}")
    
    return overall_stats


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Import NJ contractor data from pipe-delimited files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Import ALL contractor files (recommended)
  python import_all_contractors.py --all
  
  # Import specific file
  python import_all_contractors.py --file "../All_contractor.txt"
  
  # Import multiple specific files
  python import_all_contractors.py --files "../All_contractor.txt" "../Plumber.txt" "../electric_1.txt"
  
  # Import first 1000 contractors from each file (for testing)
  python import_all_contractors.py --all --limit 1000
  
  # Import from specific directory
  python import_all_contractors.py --all --dir "../"
        """
    )
    
    parser.add_argument("--file", type=str, 
                       help="Path to single pipe-delimited contractor file")
    parser.add_argument("--files", type=str, nargs="+",
                       help="Paths to multiple contractor files")
    parser.add_argument("--all", action="store_true",
                       help="Import all contractor files found in directory")
    parser.add_argument("--dir", type=str, default="..",
                       help="Directory to search for contractor files (default: parent directory)")
    parser.add_argument("--limit", type=int, default=None,
                       help="Maximum number of contractors to import per file (for testing)")
    parser.add_argument("--skip", type=int, default=0,
                       help="Number of rows to skip at start (for single file import)")
    parser.add_argument("--update", action="store_true",
                       help="Update existing contractors (not implemented yet)")
    
    args = parser.parse_args()
    
    try:
        if args.all:
            # Import all files
            overall_stats = import_all_contractor_files(
                directory=args.dir,
                limit=args.limit,
                update_existing=args.update
            )
            
            print(f"\n✅ Batch import complete!")
            print(f"   Files processed: {overall_stats['files_processed']} / {overall_stats['total_files']}")
            print(f"   Total imported: {overall_stats['total_imported']}")
            print(f"   Total duplicates: {overall_stats['total_duplicates']}")
            print(f"   Total errors: {overall_stats['total_errors']}")
            
        elif args.files:
            # Import multiple specific files
            overall_stats = import_all_contractor_files(
                directory=args.dir,
                file_patterns=args.files,
                limit=args.limit,
                update_existing=args.update
            )
            
            print(f"\n✅ Batch import complete!")
            print(f"   Files processed: {overall_stats['files_processed']} / {overall_stats['total_files']}")
            print(f"   Total imported: {overall_stats['total_imported']}")
            print(f"   Total duplicates: {overall_stats['total_duplicates']}")
            print(f"   Total errors: {overall_stats['total_errors']}")
            
        elif args.file:
            # Import single file
            database_service = DatabaseService()
            existing_contractors = {}
            try:
                existing_list = database_service.get_contractors()
                existing_contractors = {c.get("license_number", ""): c for c in existing_list}
                logger.info(f"Found {len(existing_contractors)} existing contractors in database")
            except Exception as e:
                logger.warning(f"Could not load existing contractors: {str(e)}")
            
            stats = import_contractors_from_file(
                file_path=args.file,
                existing_contractors=existing_contractors,
                update_existing=args.update,
                limit=args.limit,
                skip_rows=args.skip
            )
            
            print(f"\n✅ Import complete!")
            print(f"   Imported: {stats['imported']}")
            print(f"   Duplicates: {stats['duplicates']}")
            print(f"   Errors: {stats['errors']}")
        else:
            parser.print_help()
            print("\n❌ Error: Must specify --file, --files, or --all")
            sys.exit(1)
        
    except Exception as e:
        logger.error(f"Import failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

