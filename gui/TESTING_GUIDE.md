# 🧪 MABA Frontend Testing Guide

## 🚀 Quick Start Testing

### **Step 1: Start Backend**
```bash
cd backend
python start.py
```

### **Step 2: Start Frontend**
```bash
cd gui
npm install
npm run dev
```

### **Step 3: Open Browser**
- **Frontend:** http://localhost:3000
- **Backend:** http://localhost:8001

### **Step 4: Test Core Functionality**
- **Dashboard Tab** → Check project overview and charts
- **Regulatory Tab** → Test permit management
- **Contractors Tab** → Test contractor search and bids
- **Tasks Tab** → Test task tracking

**✅ You're ready if all tabs load and display data!**

---

## 🎯 Comprehensive Testing

### **1. Frontend Startup Testing**

#### **Check Prerequisites:**
```bash
# Check Node.js version (need 18+)
node --version

# Check npm version
npm --version

# Check if backend is running
curl http://localhost:8001/health
```

#### **Install Dependencies:**
```bash
cd gui
npm install
```

#### **Start Development Server:**
```bash
npm run dev
```

**Expected Output:**
```
  VITE v6.2.0  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

### **2. UI Component Testing**

#### **Dashboard Tab:**
- [ ] **Project Title** - "Grand Lake Residence" displays
- [ ] **Status Badge** - "Status: On Track" shows
- [ ] **Gantt Chart** - Timeline displays correctly
- [ ] **Risk Assessment** - Donut chart shows 86%
- [ ] **Budget Chart** - Budget donut chart shows 86%
- [ ] **Resource Allocation** - Team members list displays
- [ ] **Critical Path** - Phase badges display

#### **Regulatory Tab:**
- [ ] **Header** - "Regulatory Filings - Grand Lake Residence"
- [ ] **Summary Cards** - 3 Active Permits, 2 Pending Tasks, 3 Urgent Alerts
- [ ] **Permit Table** - All permits display with status badges
- [ ] **Urgent Alerts** - Red alert cards display
- [ ] **Compliance Chart** - Donut chart shows 55%

#### **Contractors Tab:**
- [ ] **Header** - "Local Contractors - Grand Lake Residence"
- [ ] **Recommended Contractors** - Sidebar list displays
- [ ] **Bid Comparison Table** - All bids display with status
- [ ] **Select Button** - Works for pending bids
- [ ] **New Bid Request Form** - Form displays correctly
- [ ] **Activity Feed** - Recent activities display

#### **Tasks Tab:**
- [ ] **Header** - "Daily Task Tracker"
- [ ] **Overdue Alert** - Red alert bar displays
- [ ] **Task List** - All tasks display with status icons
- [ ] **Status Icons** - Complete, Photo Uploaded, Pending icons
- [ ] **Voice Update Button** - Button displays
- [ ] **Progress Bar** - Project completion shows

#### **Sidebar Navigation:**
- [ ] **MABA Logo** - "🏗️ MABA" displays
- [ ] **Navigation Items** - All 6 tabs display
- [ ] **Active State** - Current tab highlighted
- [ ] **Tab Switching** - Clicking tabs changes view
- [ ] **Project Progress** - Bottom progress bar shows 45%

### **3. API Integration Testing**

#### **Check Network Tab:**
1. Open browser Developer Tools (F12)
2. Go to Network tab
3. Refresh the page
4. Check for API calls to `localhost:8001`

#### **Test API Endpoints:**
```bash
# Test health check
curl http://localhost:8001/health

# Test dashboard data
curl http://localhost:8001/api/dashboard/overview

# Test contractor search
curl -X POST "http://localhost:8001/api/contractor-intelligence/search" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "New Jersey",
    "contractor_type": "General Contractor",
    "location": "Newark, NJ",
    "radius": 25
  }'
```

### **4. Responsive Design Testing**

#### **Desktop Testing (1920x1080):**
- [ ] **Full Layout** - All components display correctly
- [ ] **Sidebar** - Fixed width sidebar
- [ ] **Main Content** - Takes remaining space
- [ ] **Charts** - Full size charts display

#### **Tablet Testing (768x1024):**
- [ ] **Responsive Layout** - Components adapt
- [ ] **Sidebar** - May collapse or resize
- [ ] **Tables** - Horizontal scroll if needed
- [ ] **Charts** - Resize appropriately

#### **Mobile Testing (375x667):**
- [ ] **Mobile Layout** - Stacked layout
- [ ] **Navigation** - Mobile-friendly navigation
- [ ] **Touch Targets** - Buttons large enough
- [ ] **Text** - Readable without zooming

### **5. Error Handling Testing**

#### **Backend Offline:**
1. Stop backend server
2. Refresh frontend
3. Check for error messages
4. Check browser console for errors

#### **Invalid API Calls:**
1. Modify API URL in `.env.local`
2. Refresh frontend
3. Check error handling
4. Check user feedback

#### **Network Issues:**
1. Disconnect internet
2. Try to use frontend
3. Check error messages
4. Check offline behavior

### **6. Performance Testing**

#### **Load Time:**
- [ ] **Initial Load** - Page loads in < 3 seconds
- [ ] **Tab Switching** - Instant tab changes
- [ ] **API Calls** - Responses in < 2 seconds
- [ ] **Chart Rendering** - Charts render quickly

#### **Memory Usage:**
- [ ] **No Memory Leaks** - Memory usage stable
- [ ] **Tab Switching** - No memory accumulation
- [ ] **Long Sessions** - Stable over time

### **7. Browser Compatibility Testing**

#### **Chrome (Recommended):**
- [ ] **Full Functionality** - All features work
- [ ] **DevTools** - Console shows no errors
- [ ] **Performance** - Smooth performance

#### **Firefox:**
- [ ] **Basic Functionality** - Core features work
- [ ] **Styling** - CSS displays correctly
- [ ] **JavaScript** - No JS errors

#### **Safari:**
- [ ] **Basic Functionality** - Core features work
- [ ] **Styling** - CSS displays correctly
- [ ] **JavaScript** - No JS errors

#### **Edge:**
- [ ] **Basic Functionality** - Core features work
- [ ] **Styling** - CSS displays correctly
- [ ] **JavaScript** - No JS errors

### **8. Build Testing**

#### **Production Build:**
```bash
npm run build
```

**Expected Output:**
```
✓ built in 2.3s
```

#### **Preview Production:**
```bash
npm run preview
```

**Expected Output:**
```
  ➜  Local:   http://localhost:4173/
  ➜  Network: use --host to expose
```

#### **Test Production Build:**
- [ ] **Static Files** - All assets load
- [ ] **Routing** - Navigation works
- [ ] **API Calls** - Backend integration works
- [ ] **Performance** - Fast loading

### **9. TypeScript Testing**

#### **Type Checking:**
```bash
npm run type-check
```

**Expected Output:**
```
✓ Found 0 errors. Watching for file changes.
```

#### **Linting:**
```bash
npm run lint
```

**Expected Output:**
```
✓ No ESLint errors found
```

### **10. Environment Testing**

#### **Environment Variables:**
```bash
# Check .env.local exists
ls -la .env.local

# Check environment variables
cat .env.local
```

#### **API Configuration:**
- [ ] **VITE_API_BASE_URL** - Points to correct backend
- [ ] **VITE_APP_NAME** - Correct app name
- [ ] **VITE_APP_VERSION** - Correct version

---

## 🐛 Troubleshooting

### **Common Issues:**

#### **Frontend Won't Start:**
```bash
# Check Node.js version
node --version

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Check for errors
npm run dev
```

#### **API Connection Issues:**
- Ensure backend is running on http://localhost:8001
- Check `VITE_API_BASE_URL` in `.env.local`
- Verify CORS settings in backend
- Check browser console for errors

#### **Build Issues:**
```bash
# Clear Vite cache
rm -rf .vite

# Check TypeScript errors
npm run type-check

# Check linting errors
npm run lint
```

#### **Styling Issues:**
- Check Tailwind CSS is loaded
- Verify CDN link in `index.html`
- Check browser console for CSS errors

### **Debug Commands:**
```bash
# Check Node.js version
node --version

# Check npm version
npm --version

# Check if backend is running
curl http://localhost:8001/health

# Check frontend dependencies
npm list

# Check TypeScript
npm run type-check

# Check linting
npm run lint

# Check build
npm run build
```

---

## 📊 Testing Checklist

### **✅ Frontend Setup:**
- [ ] Node.js 18+ installed
- [ ] Dependencies installed
- [ ] Environment variables set
- [ ] Development server starts

### **✅ UI Components:**
- [ ] Dashboard displays correctly
- [ ] Regulatory tab works
- [ ] Contractors tab works
- [ ] Tasks tab works
- [ ] Sidebar navigation works
- [ ] All tabs switch correctly

### **✅ API Integration:**
- [ ] Backend connection works
- [ ] API calls succeed
- [ ] Data displays correctly
- [ ] Error handling works

### **✅ Responsive Design:**
- [ ] Desktop layout works
- [ ] Tablet layout works
- [ ] Mobile layout works
- [ ] Touch targets appropriate

### **✅ Error Handling:**
- [ ] Backend offline handling
- [ ] Network error handling
- [ ] Invalid data handling
- [ ] User feedback provided

### **✅ Performance:**
- [ ] Fast initial load
- [ ] Smooth interactions
- [ ] No memory leaks
- [ ] Efficient API calls

### **✅ Browser Compatibility:**
- [ ] Chrome works
- [ ] Firefox works
- [ ] Safari works
- [ ] Edge works

### **✅ Build Process:**
- [ ] Production build succeeds
- [ ] Preview works
- [ ] Static files load
- [ ] Performance maintained

---

## 🎉 Success Indicators

You'll know everything is working if:

- ✅ **Frontend starts** without errors
- ✅ **Backend connects** successfully
- ✅ **All tabs load** correctly
- ✅ **API calls work** (check browser network tab)
- ✅ **Responsive design** works on different screen sizes
- ✅ **No console errors** in browser
- ✅ **Data displays** correctly in components
- ✅ **Build process** works
- ✅ **Performance** is acceptable

---

## 🚀 Next Steps

1. **Test All Features** - Use the frontend to test all backend agents
2. **Customize Styling** - Modify colors and layout for your brand
3. **Add Features** - Implement additional functionality
4. **Deploy** - Deploy to production environment
5. **Monitor** - Set up monitoring and analytics

---

**Built with ❤️ for the construction industry**

*MABA Frontend Testing - Comprehensive testing guide for construction management interface.*






