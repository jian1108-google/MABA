# MABA Agents Overview

This document provides a comprehensive overview of all agents in the MABA (Multi-Agent Builder App) system.

## Architecture

All agents inherit from `BaseAgent` which provides:
- Standardized response format
- Status tracking
- Request validation
- Logging capabilities
- Uptime tracking

---

## 1. 📋 Regulatory Agent (`regulatory_agent.py`)

**Purpose:** Handles all regulatory compliance, permit management, and township integration.

### Capabilities:
- ✅ Permit management
- ✅ Compliance tracking
- ✅ Document validation
- ✅ Township integration
- ✅ Document request
- ✅ Permit application submission
- ✅ Inspection scheduling

### Key Functions:

#### `get_permits()`
- Returns all active permits for a project
- Includes permit status, township, and expiration dates

#### `get_compliance_status()`
- Checks overall regulatory compliance
- Returns permit counts (approved, pending, expired)
- Shows inspection status and violation count

#### `request_township_documents(data)`
- Requests required documents from township API
- Supports Newark and Jersey City
- Returns document requirements and templates

#### `submit_permit_application(data)`
- Submits permit applications to township
- Handles document uploads
- Returns tracking number and review time

#### `schedule_inspection(data)`
- Schedules inspections with township
- Returns inspection ID, date, and inspector contact

#### `get_township_requirements(data)`
- Gets township-specific requirements
- Returns required documents, permit types, and fees

#### `check_permit_status(data)`
- Checks permit status with township
- Returns current status, last update, and next action

### Supported Townships:
- **Newark** - Building, electrical, plumbing, HVAC permits
- **Jersey City** - Additional environmental permits

---

## 2. 👷 Contractor Intelligence Agent (`contractor_intelligence_agent.py`)

**Purpose:** Provides intelligent contractor search, analysis, and AI-powered recommendations.

### Capabilities:
- ✅ Contractor search
- ✅ License verification
- ✅ Review analysis (AI-powered)
- ✅ AI ranking and scoring
- ✅ NJ database integration

### Key Functions:

#### `search_contractors(data)`
- Searches NJ licensed contractor database
- Filters by state, contractor type, location, radius
- Returns contractor details with ratings and reviews

#### `get_top_contractors(data)`
- Gets top-ranked contractors by category
- Returns AI scores and analysis
- Includes rankings and recommendations

#### `analyze_contractor(data)`
- Performs AI analysis of contractor
- Calculates quality, reliability, and value scores
- Identifies strengths and improvement areas
- Provides recommendation

#### `analyze_reviews(data)`
- Analyzes contractor reviews using AI
- Performs sentiment analysis (positive/neutral/negative)
- Identifies key themes (quality, timeliness, communication)
- Provides AI insights and risk indicators

#### `verify_license(data)`
- Verifies contractor license with NJ state database
- Returns license status, expiration, insurance, bond status
- Checks for violations and complaints

#### `get_nj_database_info()`
- Returns information about NJ contractor database
- Shows total contractors, active licenses, search capabilities

#### `rank_contractors(data)`
- Ranks contractors based on AI analysis
- Uses quality, reliability, and value scores
- Provides recommendations

### AI Features:
- **Sentiment Analysis**: Analyzes positive/negative keywords in reviews
- **Risk Assessment**: Identifies high-risk indicators
- **Quality Scoring**: Calculates quality indicators
- **Recommendations**: AI-powered contractor recommendations

---

## 3. 🏗️ Material Intelligence Agent (`material_intelligence_agent.py`)

**Purpose:** Provides intelligent material search, price comparison, and supplier analysis.

### Capabilities:
- ✅ Material search
- ✅ Supplier analysis
- ✅ Price comparison
- ✅ Quality assessment
- ✅ AI ranking

### Key Functions:

#### `search_materials(data)`
- Searches materials by category and keywords
- Filters by location and budget range
- Returns material details, prices, and specifications

#### `get_recommendations(data)`
- Gets AI-powered material recommendations
- Suggests materials by category (foundation, framing, MEP, finishing)
- Provides budget breakdown
- Includes reasoning for recommendations

#### `get_suppliers()`
- Returns all supported suppliers
- Includes Home Depot, Lowe's, Menards
- Shows supplier locations, ratings, and capabilities

#### `compare_prices(data)`
- Compares prices across multiple suppliers
- Shows price, delivery cost, availability
- Includes customer ratings

#### `optimize_costs(data)`
- Optimizes material costs
- Identifies savings opportunities
- Recommends alternative suppliers
- Calculates total potential savings

#### `analyze_quality(data)`
- Analyzes material quality
- Provides durability and value ratings
- Returns analysis summary and recommendations

### Supported Suppliers:
1. **The Home Depot** - Newark, Jersey City, Paterson
2. **Lowe's** - Newark, Union, Clifton
3. **Menards** - Paramus, Wayne

---

## 4. ❓ Construction Help Agent (`construction_help_agent.py`)

**Purpose:** Provides AI-powered Q&A, image analysis, and expert matching.

### Capabilities:
- ✅ Question answering (AI-powered)
- ✅ Image analysis
- ✅ Expert matching
- ✅ Community support
- ✅ Troubleshooting

### Key Functions:

#### `ask_question(data)`
- Processes construction questions
- Generates AI responses with steps
- Includes safety notes and tools needed
- Provides expert recommendations

#### `ask_question_with_images(data)`
- Handles questions with image uploads
- Analyzes construction images
- Provides contextualized responses
- Identifies issues and recommendations

#### `get_recent_questions()`
- Returns recent questions and answers
- Shows question previews
- Includes category and status

#### `find_experts(data)`
- Finds experts for questions
- Searches by expert type, location, distance
- Returns expert details and availability

#### `get_expert_network()`
- Returns expert network information
- Shows available experts by category
- Includes ratings and response times

#### `analyze_image(data)`
- Analyzes construction images
- Detects elements (foundation, rebar, equipment)
- Identifies issues and provides recommendations
- Returns confidence scores

### Expert Network Categories:
1. **Builders** - Residential construction experts
2. **Contractors** - Specialized contractors (electrical, plumbing, HVAC)

### AI Response Categories:
- **Electrical** - Outlet installation, wiring, codes
- **Foundation** - Excavation, footings, waterproofing
- **General** - Step-by-step guidance for construction tasks

---

## 5. 📚 Construction Guidance Agent (`construction_guidance_agent.py`)

**Purpose:** Provides step-by-step construction guidance, material calculators, and safety protocols.

### Capabilities:
- ✅ Construction phases
- ✅ Step-by-step instructions
- ✅ Material calculations
- ✅ Tool recommendations
- ✅ Safety protocols

### Key Functions:

#### `get_construction_phases(data)`
- Returns construction phases for project type
- Adjusts duration based on house size
- Includes steps, tools, materials, safety notes

#### `get_phase_details(data)`
- Gets detailed information for specific phase
- Returns all phase information including steps

#### `calculate_materials(data)`
- Calculates materials needed for construction
- Supports concrete, lumber, insulation
- Returns quantity, cost estimates

#### `get_tool_recommendations(data)`
- Provides tool recommendations by skill level
- Includes essential and recommended tools
- Shows budget ranges for beginner/intermediate/advanced

#### `get_safety_protocols(data)`
- Returns safety protocols for construction phases
- Includes general, foundation, and framing protocols
- Provides emergency contacts

#### `get_custom_plan(data)`
- Generates custom construction plan
- Adjusts for house size, budget, skill level, timeline
- Includes recommendations for hiring, permits, inspections

### Construction Phases Supported:
1. **Foundation** - Site prep, excavation, footings, foundation walls
2. **Framing** - Floor framing, wall framing, roof framing, sheathing

### Tool Recommendations by Skill Level:
- **Beginner**: Hammer, screwdriver, level, tape measure ($200-500)
- **Intermediate**: Circular saw, drill, nail gun, router ($500-1500)
- **Advanced**: Table saw, miter saw, planer, jointer ($1500-5000)

---

## 6. 📊 Dashboard Agent (via `dashboard.py` route)

**Purpose:** Provides comprehensive project overview, timeline management, and analytics.

### Capabilities:
- ✅ Project overview
- ✅ Timeline management
- ✅ Budget tracking
- ✅ Risk assessment
- ✅ Resource allocation

### Key Endpoints:

#### `GET /api/dashboard/overview`
- Returns project overview data
- Shows total projects, active projects, completed projects
- Includes budget information (total, spent, remaining)
- Shows upcoming deadlines and overdue tasks

#### `GET /api/dashboard/project-timeline`
- Returns project timeline with phases
- Shows start/end dates for each phase
- Includes status (completed, in_progress, pending)

#### `GET /api/dashboard/risk-assessment`
- Returns risk assessment data
- Shows high, medium, low risk counts
- Lists risk items with type, level, and impact

#### `GET /api/dashboard/budget-summary`
- Returns budget summary
- Shows total, allocated, spent, remaining
- Includes budget by category (materials, labor, equipment, permits)

---

## Additional Agents

### 7. 📁 Project Agent (`project_agent.py`)

**Purpose:** Handles project division and management.

**Capabilities:**
- Project breakdown
- Task division
- Resource allocation
- Timeline management

**Key Functions:**
- `get_projects()` - Returns all projects
- `create_project()` - Creates new project
- `breakdown_project()` - Breaks down project into tasks
- `get_timeline()` - Gets project timeline

---

### 8. 👷 Contractor Agent (`contractor_agent.py`)

**Purpose:** Manages contractors and bids.

**Capabilities:**
- Bid management
- Contractor coordination
- Project scheduling
- Quality assurance

**Key Functions:**
- `get_contractors()` - Returns all contractors
- `get_bids()` - Returns all bids
- `submit_bid()` - Submits new bid
- `evaluate_bids()` - Evaluates submitted bids

---

### 9. 📋 Task Agent (`task_agent.py`)

**Purpose:** Handles daily task tracking.

**Capabilities:**
- Task management
- Progress tracking
- Deadline monitoring
- Resource scheduling

**Key Functions:**
- `get_tasks()` - Returns all tasks
- `create_task()` - Creates new task
- `update_task()` - Updates task status/progress
- `get_daily_tasks()` - Gets tasks for specific day

---

## Agent Interactions

### Typical Workflow:
1. **Project Agent** breaks down project into phases
2. **Task Agent** creates tasks for each phase
3. **Contractor Intelligence Agent** finds and analyzes contractors
4. **Material Intelligence Agent** searches and compares materials
5. **Construction Guidance Agent** provides step-by-step instructions
6. **Regulatory Agent** manages permits and compliance
7. **Construction Help Agent** answers questions and finds experts
8. **Dashboard Agent** aggregates all data for overview

### Data Flow:
```
User Request → API Route → Agent → Process Request → Return Data
                                          ↓
                                    Base Agent (Response Formatting)
```

---

## Response Format

All agents return standardized responses:

```json
{
  "success": true,
  "data": {},
  "message": "",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

## Status Monitoring

Each agent tracks:
- **Agent Type**: Class name
- **Status**: Current status (initialized, active, error)
- **Capabilities**: List of agent capabilities
- **Created At**: Initialization timestamp
- **Uptime**: Time since initialization

### Get Agent Status:
```
GET /api/{agent}/status
```

---

## Summary

| Agent | Primary Function | Key Capability |
|-------|----------------|----------------|
| Regulatory | Permit & compliance management | Township integration |
| Contractor Intelligence | Contractor search & analysis | AI-powered analysis |
| Material Intelligence | Material search & pricing | Multi-supplier comparison |
| Construction Help | Q&A & expert matching | Image analysis |
| Construction Guidance | Step-by-step guidance | Material calculations |
| Dashboard | Project overview & analytics | Risk assessment |
| Project | Project division & management | Timeline management |
| Contractor | Contractor & bid management | Bid evaluation |
| Task | Task tracking & monitoring | Progress tracking |

---

*Last Updated: 2024-01-15*

