# 🏗️ MABA - Multi-Agent Builder App

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.120.0-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-production%20ready-brightgreen.svg)]()

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Installation](#installation)
- [Testing](#testing)
- [API Documentation](#api-documentation)
- [Agents Guide](#agents-guide)
- [Configuration](#configuration)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [Troubleshooting](#troubleshooting)
- [Support](#support)

## 🌟 Overview

**MABA (Multi-Agent Builder App)** is a comprehensive construction project management platform powered by multiple specialized AI agents. It provides intelligent assistance for regulatory compliance, contractor management, material sourcing, construction guidance, and expert support throughout the entire construction lifecycle.

### **Why MABA?**

- **🤖 AI-Powered Intelligence** - Multiple specialized agents for different construction needs
- **🏛️ Regulatory Compliance** - Automated township integration and permit management
- **👷 Contractor Intelligence** - AI-powered contractor analysis and ranking
- **🏗️ Material Intelligence** - Smart material sourcing and price optimization
- **📚 Construction Guidance** - Step-by-step instructions for DIY builders
- **❓ Expert Support** - AI Q&A with image analysis and expert matching
- **📊 Comprehensive Dashboard** - Real-time project monitoring and analytics

## 🚀 Features

### **6 Specialized AI Agents:**

#### **1. 📋 Regulatory Agent**
- **Township Integration** - Connect with local government systems
- **Permit Management** - Submit, track, and manage permits
- **Document Requests** - Automated document collection
- **Compliance Tracking** - Monitor regulatory compliance
- **Inspection Scheduling** - Schedule and track inspections

#### **2. 👷 Contractor Intelligence Agent**
- **NJ Database Search** - Search licensed contractors in New Jersey
- **AI Analysis** - Intelligent contractor evaluation and scoring
- **Review Analysis** - AI-powered review sentiment analysis
- **License Verification** - Real-time license status checking
- **Top Contractor Rankings** - AI-ranked contractor recommendations

#### **3. 🏗️ Material Intelligence Agent**
- **Multi-Supplier Search** - Search across Home Depot, Lowe's, Menards
- **Price Comparison** - Real-time price comparison and optimization
- **Quality Assessment** - AI-powered material quality analysis
- **Supplier Analysis** - Comprehensive supplier evaluation
- **Cost Optimization** - Smart cost-saving recommendations

#### **4. ❓ Construction Help Agent**
- **AI Q&A** - Intelligent construction question answering
- **Image Analysis** - Upload photos for problem diagnosis
- **Expert Matching** - Connect with experienced builders and contractors
- **Community Support** - Access to construction community
- **Troubleshooting** - Step-by-step problem resolution

#### **5. 📚 Construction Guidance Agent**
- **Phase-by-Phase Instructions** - Detailed construction phases
- **Material Calculators** - Calculate materials needed for projects
- **Tool Recommendations** - Get tool suggestions based on skill level
- **Safety Protocols** - Comprehensive safety guidelines
- **Custom Plans** - Personalized construction plans

#### **6. 📊 Dashboard Agent**
- **Project Overview** - Real-time project status and metrics
- **Timeline Management** - Gantt charts and project scheduling
- **Budget Tracking** - Financial monitoring and cost analysis
- **Risk Assessment** - Identify and mitigate project risks
- **Resource Allocation** - Optimize resource utilization

### **Key Capabilities:**

✅ **Regulatory Compliance** - Automated township integration, permit management, compliance tracking
✅ **Contractor Intelligence** - NJ contractor database search, AI analysis, license verification
✅ **Material Intelligence** - Multi-supplier search, price comparison, quality assessment
✅ **Construction Guidance** - Phase-by-phase instructions, material calculators, safety protocols
✅ **AI-Powered Q&A** - Image analysis, expert recommendations, troubleshooting
✅ **Comprehensive Dashboard** - Project overview, timeline, budget, risk assessment
✅ **Web-Based GUI** - Beautiful, responsive interface for all functionality
✅ **RESTful API** - Complete API for integration with other systems

## 🏗️ Architecture

### **System Architecture:**

```
┌─────────────────────────────────────────────────────────────┐
│                    MABA Frontend (GUI)                      │
│                   maba-gui.html                             │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP/HTTPS
┌─────────────────────▼───────────────────────────────────────┐
│                 FastAPI Backend                             │
│                   main.py                                   │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                Multi-Agent System                           │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ Regulatory  │ │ Contractor  │ │ Material    │          │
│  │ Agent       │ │ Intelligence│ │ Intelligence│          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ Construction│ │ Construction│ │ Dashboard   │          │
│  │ Help Agent  │ │ Guidance    │ │ Agent       │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                External Integrations                        │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ Township    │ │ NJ Contractor│ │ Material    │          │
│  │ APIs        │ │ Database     │ │ Suppliers   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

### **Backend Structure:**
```
backend/
├── main.py                          # FastAPI application entry point
├── start.py                          # Startup script with dependency management
├── requirements.txt                  # Python dependencies (Python 3.13 compatible)
├── env.example                       # Environment configuration template
├── .env                             # Environment variables (auto-created)
├── maba.db                          # SQLite database (auto-created)
├── agents/                          # AI agent implementations
│   ├── __init__.py
│   ├── base_agent.py                # Base agent class with common functionality
│   ├── regulatory_agent.py          # Regulatory compliance agent
│   ├── contractor_intelligence_agent.py  # Contractor search and analysis
│   ├── material_intelligence_agent.py    # Material search and pricing
│   ├── construction_help_agent.py    # Q&A and expert matching
│   ├── construction_guidance_agent.py     # Step-by-step guidance
│   ├── contractor_agent.py          # Basic contractor management
│   ├── project_agent.py             # Project management
│   └── task_agent.py                # Task tracking
├── api/routes/                      # API route handlers
│   ├── __init__.py
│   ├── regulatory.py                # Regulatory API endpoints
│   ├── contractor_intelligence.py   # Contractor intelligence endpoints
│   ├── material_intelligence.py     # Material intelligence endpoints
│   ├── construction_help.py          # Construction help endpoints
│   ├── construction_guidance.py      # Construction guidance endpoints
│   ├── contractors.py               # Basic contractor endpoints
│   ├── projects.py                  # Project management endpoints
│   ├── tasks.py                     # Task management endpoints
│   └── dashboard.py                 # Dashboard endpoints
└── database/                        # Database models and configuration
    ├── __init__.py
    └── models.py                    # SQLAlchemy models
```

### **Frontend Structure:**
```
maba-gui.html                        # Complete web-based GUI (Simple HTML)
gui/                                 # React Frontend (Advanced)
├── components/                       # React components
│   ├── Dashboard.tsx                # Dashboard view
│   ├── Regulatory.tsx               # Regulatory view
│   ├── Contractors.tsx              # Contractors view
│   ├── Tasks.tsx                    # Tasks view
│   └── Sidebar.tsx                  # Navigation sidebar
├── services/                        # API services
│   └── api.ts                       # Backend API integration
├── types.ts                         # TypeScript type definitions
├── constants.tsx                    # Constants and mock data
├── App.tsx                          # Main application component
├── index.tsx                        # Application entry point
├── index.html                       # HTML template
├── vite.config.ts                   # Vite configuration
├── tsconfig.json                    # TypeScript configuration
├── package.json                     # Dependencies and scripts
├── start.js                         # Frontend startup script
├── README.md                        # Frontend documentation
└── TESTING_GUIDE.md                # Frontend testing guide
```

## 🚀 Quick Start

### **Prerequisites:**
- **Python 3.8+** (3.13 recommended for best compatibility)
- **pip** (Python package manager)
- **Modern web browser** (Chrome, Firefox, Safari, Edge)
- **Git** (for cloning the repository)

### **System Requirements:**
- **RAM:** 4GB minimum, 8GB recommended
- **Storage:** 1GB free space
- **Network:** Internet connection for external API integrations
- **OS:** Windows, macOS, or Linux

### **Installation:**

#### **1. Clone the Repository:**
```bash
git clone <repository-url>
cd maba
```

#### **2. Start the Backend:**
```bash
cd backend
python start.py
```

#### **3. Open the GUI:**

**Option A: Simple HTML GUI (Recommended for Testing):**
- Open `maba-gui.html` in your web browser
- Server should be running on `http://localhost:8001`

**Option B: React Frontend (Advanced):**
```bash
cd gui
npm install
npm run dev
```
- Frontend: http://localhost:3000
- Backend: http://localhost:8001

### **Expected Output:**
```
🏗️  Multi-Agent Builder App (MABA) Backend
==================================================
✅ Python 3.13 detected
📦 Installing dependencies...
Requirement already satisfied: fastapi in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (0.120.0)
Requirement already satisfied: uvicorn in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (0.38.0)
Requirement already satisfied: pydantic in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (2.12.3)
Requirement already satisfied: python-dotenv in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (1.1.1)
Requirement already satisfied: sqlalchemy in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (2.0.44)
Requirement already satisfied: httpx in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (0.28.1)
Requirement already satisfied: python-multipart in c:\users\owner\appdata\local\programs\python\python313\lib\site-packages (0.0.20)
✅ Dependencies installed successfully
📝 Creating .env file from template...
✅ Environment file created
🗄️  Initializing database...
✅ Database initialized successfully
🚀 Starting MABA Backend Server...
📡 API will be available at: http://localhost:8001
📚 API Documentation: http://localhost:8001/docs
🛑 Press Ctrl+C to stop the server
--------------------------------------------------
INFO:     Will watch for changes in these directories: ['C:\\Jian\\proj\\Cursor\\maba\\backend']
INFO:     Uvicorn running on http://0.0.0.0:8001 (Press CTRL+C to quit)
```

## 🧪 Testing

### **🚀 Quick Start Testing (5 Minutes)**

#### **Step 1: Start Backend**
```bash
cd backend
python start.py
```
**Expected:** Server starts on http://localhost:8001

#### **Step 2: Open GUI**
- Open `maba-gui.html` in your browser
- **Success:** Green "Server Online" indicator

#### **Step 3: Test Core Functionality**
- **Dashboard Tab** → Click "❤️ Health Check"
- **Contractors Tab** → Fill form and click "🔍 Search Contractors"
- **Materials Tab** → Fill form and click "🔍 Search Materials"

**✅ You're ready if all tabs work!**

---

### **Method 1: MABA Web GUI (Recommended)**

#### **Option A: Simple HTML GUI (`maba-gui.html`)**
The **MABA Web GUI** (`maba-gui.html`) is the primary testing interface:

#### **🎯 GUI Testing Steps:**

1. **Start Backend:**
   ```bash
   cd backend
   python start.py
   ```

2. **Open GUI:**
   - Open `maba-gui.html` in your browser
   - Check server status (should show "Online" with green indicator)

3. **Test Each Agent Tab:**

   **📊 Dashboard Tab:**
   - Click "❤️ Health Check" → Should show green success response
   - Click "🧪 Test All Agents" → Should test all agents
   - Click "📈 Load Dashboard Data" → Should load project data

   **👷 Contractors Tab:**
   - Fill in: State="New Jersey", Type="General Contractor", Location="Newark, NJ"
   - Click "🔍 Search Contractors" → Should return contractor list
   - Click "🏆 Get Top Contractors" → Should return top contractors
   - Click "🧠 AI Analysis" → Should analyze contractor

   **🏗️ Materials Tab:**
   - Fill in: Category="lumber", Keywords="2x4", Location="Newark, NJ"
   - Click "🔍 Search Materials" → Should return material list
   - Click "💰 Compare Prices" → Should compare prices
   - Click "🎯 Optimize Costs" → Should optimize costs

   **❓ Help & Q&A Tab:**
   - Fill in: Title="How to install outlet?", Description="Need help with electrical work"
   - Click "❓ Ask Question" → Should return AI answer
   - Click "📸 Ask with Images" → Should handle image uploads
   - Click "🔍 Find Experts" → Should find experts

   **📚 Construction Guidance Tab:**
   - Select: House Size="medium", Project Type="residential"
   - Click "📋 Get Phases" → Should return construction phases
   - Fill calculator: Length=20, Width=30, Depth=0.5
   - Click "🧮 Calculate Materials" → Should calculate materials

   **🏛️ Regulatory Tab:**
   - Fill in: Township="Newark", Project Type="residential", Address="123 Main St"
   - Click "📋 Get Requirements" → Should return township requirements
   - Click "📤 Submit Permit" → Should submit permit
   - Click "📅 Schedule Inspection" → Should schedule inspection

#### **🎨 GUI Features:**
- ✅ **Beautiful Interface** - Modern, responsive design
- ✅ **Easy Testing** - No curl commands or JSON syntax needed
- ✅ **File Upload Support** - Upload images for construction help
- ✅ **Real-time Status** - Server status and health monitoring
- ✅ **Form Validation** - Built-in validation and error handling
- ✅ **Interactive Testing** - Click buttons to test all functionality
- ✅ **Error Handling** - Clear error messages and success indicators

#### **Option B: React Frontend (`gui/`)**
The **React Frontend** provides a more advanced interface:

1. **Start Backend:**
   ```bash
   cd backend
   python start.py
   ```

2. **Start Frontend:**
   ```bash
   cd gui
   npm install
   npm run dev
   ```

3. **Open in Browser:**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8001

4. **Test React Components:**
   - **📊 Dashboard** - Project overview with Gantt charts
   - **🏛️ Regulatory** - Permit management interface
   - **👷 Contractors** - Contractor search and bid management
   - **📋 Tasks** - Daily task tracking
   - **📁 Projects** - Project management (coming soon)
   - **📈 Reports** - Analytics (coming soon)

#### **React Frontend Features:**
- ✅ **Modern React 19** - Latest React features
- ✅ **TypeScript** - Type-safe development
- ✅ **Tailwind CSS** - Professional styling
- ✅ **API Integration** - Full backend integration
- ✅ **Responsive Design** - Works on all devices
- ✅ **Dark Theme** - Professional construction look
- ✅ **Interactive Charts** - SVG charts and visualizations

---

### **Method 2: Interactive API Documentation**

#### **Swagger UI (Recommended):**
- **URL:** http://localhost:8001/docs
- **Features:** Interactive API testing, request/response examples
- **How to use:**
  1. Open in browser
  2. Click "Try it out" on any endpoint
  3. Fill in parameters
  4. Click "Execute"
  5. View response

#### **ReDoc (Alternative):**
- **URL:** http://localhost:8001/redoc
- **Features:** Clean documentation view
- **Best for:** Reading API documentation

---

### **Method 3: Command Line Testing**

#### **🔧 Prerequisites:**
- Backend running on http://localhost:8001
- `curl` installed (or use PowerShell/Postman)

#### **Basic Health Check:**
```bash
curl http://localhost:8001/health
```
**Expected Response:**
```json
{
  "status": "healthy",
  "agents": "active",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### **Test All Agent Endpoints:**

**📋 Regulatory Agent:**
```bash
# Get township requirements
curl "http://localhost:8001/api/regulatory/township/requirements?township_name=Newark&project_type=residential"

# Submit permit
curl -X POST "http://localhost:8001/api/regulatory/township/submit-permit" \
  -H "Content-Type: application/json" \
  -d '{
    "permit_id": "test_permit_001",
    "township_name": "Newark",
    "project_type": "residential",
    "applicant_info": {
      "name": "John Doe",
      "email": "john@example.com"
    }
  }'
```

**👷 Contractor Intelligence:**
```bash
# Search contractors
curl -X POST "http://localhost:8001/api/contractor-intelligence/search" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "New Jersey",
    "contractor_type": "General Contractor",
    "location": "Newark, NJ",
    "radius": 25
  }'

# AI analysis
curl -X POST "http://localhost:8001/api/contractor-intelligence/ai-analysis" \
  -H "Content-Type: application/json" \
  -d '{
    "contractor_id": "nj_gc_001"
  }'
```

**🏗️ Material Intelligence:**
```bash
# Search materials
curl -X POST "http://localhost:8001/api/material-intelligence/search" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "lumber",
    "keywords": ["2x4", "pressure treated"],
    "location": "Newark, NJ",
    "budget_range": {"min": 5, "max": 15}
  }'

# Compare prices
curl -X POST "http://localhost:8001/api/material-intelligence/compare-prices" \
  -H "Content-Type: application/json" \
  -d '{
    "material_ids": ["lumber_2x4_001", "concrete_mix_001"],
    "location": "Newark, NJ",
    "quantity": 10
  }'
```

**❓ Construction Help:**
```bash
# Ask question
curl -X POST "http://localhost:8001/api/construction-help/ask-question" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "title": "How to install electrical outlet?",
    "description": "I need to install a new electrical outlet in my kitchen.",
    "category": "electrical",
    "priority": "medium",
    "location": "Newark, NJ",
    "project_type": "residential"
  }'

# Find experts
curl -X POST "http://localhost:8001/api/construction-help/find-experts" \
  -H "Content-Type: application/json" \
  -d '{
    "question_id": "q_001",
    "expert_type": "contractor",
    "location": "Newark, NJ",
    "max_distance": 50
  }'
```

**📚 Construction Guidance:**
```bash
# Get construction phases
curl "http://localhost:8001/api/construction/phases?house_size=medium&project_type=residential"

# Calculate materials
curl -X POST "http://localhost:8001/api/construction/materials/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "material_type": "concrete",
    "dimensions": {
      "length": 20,
      "width": 30,
      "depth": 0.5
    }
  }'
```

**📊 Dashboard:**
```bash
# Get dashboard overview
curl "http://localhost:8001/api/dashboard/overview"

# Get project timeline
curl "http://localhost:8001/api/dashboard/project-timeline"

# Get risk assessment
curl "http://localhost:8001/api/dashboard/risk-assessment"
```

---

### **Method 4: Automated Testing Script**

Create `test_maba.py`:
```python
import requests
import json

API_BASE = "http://localhost:8001"

def test_health():
    response = requests.get(f"{API_BASE}/health")
    print(f"Health Check: {response.status_code}")
    return response.status_code == 200

def test_contractor_search():
    data = {
        "state": "New Jersey",
        "contractor_type": "General Contractor",
        "location": "Newark, NJ",
        "radius": 25
    }
    response = requests.post(f"{API_BASE}/api/contractor-intelligence/search", json=data)
    print(f"Contractor Search: {response.status_code}")
    return response.status_code == 200

def test_material_search():
    data = {
        "category": "lumber",
        "keywords": ["2x4"],
        "location": "Newark, NJ"
    }
    response = requests.post(f"{API_BASE}/api/material-intelligence/search", json=data)
    print(f"Material Search: {response.status_code}")
    return response.status_code == 200

def test_construction_help():
    data = {
        "user_id": "test_user",
        "title": "Test Question",
        "description": "This is a test question",
        "category": "general_construction",
        "priority": "low",
        "location": "Newark, NJ",
        "project_type": "residential"
    }
    response = requests.post(f"{API_BASE}/api/construction-help/ask-question", json=data)
    print(f"Construction Help: {response.status_code}")
    return response.status_code == 200

if __name__ == "__main__":
    print("🧪 Testing MABA API...")
    tests = [
        test_health,
        test_contractor_search,
        test_material_search,
        test_construction_help
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n✅ Tests passed: {passed}/{len(tests)}")
```

Run the test:
```bash
python test_maba.py
```

---

### **Method 5: Postman/Insomnia Testing**

#### **Postman Collection:**
1. Import the following collection:
```json
{
  "info": {
    "name": "MABA API Tests",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:8001/health",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8001",
          "path": ["health"]
        }
      }
    },
    {
      "name": "Contractor Search",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"state\": \"New Jersey\",\n  \"contractor_type\": \"General Contractor\",\n  \"location\": \"Newark, NJ\",\n  \"radius\": 25\n}"
        },
        "url": {
          "raw": "http://localhost:8001/api/contractor-intelligence/search",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8001",
          "path": ["api", "contractor-intelligence", "search"]
        }
      }
    }
  ]
}
```

2. Set environment variable: `base_url = http://localhost:8001`
3. Run collection tests

---

### **📋 Comprehensive Testing Checklist:**

#### **✅ Pre-Testing Setup:**
- [ ] Python 3.8+ installed
- [ ] Backend dependencies installed
- [ ] Server starts without errors
- [ ] Database initializes successfully
- [ ] All agents load correctly

#### **✅ Web GUI Testing:**
- [ ] MABA GUI opens successfully in browser
- [ ] Server status shows "Online" (green indicator)
- [ ] All 6 tabs load correctly
- [ ] Dashboard tab - health check works
- [ ] Contractors tab - search functionality works
- [ ] Materials tab - search and price comparison works
- [ ] Help & Q&A tab - question asking works
- [ ] Construction Guidance tab - phases and calculators work
- [ ] Regulatory tab - township integration works
- [ ] File uploads work (images for construction help)
- [ ] Form validation works properly
- [ ] All tabs switch correctly
- [ ] Responses display in proper format (success/error)
- [ ] No JavaScript errors in browser console

#### **✅ API Endpoint Testing:**
- [ ] Health check endpoint responds
- [ ] All regulatory endpoints work
- [ ] All contractor intelligence endpoints work
- [ ] All material intelligence endpoints work
- [ ] All construction help endpoints work
- [ ] All construction guidance endpoints work
- [ ] All dashboard endpoints work
- [ ] Error handling works properly
- [ ] File upload functionality works
- [ ] Database operations work correctly

#### **✅ Integration Testing:**
- [ ] External API integrations work (simulated)
- [ ] Database persistence works
- [ ] File upload and storage works
- [ ] Error responses are properly formatted
- [ ] CORS headers are set correctly
- [ ] Authentication works (if implemented)

#### **✅ Performance Testing:**
- [ ] Response times are acceptable (< 2 seconds)
- [ ] Memory usage is reasonable
- [ ] No memory leaks during extended use
- [ ] Concurrent requests handled properly
- [ ] Large file uploads work

#### **✅ Security Testing:**
- [ ] Input validation works
- [ ] SQL injection prevention works
- [ ] XSS prevention works
- [ ] File upload security works
- [ ] CORS configuration is secure

---

### **🎯 Success Indicators:**

You'll know everything is working if:

- ✅ **Server starts without errors**
- ✅ **GUI loads and shows "Server Online"**
- ✅ **All 6 agent tabs work correctly**
- ✅ **API endpoints return expected responses**
- ✅ **File uploads work through API**
- ✅ **No JavaScript errors in browser console**
- ✅ **Real-time status updates work**
- ✅ **Database operations work correctly**
- ✅ **External API integrations function**
- ✅ **Error handling works properly**
- ✅ **Performance is acceptable**

---

### **🐛 Testing Troubleshooting:**

#### **Common Testing Issues:**

**GUI Not Loading:**
- Check server is running: `curl http://localhost:8001/health`
- Check browser console for errors
- Try different browser or incognito mode
- Verify API_BASE_URL in maba-gui.html

**API Endpoints Not Responding:**
- Check server logs for errors
- Verify all agents initialized successfully
- Check database connection
- Restart server if needed

**File Upload Issues:**
- Check file size limits
- Verify multipart/form-data headers
- Check file permissions
- Test with smaller files first

**Database Issues:**
- Check database file exists: `ls backend/maba.db`
- Delete and recreate: `rm backend/maba.db && python start.py`
- Check database permissions

---

### **📊 Testing Results Template:**

```
MABA Testing Results
===================
Date: [DATE]
Tester: [NAME]
Environment: [OS/Python Version]

Backend Tests:
✅ Server Startup: PASS/FAIL
✅ Health Check: PASS/FAIL
✅ Database Init: PASS/FAIL
✅ Agent Loading: PASS/FAIL

GUI Tests:
✅ GUI Loading: PASS/FAIL
✅ Server Status: PASS/FAIL
✅ All Tabs: PASS/FAIL
✅ Form Validation: PASS/FAIL
✅ File Upload: PASS/FAIL

API Tests:
✅ Regulatory Agent: PASS/FAIL
✅ Contractor Intelligence: PASS/FAIL
✅ Material Intelligence: PASS/FAIL
✅ Construction Help: PASS/FAIL
✅ Construction Guidance: PASS/FAIL
✅ Dashboard: PASS/FAIL

Overall Result: PASS/FAIL
Notes: [Any issues or observations]
```

---

### **🚀 Next Steps After Testing:**

1. **If All Tests Pass:** You're ready to use MABA!
2. **If Tests Fail:** Check troubleshooting section above
3. **For Production:** Follow deployment guide
4. **For Development:** Start customizing agents
5. **For Integration:** Connect to real external APIs

## 📖 API Documentation

### **Core Endpoints:**

#### **System Information:**
- `GET /` - API information and version
- `GET /health` - Health check and agent status
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

### **Agent-Specific Endpoints:**

#### **📋 Regulatory Agent (`/api/regulatory/*`):**
- `GET /permits` - Get all permits
- `GET /compliance-status` - Get compliance status
- `POST /township/documents` - Request township documents
- `POST /township/submit-permit` - Submit permit application
- `POST /township/schedule-inspection` - Schedule inspection
- `GET /township/requirements` - Get township requirements
- `GET /township/permit-status` - Check permit status
- `GET /status` - Get agent status

#### **👷 Contractor Intelligence Agent (`/api/contractor-intelligence/*`):**
- `POST /search` - Search licensed contractors
- `POST /top-contractors` - Get top contractors by category
- `POST /ai-analysis` - AI contractor analysis
- `POST /analyze-reviews` - AI review analysis
- `POST /verify-license` - Verify contractor license
- `GET /nj-database-info` - Get NJ database information
- `GET /status` - Get agent status

#### **🏗️ Material Intelligence Agent (`/api/material-intelligence/*`):**
- `POST /search` - Search materials
- `POST /recommendations` - Get material recommendations
- `GET /suppliers` - Get all suppliers
- `POST /compare-prices` - Compare prices across suppliers
- `POST /optimize-costs` - Optimize material costs
- `GET /status` - Get agent status

#### **❓ Construction Help Agent (`/api/construction-help/*`):**
- `POST /ask-question` - Ask construction question
- `POST /ask-question-with-images` - Ask question with image uploads
- `GET /recent-questions` - Get recent questions
- `POST /find-experts` - Find experts for questions
- `GET /expert-network` - Get expert network information
- `GET /status` - Get agent status

#### **📚 Construction Guidance Agent (`/api/construction/*`):**
- `GET /phases` - Get construction phases
- `GET /phases/{phase_id}` - Get phase details
- `POST /materials/calculate` - Calculate materials needed
- `GET /tools/recommendations` - Get tool recommendations
- `GET /safety/protocols` - Get safety protocols
- `POST /custom-plan` - Get custom construction plan
- `GET /status` - Get agent status

#### **📊 Dashboard Agent (`/api/dashboard/*`):**
- `GET /overview` - Get dashboard overview
- `GET /project-timeline` - Get project timeline
- `GET /risk-assessment` - Get risk assessment
- `GET /budget-summary` - Get budget summary

### **Request/Response Examples:**

#### **Contractor Search Request:**
```json
{
  "state": "New Jersey",
  "contractor_type": "General Contractor",
  "location": "Newark, NJ",
  "radius": 25
}
```

#### **Contractor Search Response:**
```json
{
  "success": true,
  "data": {
    "search_criteria": {
      "state": "New Jersey",
      "contractor_type": "General Contractor",
      "location": "Newark, NJ",
      "radius": 25
    },
    "total_found": 2,
    "contractors": [
      {
        "contractor_id": "nj_gc_001",
        "name": "Premier Construction LLC",
        "license_number": "NJ123456789",
        "license_type": "General Contractor",
        "license_status": "Active",
        "address": "123 Main St, Newark, NJ 07102",
        "phone": "(973) 555-0123",
        "email": "info@premierconstruction.com",
        "years_experience": 15,
        "rating": 4.7,
        "total_reviews": 127,
        "insurance_status": "Current",
        "bonded": true,
        "specialties": ["Residential", "Commercial", "Renovations"],
        "certifications": ["OSHA 30", "LEED Certified"],
        "distance_miles": 2.3
      }
    ]
  },
  "message": "",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

## 🤖 Agents Guide

### **1. 📋 Regulatory Agent**

**Purpose:** Handles all regulatory compliance, permit management, and township integration.

**Key Features:**
- **Township Integration** - Connect with local government systems
- **Permit Management** - Submit, track, and manage permits
- **Document Requests** - Automated document collection
- **Compliance Tracking** - Monitor regulatory compliance
- **Inspection Scheduling** - Schedule and track inspections

**Use Cases:**
- Get township requirements for your project
- Submit permit applications electronically
- Schedule inspections
- Track permit status
- Ensure regulatory compliance

**Example Usage:**
```python
# Get township requirements
GET /api/regulatory/township/requirements?township_name=Newark&project_type=residential

# Submit permit application
POST /api/regulatory/township/submit-permit
{
  "permit_id": "permit_001",
  "township_name": "Newark",
  "documents": [{"type": "plans", "file": "plans.pdf"}],
  "applicant_info": {"name": "John Doe", "email": "john@example.com"}
}
```

### **2. 👷 Contractor Intelligence Agent**

**Purpose:** Provides intelligent contractor search, analysis, and recommendations.

**Key Features:**
- **NJ Database Search** - Search licensed contractors in New Jersey
- **AI Analysis** - Intelligent contractor evaluation and scoring
- **Review Analysis** - AI-powered review sentiment analysis
- **License Verification** - Real-time license status checking
- **Top Contractor Rankings** - AI-ranked contractor recommendations

**Use Cases:**
- Find licensed contractors in your area
- Get AI-powered contractor analysis
- Verify contractor licenses
- Analyze contractor reviews
- Get top contractor recommendations

**Example Usage:**
```python
# Search contractors
POST /api/contractor-intelligence/search
{
  "state": "New Jersey",
  "contractor_type": "General Contractor",
  "location": "Newark, NJ",
  "radius": 25
}

# AI analysis
POST /api/contractor-intelligence/ai-analysis
{
  "contractor_id": "nj_gc_001"
}
```

### **3. 🏗️ Material Intelligence Agent**

**Purpose:** Provides intelligent material search, price comparison, and supplier analysis.

**Key Features:**
- **Multi-Supplier Search** - Search across Home Depot, Lowe's, Menards
- **Price Comparison** - Real-time price comparison and optimization
- **Quality Assessment** - AI-powered material quality analysis
- **Supplier Analysis** - Comprehensive supplier evaluation
- **Cost Optimization** - Smart cost-saving recommendations

**Use Cases:**
- Search materials by category and specifications
- Compare prices across suppliers
- Get material recommendations
- Optimize material costs
- Assess material quality

**Example Usage:**
```python
# Search materials
POST /api/material-intelligence/search
{
  "category": "lumber",
  "keywords": ["2x4", "pressure treated"],
  "location": "Newark, NJ",
  "budget_range": {"min": 5, "max": 15}
}

# Compare prices
POST /api/material-intelligence/compare-prices
{
  "material_ids": ["lumber_2x4_001", "concrete_mix_001"],
  "location": "Newark, NJ",
  "quantity": 10
}
```

### **4. ❓ Construction Help Agent**

**Purpose:** Provides AI-powered Q&A, image analysis, and expert matching.

**Key Features:**
- **AI Q&A** - Intelligent construction question answering
- **Image Analysis** - Upload photos for problem diagnosis
- **Expert Matching** - Connect with experienced builders and contractors
- **Community Support** - Access to construction community
- **Troubleshooting** - Step-by-step problem resolution

**Use Cases:**
- Ask construction questions
- Upload images for problem diagnosis
- Get AI-powered answers
- Connect with experts
- Access community support

**Example Usage:**
```python
# Ask question
POST /api/construction-help/ask-question
{
  "user_id": "user_001",
  "title": "How to install electrical outlet?",
  "description": "I need to install a new electrical outlet in my kitchen.",
  "category": "electrical",
  "priority": "medium",
  "location": "Newark, NJ",
  "project_type": "residential"
}

# Ask question with images
POST /api/construction-help/ask-question-with-images
# (multipart/form-data with images)
```

### **5. 📚 Construction Guidance Agent**

**Purpose:** Provides step-by-step construction guidance, material calculators, and safety protocols.

**Key Features:**
- **Phase-by-Phase Instructions** - Detailed construction phases
- **Material Calculators** - Calculate materials needed for projects
- **Tool Recommendations** - Get tool suggestions based on skill level
- **Safety Protocols** - Comprehensive safety guidelines
- **Custom Plans** - Personalized construction plans

**Use Cases:**
- Get step-by-step construction phases
- Calculate materials needed
- Get tool recommendations
- Access safety protocols
- Get custom construction plans

**Example Usage:**
```python
# Get construction phases
GET /api/construction/phases?house_size=medium&project_type=residential

# Calculate materials
POST /api/construction/materials/calculate
{
  "material_type": "concrete",
  "dimensions": {
    "length": 20,
    "width": 30,
    "depth": 0.5
  }
}
```

### **6. 📊 Dashboard Agent**

**Purpose:** Provides comprehensive project overview, timeline management, and analytics.

**Key Features:**
- **Project Overview** - Real-time project status and metrics
- **Timeline Management** - Gantt charts and project scheduling
- **Budget Tracking** - Financial monitoring and cost analysis
- **Risk Assessment** - Identify and mitigate project risks
- **Resource Allocation** - Optimize resource utilization

**Use Cases:**
- Monitor project progress
- Track budget and costs
- Assess project risks
- Manage project timeline
- Allocate resources

**Example Usage:**
```python
# Get dashboard overview
GET /api/dashboard/overview

# Get project timeline
GET /api/dashboard/project-timeline

# Get risk assessment
GET /api/dashboard/risk-assessment
```

## ⚙️ Configuration

### **Environment Variables:**

Create a `.env` file in the `backend/` directory:

```env
# Database Configuration
DATABASE_URL=sqlite:///./maba.db
DEBUG=True
LOG_LEVEL=INFO

# API Configuration
API_HOST=0.0.0.0
API_PORT=8001

# External API Keys (if needed)
# NJ_CONTRACTOR_API_KEY=your_key_here
# MATERIAL_SUPPLIER_API_KEY=your_key_here

# Security
SECRET_KEY=your-secret-key-here

# CORS Settings
ALLOWED_ORIGINS=*

# Optional: PostgreSQL Configuration
# DATABASE_URL=postgresql://user:password@localhost/maba
```

### **Database Configuration:**

#### **SQLite (Default):**
- **File:** `maba.db` (auto-created)
- **Location:** `backend/` directory
- **No additional setup required**

#### **PostgreSQL (Optional):**
```env
DATABASE_URL=postgresql://user:password@localhost/maba
```

### **Port Configuration:**

To change the default port (8001), modify `backend/start.py`:

```python
subprocess.run([
    sys.executable, "-m", "uvicorn", 
    "main:app", 
    "--host", "0.0.0.0", 
    "--port", "8002",  # Change port number
    "--reload"
])
```

### **CORS Configuration:**

Modify `backend/main.py` for production:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://yourdomain.com"],  # Specific origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

## 🚀 Deployment

### **Development Deployment:**

#### **Local Development:**
```bash
cd backend
python start.py
```

#### **Development with Auto-reload:**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

### **Production Deployment:**

#### **Using Uvicorn:**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8001 --workers 4
```

#### **Using Gunicorn:**
```bash
pip install gunicorn
cd backend
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8001
```

#### **Docker Deployment:**

Create `Dockerfile`:
```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .
COPY maba-gui.html .

EXPOSE 8001

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```

Build and run:
```bash
docker build -t maba .
docker run -p 8001:8001 maba
```

#### **Cloud Deployment:**

**Heroku:**
```bash
# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
git add .
git commit -m "Deploy MABA"
git push heroku main
```

**AWS EC2:**
```bash
# Install dependencies
sudo apt update
sudo apt install python3-pip nginx

# Clone repository
git clone <repository-url>
cd maba/backend

# Install Python dependencies
pip3 install -r requirements.txt

# Run with systemd service
sudo systemctl start maba
sudo systemctl enable maba
```

## 🤝 Contributing

### **Contributing Guidelines:**

1. **Fork the Repository**
   ```bash
   git clone https://github.com/yourusername/maba.git
   cd maba
   ```

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Your Changes**
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed

4. **Test Your Changes**
   ```bash
   cd backend
   python start.py
   # Test functionality in GUI
   ```

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add: your feature description"
   ```

6. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Provide a clear description of changes
   - Include screenshots if applicable
   - Reference any related issues

### **Code Style:**

- **Python:** Follow PEP 8 guidelines
- **JavaScript:** Use modern ES6+ syntax
- **HTML/CSS:** Use semantic HTML and modern CSS
- **Comments:** Document complex logic and API endpoints

### **Testing Requirements:**

- All new features must be tested
- Update test cases for modified functionality
- Ensure backward compatibility
- Test with different Python versions (3.8+)

## 🐛 Troubleshooting

### **Common Issues:**

#### **Port Already in Use:**
```bash
# Check what's using port 8001
netstat -ano | findstr :8001

# Kill the process (Windows)
taskkill /f /pid <PID>

# Or change port in start.py
```

#### **Python Version Issues:**
```bash
# Check Python version
python --version

# Install Python 3.13 (recommended)
# Windows: Download from python.org
# macOS: brew install python@3.13
# Linux: sudo apt install python3.13
```

#### **Dependency Issues:**
```bash
# Update pip
python -m pip install --upgrade pip

# Install dependencies
cd backend
python -m pip install -r requirements.txt

# If psycopg2 fails (PostgreSQL), use:
pip install psycopg2-binary
```

#### **Database Issues:**
```bash
# Delete database file and restart
rm backend/maba.db
cd backend
python start.py
```

#### **GUI Not Loading:**
- Ensure server is running on port 8001
- Check browser console for errors
- Verify API_BASE_URL in maba-gui.html
- Try different browser or incognito mode

#### **Import Errors:**
```bash
# Check you're in the correct directory
pwd  # Should show /path/to/maba/backend

# Verify all files are present
ls -la agents/
ls -la api/routes/
ls -la database/
```

#### **Permission Errors:**
```bash
# Windows: Run as Administrator
# Linux/macOS: Check file permissions
chmod +x backend/start.py
```

### **Debug Mode:**

Enable debug mode in `.env`:
```env
DEBUG=True
LOG_LEVEL=DEBUG
```

### **Log Files:**

Check server logs for detailed error information:
```bash
# Server logs are displayed in terminal
# For production, redirect to log file:
python start.py > maba.log 2>&1
```

### **Performance Issues:**

#### **Slow Response Times:**
- Check database size and optimize queries
- Increase server workers: `--workers 4`
- Use connection pooling for external APIs
- Enable caching for frequently accessed data

#### **Memory Usage:**
- Monitor memory usage with `htop` or Task Manager
- Optimize agent initialization
- Use lazy loading for large datasets

## 📞 Support

### **Getting Help:**

#### **Documentation:**
- **[Testing Guide](LOCAL_TESTING_GUIDE.md)** - Comprehensive testing instructions
- **[Backend API](backend/README.md)** - Backend API documentation
- **[GUI Usage](maba-gui.html)** - Interactive web interface

#### **Community Support:**
- **GitHub Issues** - Report bugs and request features
- **Discussions** - Ask questions and share ideas
- **Wiki** - Community-maintained documentation

#### **Professional Support:**
- **Email:** support@maba.com
- **Phone:** +1-800-MABA-HELP
- **Enterprise:** enterprise@maba.com

### **Reporting Issues:**

When reporting issues, please include:

1. **System Information:**
   - Operating System
   - Python version
   - Browser version (for GUI issues)

2. **Error Details:**
   - Error message
   - Steps to reproduce
   - Expected vs actual behavior

3. **Log Files:**
   - Server logs
   - Browser console logs (for GUI issues)

4. **Screenshots:**
   - Error screenshots
   - GUI screenshots (if applicable)

### **Feature Requests:**

When requesting features, please include:

1. **Use Case:** Why do you need this feature?
2. **Expected Behavior:** How should it work?
3. **Priority:** How important is this feature?
4. **Examples:** Any similar implementations?

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and Object-Relational Mapping
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - Lightning-fast ASGI server
- **Construction Industry Experts** - For domain knowledge and feedback

## 🎉 Success Indicators

You'll know everything is working if:

### **Backend Success:**
- ✅ **Server starts without errors**
- ✅ **All 6 agents initialize successfully**
- ✅ **API endpoints return expected responses**
- ✅ **Database operations work correctly**
- ✅ **External API integrations function**

### **Frontend Success (Simple HTML GUI):**
- ✅ **GUI loads and shows "Server Online"**
- ✅ **All 6 agent tabs work correctly**
- ✅ **Form submissions work**
- ✅ **File uploads work through API**
- ✅ **No JavaScript errors in browser console**
- ✅ **Real-time status updates work**

### **Frontend Success (React Frontend):**
- ✅ **Frontend starts without errors**
- ✅ **Backend connects successfully**
- ✅ **All React components load correctly**
- ✅ **API calls work (check browser network tab)**
- ✅ **Responsive design works on different screen sizes**
- ✅ **No console errors in browser**
- ✅ **Data displays correctly in components**
- ✅ **Build process works**

## 🚀 Next Steps

### **Immediate Testing:**
1. **Test Simple HTML GUI** - Open `maba-gui.html` and test all 6 agents
2. **Test React Frontend** - Run `cd gui && npm install && npm run dev`
3. **Explore API Documentation** - Check out http://localhost:8001/docs
4. **Test Both Frontends** - Compare functionality between HTML and React versions

### **Development & Customization:**
5. **Customize Agents** - Modify backend agents for your specific needs
6. **Enhance Frontend** - Add features to React frontend
7. **Integrate External APIs** - Connect to real township and contractor databases
8. **Add Authentication** - Implement user authentication and authorization

### **Production & Deployment:**
9. **Deploy Backend** - Deploy FastAPI backend to production
10. **Deploy Frontend** - Deploy React frontend to static hosting
11. **Set Up Monitoring** - Implement logging and monitoring
12. **Scale Infrastructure** - Add load balancing and caching

### **Community & Contribution:**
13. **Contribute** - Help improve MABA for the construction community
14. **Share Feedback** - Report issues and suggest improvements
15. **Documentation** - Help improve documentation and guides

---

**Built with ❤️ for the construction industry**

*MABA - Making construction management intelligent, efficient, and accessible.*
