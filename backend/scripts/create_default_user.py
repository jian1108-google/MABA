"""
Script to create a default user account for testing
Run this to create a test account: admin@maba.test / password
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database.models import SessionLocal, User
from services.auth_service import get_user_by_email
import bcrypt

def create_default_user():
    """Create default user account if it doesn't exist"""
    db = SessionLocal()
    
    try:
        # Check if default user already exists
        default_email = "admin@maba.test"
        existing_user = get_user_by_email(db, default_email)
        
        if existing_user:
            print(f"✅ Default user already exists: {default_email}")
            print(f"   Name: {existing_user.name}")
            print(f"   Email: {existing_user.email}")
            return existing_user
        
        # Create default user
        print("📝 Creating default user account...")
        # Use bcrypt directly to avoid passlib compatibility issues
        password = "password".encode('utf-8')
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password, salt).decode('utf-8')
        
        user = User(
            email=default_email,
            name="Admin User",
            password_hash=password_hash,
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        print("✅ Default user created successfully!")
        print(f"   Email: {user.email}")
        print(f"   Name: {user.name}")
        print(f"   Password: password")
        print("\n🔐 Login Credentials:")
        print("   Email: admin@maba.test")
        print("   Password: password")
        
        return user
        
    except Exception as e:
        print(f"❌ Error creating default user: {e}")
        db.rollback()
        return None
    finally:
        db.close()

if __name__ == "__main__":
    create_default_user()

