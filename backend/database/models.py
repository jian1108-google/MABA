from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./maba.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Database Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    picture = Column(String, nullable=True)
    google_id = Column(String, unique=True, index=True, nullable=True)
    password_hash = Column(String, nullable=True)  # For email/password auth
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
class Permit(Base):
    __tablename__ = "permits"
    
    id = Column(Integer, primary_key=True, index=True)
    permit_id = Column(String, unique=True, index=True)
    permit_type = Column(String)
    status = Column(String)
    township = Column(String)
    submitted_date = Column(DateTime)
    expires_date = Column(DateTime)
    applicant_name = Column(String)
    project_address = Column(String)

class Contractor(Base):
    __tablename__ = "contractors"
    
    id = Column(Integer, primary_key=True, index=True)
    contractor_id = Column(String, unique=True, index=True)
    name = Column(String)
    specialty = Column(String)
    license_number = Column(String)
    rating = Column(Float)
    phone = Column(String)
    email = Column(String)
    address = Column(String)
    years_experience = Column(Integer)
    insurance_status = Column(String)
    bonded = Column(Boolean)

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(String, unique=True, index=True)
    name = Column(String)
    status = Column(String)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    budget = Column(Float)
    progress = Column(Float)
    description = Column(Text)

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, unique=True, index=True)
    title = Column(String)
    description = Column(Text)
    status = Column(String)
    priority = Column(String)
    due_date = Column(DateTime)
    assigned_to = Column(String)
    progress = Column(Float)
    project_id = Column(String)

class Bid(Base):
    __tablename__ = "bids"
    
    id = Column(Integer, primary_key=True, index=True)
    bid_id = Column(String, unique=True, index=True)
    contractor_id = Column(String)
    project_id = Column(String)
    amount = Column(Float)
    status = Column(String)
    submitted_date = Column(DateTime)
    notes = Column(Text)

class GanttTask(Base):
    __tablename__ = "gantt_tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, unique=True, index=True)
    name = Column(String)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    progress = Column(Float)
    dependencies = Column(String)
    project_id = Column(String)

class Resource(Base):
    __tablename__ = "resources"
    
    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(String, unique=True, index=True)
    name = Column(String)
    type = Column(String)
    availability = Column(String)
    cost_per_hour = Column(Float)
    skills = Column(String)

class DailyTask(Base):
    __tablename__ = "daily_tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, unique=True, index=True)
    title = Column(String)
    description = Column(Text)
    status = Column(String)
    priority = Column(String)
    due_date = Column(DateTime)
    assigned_to = Column(String)
    progress = Column(Float)
    date = Column(DateTime)

# Database functions
def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

def create_default_user_if_needed():
    """Create default user account if it doesn't exist"""
    try:
        # Use bcrypt directly to avoid passlib compatibility issues
        import bcrypt
        
        db = SessionLocal()
        try:
            default_email = "admin@maba.test"
            # Check if user exists
            existing_user = db.query(User).filter(User.email == default_email).first()
            if not existing_user:
                # Create default user directly using bcrypt
                password = "password".encode('utf-8')
                salt = bcrypt.gensalt()
                password_hash = bcrypt.hashpw(password, salt).decode('utf-8')
                
                default_user = User(
                    email=default_email,
                    name="Admin User",
                    password_hash=password_hash,
                    is_active=True,
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow()
                )
                db.add(default_user)
                db.commit()
                print("✅ Default user created: admin@maba.test / password")
        except Exception as e:
            db.rollback()
            # Log error but don't fail startup
            import logging
            logging.getLogger(__name__).warning(f"Could not create default user: {e}")
            pass
        finally:
            db.close()
    except ImportError:
        # Dependencies not available yet, skip default user creation
        pass

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()






