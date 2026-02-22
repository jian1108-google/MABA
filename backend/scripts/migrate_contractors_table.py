"""
Migration script to migrate contractors table to new schema
Maps old columns to new model structure
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from database.models import engine, SessionLocal
from sqlalchemy import text
import sqlite3
import json

def migrate_contractors_table():
    """Migrate contractors table from old schema to new schema"""
    print("🔧 Migrating contractors table to new schema...")
    
    # Check if column exists
    db_path = os.getenv("DATABASE_URL", "sqlite:///./maba.db").replace("sqlite:///", "")
    if not os.path.exists(db_path):
        print(f"❌ Database file not found: {db_path}")
        return False
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check current schema
        cursor.execute("PRAGMA table_info(contractors)")
        columns = [col[1] for col in cursor.fetchall()]
        
        # Check if already migrated
        if "contractor_id" in columns and "license_number" in columns:
            print("✅ Table already has new schema")
            conn.close()
            return True
        
        print("📝 Migrating from old schema to new schema...")
        
        # Get existing data
        cursor.execute("SELECT * FROM contractors")
        old_data = cursor.fetchall()
        old_columns = [col[1] for col in cursor.execute("PRAGMA table_info(contractors)").fetchall()]
        
        print(f"   Found {len(old_data)} existing records")
        
        # Create new table with correct schema
        cursor.execute("DROP TABLE IF EXISTS contractors_new")
        cursor.execute("""
            CREATE TABLE contractors_new (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contractor_id TEXT UNIQUE,
                name TEXT,
                specialty TEXT,
                license_number TEXT,
                rating REAL,
                phone TEXT,
                email TEXT,
                address TEXT,
                years_experience INTEGER,
                insurance_status TEXT,
                bonded BOOLEAN
            )
        """)
        
        # Migrate data
        migrated_count = 0
        for row in old_data:
            row_dict = dict(zip(old_columns, row))
            
            # Map old columns to new columns
            contractor_id = f"contractor_{row_dict.get('id', migrated_count + 1)}"
            name = row_dict.get('name', '')
            specialty = row_dict.get('specialty', '')
            
            # Try to extract license from licenses field (might be JSON or text)
            license_number = ""
            if 'licenses' in row_dict and row_dict['licenses']:
                try:
                    licenses_data = json.loads(row_dict['licenses']) if isinstance(row_dict['licenses'], str) else row_dict['licenses']
                    if isinstance(licenses_data, list) and len(licenses_data) > 0:
                        license_number = licenses_data[0].get('number', '') if isinstance(licenses_data[0], dict) else str(licenses_data[0])
                    elif isinstance(licenses_data, dict):
                        license_number = licenses_data.get('number', '')
                except:
                    license_number = str(row_dict.get('licenses', ''))[:50]  # Take first 50 chars
            
            rating = row_dict.get('rating', 0.0) or 0.0
            
            # Extract phone/email from contact_info
            phone = ""
            email = ""
            if 'contact_info' in row_dict and row_dict['contact_info']:
                try:
                    contact = json.loads(row_dict['contact_info']) if isinstance(row_dict['contact_info'], str) else row_dict['contact_info']
                    if isinstance(contact, dict):
                        phone = contact.get('phone', '')
                        email = contact.get('email', '')
                except:
                    # Try to extract from text
                    contact_text = str(row_dict.get('contact_info', ''))
                    if '@' in contact_text:
                        email = contact_text.split('@')[0] + '@' + contact_text.split('@')[1].split()[0] if '@' in contact_text else ''
            
            address = ""  # Not in old schema
            years_experience = row_dict.get('years_experience', 0) or 0
            insurance_status = "Unknown"  # Not in old schema
            bonded = False  # Not in old schema
            
            # Insert into new table
            cursor.execute("""
                INSERT INTO contractors_new 
                (contractor_id, name, specialty, license_number, rating, phone, email, address, years_experience, insurance_status, bonded)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (contractor_id, name, specialty, license_number, rating, phone, email, address, years_experience, insurance_status, bonded))
            
            migrated_count += 1
        
        # Drop old table
        cursor.execute("DROP TABLE contractors")
        
        # Rename new table
        cursor.execute("ALTER TABLE contractors_new RENAME TO contractors")
        
        # Create indexes
        cursor.execute("CREATE INDEX IF NOT EXISTS ix_contractors_contractor_id ON contractors(contractor_id)")
        
        conn.commit()
        print(f"✅ Successfully migrated {migrated_count} records to new schema")
        conn.close()
        return True
        
    except Exception as e:
        conn.rollback()
        conn.close()
        print(f"❌ Migration failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = migrate_contractors_table()
    if success:
        print("\n✅ Migration complete! You can now import contractors.")
    else:
        print("\n❌ Migration failed. Please check the error messages above.")
        sys.exit(1)
