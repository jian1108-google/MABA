# 🚀 Quick Start Testing Guide

## Step-by-Step Testing Instructions

### Prerequisites Check

**Before starting, make sure you have:**
- ✅ Python 3.8+ installed
- ✅ Node.js 18+ installed (for React frontend)
- ✅ Terminal/Command Prompt ready

---

## 🎯 Quick Test (5 Minutes)

### Step 1: Start Backend

Open **Terminal 1** (or Command Prompt):

```bash
cd backend
python start.py
```

**Wait for this message:**
```
🚀 Starting MABA Backend Server...
📡 API will be available at: http://localhost:8001
```

**✅ Success:** You should see "All agents initialized successfully!"

---

### Step 2: Start Frontend

Open **Terminal 2** (new terminal window):

```bash
cd gui
npm install    # Only needed first time
npm run dev
```

**Wait for this message:**
```
VITE ready in XXX ms
➜  Local:   http://localhost:3000/
```

**✅ Success:** Frontend is running!

---

### Step 3: Open Browser

1. Open your browser
2. Go to: **http://localhost:3000**
3. You should see the MABA dashboard

---

### Step 4: Test All Pages

Click through all pages in the sidebar:

1. **📊 Dashboard** - Should show project overview with charts
2. **📁 Projects** - Should show project cards
3. **👷 Contractors** - Should show contractor list
4. **✅ Tasks** - Should show daily tasks
5. **🧱 Materials** - Should show suppliers
6. **❓ Help & Q&A** - Should show questions
7. **📚 Guidance** - Should show construction phases
8. **🏛️ Regulatory** - Should show permits
9. **📈 Reports** - Should show analytics

**✅ Success:** All pages load without errors!

---

## 🧪 Detailed Testing

### Test 1: Dashboard

**What to check:**
- ✅ Project name displays: "Grand Lake Residence"
- ✅ Budget chart shows percentage
- ✅ Risk assessment chart displays
- ✅ Gantt chart shows timeline
- ✅ Resource allocation list shows

**Expected:** All data displays correctly

---

### Test 2: Contractors

**What to check:**
- ✅ Contractor list loads
- ✅ Bid comparison table shows
- ✅ Status badges display correctly
- ✅ "Select" button works for pending bids

**Expected:** Contractors and bids display

---

### Test 3: Materials

**What to check:**
- ✅ Supplier cards show (Home Depot, Lowe's, Menards)
- ✅ "Search Materials" button works
- ✅ Material results display after search

**Expected:** Suppliers and materials display

---

### Test 4: Construction Help

**What to check:**
- ✅ Recent questions display
- ✅ Question form works
- ✅ Can submit questions
- ✅ AI responses appear

**Expected:** Questions and answers work

---

### Test 5: Construction Guidance

**What to check:**
- ✅ Construction phases display
- ✅ Material calculator works
- ✅ Can calculate materials (length, width, depth)
- ✅ Results show correctly

**Expected:** Phases and calculator work

---

### Test 6: Regulatory

**What to check:**
- ✅ Permits table displays
- ✅ Status badges show (Approved, Pending, Rejected)
- ✅ Stats cards show numbers
- ✅ Urgent alerts display

**Expected:** Permits and compliance data shows

---

### Test 7: Reports

**What to check:**
- ✅ Phase progress charts display
- ✅ Budget breakdown shows
- ✅ Timeline shows phases
- ✅ Risk assessment displays
- ✅ KPIs show numbers

**Expected:** All reports display correctly

---

## 🔍 Troubleshooting

### Backend Won't Start

**Problem:** `python start.py` fails

**Solutions:**
```bash
# Check Python version
python --version  # Should be 3.8+

# Install dependencies
cd backend
pip install -r requirements.txt

# Try again
python start.py
```

---

### Frontend Won't Start

**Problem:** `npm run dev` fails

**Solutions:**
```bash
# Check Node.js version
node --version  # Should be 18+

# Install dependencies
cd gui
npm install

# Try again
npm run dev
```

---

### Port Already in Use

**Problem:** Port 8001 or 3000 already in use

**Solutions:**

**Windows:**
```bash
# Find process using port 8001
netstat -ano | findstr :8001

# Kill process (replace PID with actual number)
taskkill /PID <PID_NUMBER> /F
```

**Mac/Linux:**
```bash
# Find process using port 8001
lsof -ti:8001

# Kill process
kill -9 <PID>
```

---

### "Failed to load" Errors

**Problem:** Pages show "Failed to load" errors

**Solution:**
- ✅ **This is normal!** The app uses mock data when backend is not running
- ✅ All pages should still work with mock data
- ✅ No error messages should appear to users
- ✅ If backend is running, real data will load automatically

---

### CORS Errors

**Problem:** Browser console shows CORS errors

**Solution:**
- ✅ Backend is already configured for CORS
- ✅ Make sure backend is running on port 8001
- ✅ Make sure frontend is calling correct URL
- ✅ Check `.env` file in `gui/` folder has correct API URL

---

## ✅ Success Checklist

### Backend Success:
- [ ] Backend starts without errors
- [ ] See "All agents initialized successfully!"
- [ ] API available at http://localhost:8001
- [ ] Health check works: http://localhost:8001/health

### Frontend Success:
- [ ] Frontend starts without errors
- [ ] Opens at http://localhost:3000
- [ ] All 9 pages load correctly
- [ ] No error messages shown
- [ ] Data displays (mock or real)

### Integration Success:
- [ ] Dashboard shows data
- [ ] Contractors page works
- [ ] Materials page works
- [ ] All other pages work
- [ ] Navigation between pages works

---

## 🎯 Testing Modes

### Mode 1: Mock Data Mode (No Backend)
```bash
# Just start frontend
cd gui
npm run dev
```
- ✅ All pages work with mock data
- ✅ No backend needed
- ✅ Perfect for UI testing

### Mode 2: Full Stack Mode (With Backend)
```bash
# Terminal 1
cd backend
python start.py

# Terminal 2
cd gui
npm run dev
```
- ✅ All pages work with real data
- ✅ API calls work
- ✅ Perfect for integration testing

---

## 📊 What to Test

### Basic Functionality:
1. ✅ All pages load
2. ✅ Navigation works
3. ✅ Data displays
4. ✅ No errors shown

### Advanced Functionality:
1. ✅ Search contractors
2. ✅ Search materials
3. ✅ Ask questions
4. ✅ Calculate materials
5. ✅ View permits
6. ✅ Check reports

---

## 🚀 Quick Commands

### Start Everything:
```bash
# Terminal 1 - Backend
cd backend && python start.py

# Terminal 2 - Frontend
cd gui && npm run dev
```

### Test Backend:
```bash
curl http://localhost:8001/health
```

### Test Frontend:
Open http://localhost:3000 in browser

---

## 📝 Testing Summary

**✅ You're ready to test when:**
1. Backend is running on port 8001
2. Frontend is running on port 3000
3. Browser opens http://localhost:3000
4. All pages load without errors

**✅ Testing is successful when:**
1. All 9 pages display correctly
2. Data shows (mock or real)
3. Navigation works smoothly
4. No error messages appear

---

## 🎉 You're Ready!

**Start testing now:**

1. **Terminal 1:** `cd backend && python start.py`
2. **Terminal 2:** `cd gui && npm run dev`
3. **Browser:** http://localhost:3000
4. **Test:** Click through all pages!

**Happy Testing! 🚀**

---

*Last Updated: 2024-01-15*

