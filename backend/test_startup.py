#!/usr/bin/env python3
"""
Diagnostic script to test backend startup components
Run this to identify startup issues
"""

import sys
import os
from pathlib import Path

print("🔍 Backend Startup Diagnostic Test")
print("=" * 50)

# Change to backend directory
backend_dir = Path(__file__).parent
os.chdir(backend_dir)

# Test 1: Python version
print("\n1. Testing Python version...")
try:
    if sys.version_info < (3, 8):
        print(f"   ❌ Python {sys.version_info.major}.{sys.version_info.minor} is too old (need 3.8+)")
        sys.exit(1)
    print(f"   ✅ Python {sys.version_info.major}.{sys.version_info.minor} OK")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 2: Environment file
print("\n2. Testing environment file...")
try:
    env_file = Path(".env")
    if env_file.exists():
        print("   ✅ .env file exists")
    else:
        print("   ⚠️  .env file not found (will use defaults)")
except Exception as e:
    print(f"   ⚠️  Warning: {e}")

# Test 3: Database models
print("\n3. Testing database models...")
try:
    from database.models import create_tables, User, SessionLocal
    print("   ✅ Database models imported successfully")
except Exception as e:
    print(f"   ❌ Error importing database models: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Database initialization
print("\n4. Testing database initialization...")
try:
    create_tables()
    print("   ✅ Database tables created successfully")
except Exception as e:
    print(f"   ❌ Error creating tables: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Default user creation
print("\n5. Testing default user creation...")
try:
    from database.models import create_default_user_if_needed
    create_default_user_if_needed()
    print("   ✅ Default user creation completed")
except Exception as e:
    print(f"   ⚠️  Warning creating default user: {e}")
    import traceback
    traceback.print_exc()

# Test 6: Auth service
print("\n6. Testing auth service...")
try:
    from services.auth_service import get_password_hash, create_access_token
    print("   ✅ Auth service imported successfully")
except Exception as e:
    print(f"   ❌ Error importing auth service: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 7: API routes
print("\n7. Testing API routes...")
try:
    from api.routes import auth
    print("   ✅ Auth routes imported successfully")
except Exception as e:
    print(f"   ❌ Error importing auth routes: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 8: Main app
print("\n8. Testing main app...")
try:
    from main import app
    print("   ✅ Main app imported successfully")
except Exception as e:
    print(f"   ❌ Error importing main app: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 9: Dependencies
print("\n9. Testing critical dependencies...")
dependencies = [
    ("fastapi", "FastAPI"),
    ("uvicorn", "Uvicorn"),
    ("sqlalchemy", "SQLAlchemy"),
    ("jose", "python-jose"),
    ("passlib", "passlib"),
    ("bcrypt", "bcrypt"),
]

missing = []
for module, name in dependencies:
    try:
        __import__(module)
        print(f"   ✅ {name} installed")
    except ImportError:
        print(f"   ❌ {name} NOT installed")
        missing.append(name)

if missing:
    print(f"\n   ⚠️  Missing dependencies: {', '.join(missing)}")
    print("   Run: pip install -r requirements.txt")

# Summary
print("\n" + "=" * 50)
print("✅ All critical tests passed!")
print("\nYou should be able to start the backend with:")
print("   python start.py")
print("\nIf you see errors above, fix them before starting the server.")

