"""
Script to populate contractor database with real data
Can import from CSV, Google Places API, or manual entry
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from services.database_service import DatabaseService
from services.contractor_service import ContractorService
from dotenv import load_dotenv

load_dotenv()


def import_from_google_places(location: str, contractor_type: str, state: str = "New Jersey", limit: int = None):
    """Import contractors from Google Places API"""
    print(f"🔍 Searching Google Places for {contractor_type} in {location}, {state}...")
    
    database_service = DatabaseService()
    contractor_service = ContractorService(database_service=database_service)
    
    if not contractor_service.google_places_enabled:
        print("❌ Google Places API key not found. Set GOOGLE_PLACES_API_KEY in .env")
        return
    
    # Search for contractors
    # Google Places API has a limit of 60 results per query
    search_limit = limit if limit else 60
    contractors = contractor_service.search_contractors(
        state=state,
        contractor_type=contractor_type,
        location=location,
        radius=50,  # 50 mile radius
        limit=search_limit
    )
    
    if not contractors:
        print("⚠️ No contractors found")
        return
    
    print(f"✅ Found {len(contractors)} contractors")
    
    # Import into database
    imported = 0
    for contractor in contractors:
        try:
            # Convert to database format
            contractor_data = {
                "contractor_id": contractor.get("contractor_id", ""),
                "name": contractor.get("name", ""),
                "specialty": contractor.get("license_type", contractor_type),
                "license_number": contractor.get("license_number", ""),
                "rating": contractor.get("rating", 0.0),
                "phone": contractor.get("phone", ""),
                "email": contractor.get("email", ""),
                "address": contractor.get("address", ""),
                "years_experience": contractor.get("years_experience", 0),
                "insurance_status": contractor.get("insurance_status", "Unknown"),
                "bonded": contractor.get("bonded", False)
            }
            
            # Check if already exists
            existing = database_service.get_contractors()
            if any(c.get("contractor_id") == contractor_data["contractor_id"] for c in existing):
                print(f"⏭️  Skipping {contractor_data['name']} (already exists)")
                continue
            
            database_service.create_contractor(contractor_data)
            imported += 1
            print(f"✅ Imported: {contractor_data['name']}")
        except Exception as e:
            print(f"❌ Error importing {contractor.get('name', 'Unknown')}: {str(e)}")
    
    print(f"\n✅ Successfully imported {imported} contractors")


def import_from_csv(csv_path: str):
    """Import contractors from CSV file"""
    import csv
    
    print(f"📄 Reading contractors from {csv_path}...")
    
    database_service = DatabaseService()
    
    imported = 0
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                contractor_data = {
                    "contractor_id": row.get("contractor_id", ""),
                    "name": row.get("name", ""),
                    "specialty": row.get("specialty", row.get("license_type", "")),
                    "license_number": row.get("license_number", ""),
                    "rating": float(row.get("rating", 0)) if row.get("rating") else 0.0,
                    "phone": row.get("phone", ""),
                    "email": row.get("email", ""),
                    "address": row.get("address", ""),
                    "years_experience": int(row.get("years_experience", 0)) if row.get("years_experience") else 0,
                    "insurance_status": row.get("insurance_status", "Unknown"),
                    "bonded": row.get("bonded", "").lower() == "true"
                }
                
                database_service.create_contractor(contractor_data)
                imported += 1
                print(f"✅ Imported: {contractor_data['name']}")
            except Exception as e:
                print(f"❌ Error importing row: {str(e)}")
    
    print(f"\n✅ Successfully imported {imported} contractors from CSV")


def manual_entry():
    """Manually enter a contractor"""
    database_service = DatabaseService()
    
    print("\n📝 Manual Contractor Entry")
    print("=" * 50)
    
    contractor_data = {
        "contractor_id": input("Contractor ID (or press Enter to auto-generate): ").strip() or None,
        "name": input("Name: ").strip(),
        "specialty": input("Specialty (e.g., General Contractor): ").strip(),
        "license_number": input("License Number: ").strip(),
        "rating": float(input("Rating (0-5): ").strip() or 0),
        "phone": input("Phone: ").strip(),
        "email": input("Email: ").strip(),
        "address": input("Address: ").strip(),
        "years_experience": int(input("Years Experience: ").strip() or 0),
        "insurance_status": input("Insurance Status (Current/Unknown): ").strip() or "Unknown",
        "bonded": input("Bonded (true/false): ").strip().lower() == "true"
    }
    
    try:
        result = database_service.create_contractor(contractor_data)
        print(f"\n✅ Successfully created contractor: {result['name']}")
    except Exception as e:
        print(f"\n❌ Error creating contractor: {str(e)}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Populate contractor database")
    parser.add_argument("--google-places", action="store_true", help="Import from Google Places API")
    parser.add_argument("--location", type=str, help="Location for Google Places search (e.g., 'Newark, NJ')")
    parser.add_argument("--type", type=str, default="General Contractor", help="Contractor type")
    parser.add_argument("--state", type=str, default="New Jersey", help="State")
    parser.add_argument("--limit", type=int, default=None, help="Number of contractors to import (default: 60, Google Places API limit)")
    parser.add_argument("--csv", type=str, help="Import from CSV file")
    parser.add_argument("--manual", action="store_true", help="Manual entry")
    
    args = parser.parse_args()
    
    if args.google_places:
        if not args.location:
            print("❌ --location is required for Google Places import")
            sys.exit(1)
        import_from_google_places(args.location, args.type, args.state, args.limit)
    elif args.csv:
        import_from_csv(args.csv)
    elif args.manual:
        manual_entry()
    else:
        print("Usage:")
        print("  Import from Google Places: python populate_contractors.py --google-places --location 'Newark, NJ'")
        print("  Import from CSV: python populate_contractors.py --csv contractors.csv")
        print("  Manual entry: python populate_contractors.py --manual")

