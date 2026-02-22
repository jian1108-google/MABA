# 🧪 **MABA Local Testing Guide**

## **Quick Start Testing**

### **Step 1: Start the Backend**
```bash
cd backend
python start.py
```

**Expected Output:**
```
🏗️  Multi-Agent Builder App (MABA) Backend
==================================================
✅ Python 3.13 detected
📦 Installing dependencies...
✅ Dependencies installed successfully
✅ Database initialized successfully
🚀 Starting MABA Backend Server...
📡 API will be available at: http://localhost:8001
```

### **Step 2: Choose Your Frontend**

#### **Option A: Simple HTML GUI (Recommended - No Installation Required)**
1. Open `maba-gui.html` in your browser
2. Check that server status shows "Online" (green indicator)
3. If offline, ensure backend is running on port 8001
4. **No Node.js or npm required!**

#### **Option B: React Frontend (Requires Node.js)**
**Prerequisites:** Node.js 18+ must be installed
1. Install dependencies: `cd gui && npm install`
2. Start frontend: `npm run dev`
3. Open http://localhost:3000 in your browser
4. Check that backend connects successfully

**If you get "npm not recognized" error:**
- Install Node.js from https://nodejs.org/
- Or use Option A (Simple HTML GUI) instead

### **Step 3: Test Core Functionality**

#### **🧪 Basic Connectivity Test**
- **Dashboard Tab** → Click "❤️ Health Check"
- **Expected:** Green success response with server status

#### **👷 Contractor Search Test**
- **Contractors Tab** → Fill in:
  - State: "New Jersey"
  - Contractor Type: "General Contractor"
  - Location: "Newark, NJ"
  - Radius: "25"
- **Click:** "🔍 Search Contractors"
- **Expected:** List of contractors with AI analysis

#### **🏗️ Material Search Test**
- **Materials Tab** → Fill in:
  - Category: "lumber"
  - Keywords: "2x4, construction"
  - Location: "Newark, NJ"
- **Click:** "🔍 Search Materials"
- **Expected:** Material listings with price comparisons

#### **❓ Construction Help Test**
- **Help & Q&A Tab** → Fill in:
  - Title: "How to install electrical outlet?"
  - Description: "I need to install a new electrical outlet."
  - Category: "electrical"
- **Click:** "❓ Ask Question"
- **Expected:** AI response with detailed guidance

#### **📚 Construction Guidance Test**
- **Construction Guidance Tab** → Fill in:
  - House Size: "medium"
  - Project Type: "residential"
- **Click:** "📋 Get Phases"
- **Expected:** Detailed construction phases and timeline

#### **🏛️ Regulatory Test**
- **Regulatory Tab** → Fill in:
  - Township Name: "Newark"
  - Project Type: "residential"
  - Project Address: "123 Main St, Newark, NJ"
- **Click:** "📋 Get Requirements"
- **Expected:** Township requirements and permit information

#### **Option B: React Frontend Testing**

##### **📊 Dashboard Testing**
- **Check Project Overview** - "Grand Lake Residence" displays
- **Check Status Badge** - "Status: On Track" shows
- **Check Gantt Chart** - Timeline displays correctly
- **Check Risk Assessment** - Donut chart shows 86%
- **Check Budget Chart** - Budget donut chart shows 86%

##### **🏛️ Regulatory Testing**
- **Check Header** - "Regulatory Filings - Grand Lake Residence"
- **Check Summary Cards** - 3 Active Permits, 2 Pending Tasks, 3 Urgent Alerts
- **Check Permit Table** - All permits display with status badges
- **Check Urgent Alerts** - Red alert cards display

##### **👷 Contractors Testing**
- **Check Header** - "Local Contractors - Grand Lake Residence"
- **Check Recommended Contractors** - Sidebar list displays
- **Check Bid Comparison Table** - All bids display with status
- **Check Select Button** - Works for pending bids

##### **📋 Tasks Testing**
- **Check Header** - "Daily Task Tracker"
- **Check Overdue Alert** - Red alert bar displays
- **Check Task List** - All tasks display with status icons
- **Check Progress Bar** - Project completion shows

## 🌐 **Web GUI Testing (Recommended)**

### **Primary Testing Method: MABA Web GUI**

**Option A: Simple HTML GUI**
- **MABA GUI:** Open `maba-gui.html` in your browser
- **Features:** Complete web interface for all 6 agents
- **No Installation Required:** Just open the HTML file

**Option B: React Frontend**
- **React GUI:** Run `cd gui && npm install && npm run dev`
- **Features:** Modern React interface with advanced components
- **URL:** http://localhost:3000

**GUI Capabilities:**
- ✅ **Dashboard Tab** - System overview, health checks, project data
- ✅ **Contractors Tab** - Search licensed contractors, AI analysis, reviews
- ✅ **Materials Tab** - Material search, price comparison, supplier info
- ✅ **Help & Q&A Tab** - Ask questions, upload images, find experts
- ✅ **Construction Guidance Tab** - Step-by-step instructions, calculators
- ✅ **Regulatory Tab** - Township integration, permits, inspections

**GUI Benefits:**
- 🎨 **Beautiful Interface** - Modern, responsive design
- 🔧 **Easy Testing** - No curl commands or JSON syntax needed
- 📸 **File Uploads** - Upload images for construction help
- 📊 **Real-time Status** - Server status and health monitoring
- 🎯 **Form Validation** - Built-in validation and error handling

### **Interactive API Documentation**

**Open in your browser:**
- **Swagger UI:** http://localhost:8001/docs
- **ReDoc:** http://localhost:8001/redoc

## 🔌 **API Testing**

### **1. Test Health Check:**
```bash
curl http://localhost:8001/health
```

### **2. Test Contractor Search:**
```bash
curl -X POST "http://localhost:8001/api/contractor-intelligence/search" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "New Jersey",
    "contractor_type": "General Contractor",
    "location": "Newark, NJ",
    "radius": 25
  }'
```

### **3. Test Material Search:**
```bash
curl -X POST "http://localhost:8001/api/material-intelligence/search" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "lumber",
    "keywords": ["2x4"],
    "location": "Newark, NJ",
    "budget_range": {"min": 5, "max": 15}
  }'
```

### **4. Test Construction Help:**
```bash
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
```

### **5. Test Construction Guidance:**
```bash
curl "http://localhost:8001/api/construction/phases?house_size=medium&project_type=residential"
```

### **6. Test Regulatory:**
```bash
curl "http://localhost:8001/api/regulatory/township/requirements?township_name=Newark&project_type=residential"
```

## ✅ **Testing Checklist**

### **Web GUI Testing:**

#### **Simple HTML GUI:**
- [ ] MABA GUI opens successfully in browser
- [ ] Server status shows "Online" (green indicator)
- [ ] Dashboard tab loads and health check works
- [ ] Contractors tab - search functionality works
- [ ] Materials tab - search and price comparison works
- [ ] Help & Q&A tab - question asking works
- [ ] Construction Guidance tab - phases and calculators work
- [ ] Regulatory tab - township integration works
- [ ] File uploads work (images for construction help)
- [ ] Form validation works properly
- [ ] All tabs switch correctly
- [ ] Responses display in proper format (success/error)

#### **React Frontend:**
- [ ] Frontend starts without errors (`npm run dev`)
- [ ] Backend connects successfully
- [ ] Dashboard component loads with charts
- [ ] Regulatory component displays permits and alerts
- [ ] Contractors component shows bids and contractors
- [ ] Tasks component displays task list and progress
- [ ] Sidebar navigation works correctly
- [ ] All components render without errors
- [ ] API calls work (check browser network tab)
- [ ] Responsive design works on different screen sizes
- [ ] No JavaScript errors in browser console
- [ ] Build process works (`npm run build`)

### **Backend Testing:**
- [ ] Server starts successfully
- [ ] All agents initialize without errors
- [ ] Health check endpoint responds
- [ ] All API endpoints respond correctly
- [ ] Error handling works properly
- [ ] File upload functionality works
- [ ] Database operations work correctly

### **Success Indicators:**

#### **Backend Success:**
- ✅ Server starts without errors
- ✅ All 6 agents initialize successfully
- ✅ API endpoints respond at http://localhost:8001
- ✅ Interactive docs work at http://localhost:8001/docs

#### **Simple HTML GUI Success:**
- ✅ GUI loads and shows "Server Online"
- ✅ All 6 tabs work correctly
- ✅ Form submissions work
- ✅ File uploads work
- ✅ No JavaScript errors in browser console

#### **React Frontend Success:**
- ✅ Frontend starts without errors (`npm run dev`)
- ✅ Backend connects successfully
- ✅ All React components load correctly
- ✅ API calls work (check browser network tab)
- ✅ Responsive design works on different screen sizes
- ✅ No console errors in browser
- ✅ Build process works (`npm run build`)

## 🐛 **Troubleshooting**

### **Port Already in Use:**
If port 8001 is in use:
1. Check what's using it: `netstat -ano | findstr :8001`
2. Kill the process or change port in `backend/start.py`

### **Dependencies Issue:**
```bash
python -m pip install --upgrade pip
cd backend
python -m pip install -r requirements.txt
```

### **Server Won't Start:**
- Check Python version: `python --version` (need 3.8+)
- Verify you're in the backend directory
- Check for syntax errors in code

### **GUI Not Loading:**
- Ensure server is running on port 8001
- Check browser console for errors
- Verify API_BASE_URL in maba-gui.html

### **Node.js/npm Issues:**
- **"npm not recognized" error:** Install Node.js from https://nodejs.org/
- **Node.js installation:** Make sure "Add to PATH" is checked during installation
- **Restart required:** Restart computer after Node.js installation
- **Alternative:** Use Simple HTML GUI (`maba-gui.html`) instead

### **React Frontend Issues:**
- **"npm not recognized":** Install Node.js first
- **"node not recognized":** Install Node.js first
- **Dependencies fail:** Try `npm install --legacy-peer-deps`
- **Port 3000 in use:** Change port in `gui/vite.config.ts`

## 📞 **Getting Help**

### **If Tests Fail:**
1. Check server logs for error messages
2. Verify all dependencies are installed
3. Check Python and pip versions
4. Ensure ports are not in use
5. Check file permissions

### **Debug Commands:**
```bash
# Check Python version
python --version

# Check pip version
python -m pip --version

# Install dependencies
cd backend
python -m pip install -r requirements.txt

# Start server
python start.py

# Check server status
curl http://localhost:8001/health

# Check server is running
netstat -ano | findstr :8001
```

## 🎉 **You're Ready!**

### **If All Tests Pass:**

#### **Backend:**
- ✅ Server is running on port 8001
- ✅ All agents are responding
- ✅ API documentation available at http://localhost:8001/docs

#### **Simple HTML GUI:**
- ✅ GUI is functional at maba-gui.html
- ✅ All 6 agent tabs work correctly
- ✅ Ready for quick testing and demos

#### **React Frontend:**
- ✅ Frontend is running on port 3000
- ✅ All React components work correctly
- ✅ Ready for advanced development and customization

### **Choose Your Interface:**
- **For Quick Testing:** Use `maba-gui.html` (Simple HTML GUI)
- **For Development:** Use `gui/` React frontend
- **For Production:** Deploy React frontend to static hosting

**🚀 Ready to use MABA for construction management!**

For more information, see [README.md](README.md)
