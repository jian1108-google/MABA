"""
Script to populate database with sample data
Run this to add initial data for testing
"""

import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from services.database_service import get_db_service

def populate_sample_data():
    """Populate database with sample data"""
    db = get_db_service()
    
    print("📊 Populating database with sample data...")
    
    # Sample Tasks
    print("  Creating sample tasks...")
    tasks = [
        {
            "task_id": "task_001",
            "title": "Foundation Excavation",
            "description": "Excavate foundation area to proper depth",
            "status": "in_progress",
            "priority": "high",
            "due_date": datetime.now() + timedelta(days=5),
            "assigned_to": "Excavation Team",
            "progress": 60.0,
            "project_id": "project_001"
        },
        {
            "task_id": "task_002",
            "title": "Electrical Rough-in",
            "description": "Install electrical wiring and outlets",
            "status": "pending",
            "priority": "medium",
            "due_date": datetime.now() + timedelta(days=30),
            "assigned_to": "Electrical Team",
            "progress": 0.0,
            "project_id": "project_001"
        },
        {
            "task_id": "task_003",
            "title": "Material Delivery",
            "description": "Receive and organize construction materials",
            "status": "pending",
            "priority": "medium",
            "due_date": datetime.now() + timedelta(days=2),
            "assigned_to": "Logistics Team",
            "progress": 0.0,
            "project_id": "project_001"
        }
    ]
    
    for task_data in tasks:
        try:
            db.create_task(task_data)
            print(f"    ✓ Created task: {task_data['title']}")
        except Exception as e:
            print(f"    ✗ Error creating task {task_data['title']}: {str(e)}")
    
    # Sample Projects
    print("  Creating sample projects...")
    projects = [
        {
            "project_id": "project_001",
            "name": "Grand Lake Residence",
            "status": "in_progress",
            "start_date": datetime.now() - timedelta(days=30),
            "end_date": datetime.now() + timedelta(days=180),
            "budget": 500000.0,
            "progress": 25.0,
            "description": "New residential construction project"
        },
        {
            "project_id": "project_002",
            "name": "Office Building Renovation",
            "status": "planning",
            "start_date": datetime.now() + timedelta(days=30),
            "end_date": datetime.now() + timedelta(days=120),
            "budget": 250000.0,
            "progress": 5.0,
            "description": "Commercial office space renovation"
        }
    ]
    
    for project_data in projects:
        try:
            db.create_project(project_data)
            print(f"    ✓ Created project: {project_data['name']}")
        except Exception as e:
            print(f"    ✗ Error creating project {project_data['name']}: {str(e)}")
    
    # Sample Contractors
    print("  Creating sample contractors...")
    contractors = [
        {
            "contractor_id": "contractor_001",
            "name": "Premier Construction LLC",
            "specialty": "General Contractor",
            "license_number": "NJ123456789",
            "rating": 4.7,
            "phone": "(973) 555-0123",
            "email": "info@premierconstruction.com",
            "address": "123 Main St, Newark, NJ 07102",
            "years_experience": 15,
            "insurance_status": "Current",
            "bonded": True
        },
        {
            "contractor_id": "contractor_002",
            "name": "Elite Builders Inc",
            "specialty": "General Contractor",
            "license_number": "NJ987654321",
            "rating": 4.9,
            "phone": "(201) 555-0456",
            "email": "contact@elitebuilders.com",
            "address": "456 Oak Ave, Jersey City, NJ 07302",
            "years_experience": 22,
            "insurance_status": "Current",
            "bonded": True
        }
    ]
    
    for contractor_data in contractors:
        try:
            db.create_contractor(contractor_data)
            print(f"    ✓ Created contractor: {contractor_data['name']}")
        except Exception as e:
            print(f"    ✗ Error creating contractor {contractor_data['name']}: {str(e)}")
    
    # Sample Permits
    print("  Creating sample permits...")
    permits = [
        {
            "permit_id": "permit_001",
            "permit_type": "Building Permit",
            "status": "approved",
            "township": "Newark",
            "submitted_date": datetime.now() - timedelta(days=45),
            "expires_date": datetime.now() + timedelta(days=335),
            "applicant_name": "John Smith",
            "project_address": "123 Grand Lake Dr, Newark, NJ"
        },
        {
            "permit_id": "permit_002",
            "permit_type": "Electrical Permit",
            "status": "pending",
            "township": "Newark",
            "submitted_date": datetime.now() - timedelta(days=5),
            "expires_date": None,
            "applicant_name": "John Smith",
            "project_address": "123 Grand Lake Dr, Newark, NJ"
        }
    ]
    
    for permit_data in permits:
        try:
            db.create_permit(permit_data)
            print(f"    ✓ Created permit: {permit_data['permit_type']}")
        except Exception as e:
            print(f"    ✗ Error creating permit {permit_data['permit_type']}: {str(e)}")
    
    print("\n✅ Sample data population complete!")
    print("\nYou can now use real data in your agents.")
    print("The Task Agent, Project Agent, and other agents will use this data.")

if __name__ == "__main__":
    populate_sample_data()

