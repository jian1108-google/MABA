#!/usr/bin/env python3
"""
Multi-Agent Builder App (MABA) Backend Startup Script
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)

def setup_environment():
    """Setup environment variables"""
    env_file = Path(".env")
    env_example = Path("env.example")
    
    if not env_file.exists() and env_example.exists():
        print("📝 Creating .env file from template...")
        with open(env_example, 'r') as src, open(env_file, 'w') as dst:
            dst.write(src.read())
        print("✅ Environment file created")
    elif not env_file.exists():
        print("⚠️  No .env file found. Please create one based on env.example")

def initialize_database():
    """Initialize database tables"""
    print("🗄️  Initializing database...")
    try:
        from database.models import create_tables, create_default_user_if_needed
        create_tables()
        create_default_user_if_needed()
        print("✅ Database initialized successfully")
        
        # Show default user credentials
        print("🔐 Default test account available:")
        print("   Email: admin@maba.test")
        print("   Password: password")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        sys.exit(1)

def start_server():
    """Start the FastAPI server"""
    import socket
    # Get local IP address for network access
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        local_ip = "localhost"
    
    print("🚀 Starting MABA Backend Server...")
    print("📡 API will be available at: http://localhost:8001")
    if local_ip != "localhost":
        print(f"📡 Network access: http://{local_ip}:8001")
        print(f"   (Use this IP on mobile devices on the same network)")
    print("📚 API Documentation: http://localhost:8001/docs")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8001", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Server failed to start: {e}")
        sys.exit(1)

def main():
    """Main startup function"""
    print("🏗️  Multi-Agent Builder App (MABA) Backend")
    print("=" * 50)
    
    # Change to backend directory
    backend_dir = Path(__file__).parent
    os.chdir(backend_dir)
    
    # Run startup checks
    check_python_version()
    install_dependencies()
    setup_environment()
    initialize_database()
    
    # Start the server
    start_server()

if __name__ == "__main__":
    main()






