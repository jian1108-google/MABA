from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import agents
from agents.regulatory_agent import RegulatoryAgent
from agents.contractor_agent import ContractorAgent
from agents.project_agent import ProjectAgent
from agents.task_agent import TaskAgent
from agents.construction_guidance_agent import ConstructionGuidanceAgent
from agents.contractor_intelligence_agent import ContractorIntelligenceAgent
from agents.material_intelligence_agent import MaterialIntelligenceAgent
from agents.construction_help_agent import ConstructionHelpAgent

# Import API routers
from api.routes import regulatory, contractors, projects, tasks, dashboard, construction_guidance, contractor_intelligence, material_intelligence, construction_help, auth

# Global agent instances
regulatory_agent = None
contractor_agent = None
project_agent = None
task_agent = None
construction_guidance_agent = None
contractor_intelligence_agent = None
material_intelligence_agent = None
construction_help_agent = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize agents on startup"""
    global regulatory_agent, contractor_agent, project_agent, task_agent, construction_guidance_agent, contractor_intelligence_agent, material_intelligence_agent, construction_help_agent
    
    # Initialize database service if available
    database_service = None
    try:
        from services.database_service import DatabaseService
        database_service = DatabaseService()
        print("✅ Database service initialized")
    except Exception as e:
        print(f"⚠️ Database service not available: {str(e)}")
    
    # Initialize all agents
    regulatory_agent = RegulatoryAgent()
    contractor_agent = ContractorAgent()
    project_agent = ProjectAgent()
    task_agent = TaskAgent()
    construction_guidance_agent = ConstructionGuidanceAgent()
    contractor_intelligence_agent = ContractorIntelligenceAgent(database_service=database_service)
    material_intelligence_agent = MaterialIntelligenceAgent()
    construction_help_agent = ConstructionHelpAgent()
    
    # Inject agent instances into route modules
    regulatory.regulatory_agent = regulatory_agent
    contractors.contractor_agent = contractor_agent
    projects.project_agent = project_agent
    tasks.task_agent = task_agent
    construction_guidance.construction_guidance_agent = construction_guidance_agent
    contractor_intelligence.contractor_intelligence_agent = contractor_intelligence_agent
    material_intelligence.material_intelligence_agent = material_intelligence_agent
    construction_help.construction_help_agent = construction_help_agent
    dashboard.regulatory_agent = regulatory_agent
    dashboard.contractor_agent = contractor_agent
    dashboard.project_agent = project_agent
    dashboard.task_agent = task_agent
    
    print("🚀 All agents initialized successfully!")
    yield
    
    # Cleanup on shutdown
    print("🛑 Shutting down agents...")

# Create FastAPI app
app = FastAPI(
    title="Multi-Agent Builder App (MABA)",
    description="Backend API for construction project management with specialized agents",
    version="0.1.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(regulatory.router, prefix="/api/regulatory", tags=["regulatory"])
app.include_router(contractors.router, prefix="/api/contractors", tags=["contractors"])
app.include_router(projects.router, prefix="/api/projects", tags=["projects"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(construction_guidance.router, prefix="/api/construction", tags=["construction-guidance"])
app.include_router(contractor_intelligence.router, prefix="/api/contractor-intelligence", tags=["contractor-intelligence"])
app.include_router(material_intelligence.router, prefix="/api/material-intelligence", tags=["material-intelligence"])
app.include_router(construction_help.router, prefix="/api/construction-help", tags=["construction-help"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["dashboard"])

@app.get("/")
async def root():
    return {
        "message": "Multi-Agent Builder App (MABA) API",
        "version": "1.0.0",
        "agents": ["regulatory", "contractors", "projects", "tasks", "construction-guidance", "contractor-intelligence", "material-intelligence", "construction-help"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "agents": "active"}

