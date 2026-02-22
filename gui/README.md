# 🏗️ MABA Frontend

## Overview

The **MABA Frontend** is a modern React application built with TypeScript and Vite. It provides a beautiful, responsive interface for interacting with all MABA backend agents and services.

## 🌟 Features

### **Modern React Architecture:**
- **React 19** with TypeScript
- **Vite** for fast development and building
- **Tailwind CSS** for styling
- **Axios** for API communication

### **6 Main Views:**
- **📊 Dashboard** - Project overview, timeline, budget tracking
- **🏛️ Regulatory** - Permit management, township integration
- **👷 Contractors** - Contractor search, bid management
- **📋 Tasks** - Daily task tracking and management
- **📁 Projects** - Project management (coming soon)
- **📈 Reports** - Analytics and reporting (coming soon)

### **Key Capabilities:**
- ✅ **Real-time Data** - Live updates from backend agents
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile
- ✅ **Dark Theme** - Professional construction industry styling
- ✅ **Interactive Components** - Charts, tables, forms, and more
- ✅ **API Integration** - Full integration with MABA backend
- ✅ **Error Handling** - Comprehensive error management
- ✅ **Loading States** - Smooth user experience

## 🚀 Quick Start

### **Prerequisites:**
- **Node.js** 18+ (recommended: 20+)
- **npm** or **yarn**
- **MABA Backend** running on http://localhost:8001

### **Installation:**

1. **Install Dependencies:**
   ```bash
   cd gui
   npm install
   ```

2. **Set Environment Variables:**
   ```bash
   cp env.example .env.local
   # Edit .env.local with your settings
   ```

3. **Start Development Server:**
   ```bash
   npm run dev
   ```

4. **Open in Browser:**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8001

### **Expected Output:**
```
  VITE v6.2.0  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

## 🧪 Testing

### **Development Testing:**
1. **Start Backend:** `cd backend && python start.py`
2. **Start Frontend:** `cd gui && npm run dev`
3. **Open Browser:** http://localhost:3000
4. **Test Features:** Navigate through all tabs and test functionality

### **Build Testing:**
```bash
npm run build
npm run preview
```

### **Type Checking:**
```bash
npm run type-check
```

### **Linting:**
```bash
npm run lint
```

## 📁 Project Structure

```
gui/
├── components/                 # React components
│   ├── Dashboard.tsx          # Dashboard view
│   ├── Regulatory.tsx         # Regulatory view
│   ├── Contractors.tsx        # Contractors view
│   ├── Tasks.tsx              # Tasks view
│   └── Sidebar.tsx            # Navigation sidebar
├── services/                  # API services
│   └── api.ts                 # Backend API integration
├── types.ts                   # TypeScript type definitions
├── constants.tsx              # Constants and mock data
├── App.tsx                    # Main application component
├── index.tsx                  # Application entry point
├── index.html                 # HTML template
├── vite.config.ts             # Vite configuration
├── tsconfig.json              # TypeScript configuration
├── package.json               # Dependencies and scripts
└── README.md                  # This file
```

## 🔧 Configuration

### **Environment Variables:**

Create `.env.local` file:
```env
# API Configuration
VITE_API_BASE_URL=http://localhost:8001

# App Configuration
VITE_APP_NAME=MABA - Multi-Agent Builder App
VITE_APP_VERSION=1.0.0

# Optional: AI Features
GEMINI_API_KEY=your_gemini_api_key_here
```

### **Vite Configuration:**

The `vite.config.ts` includes:
- **React Plugin** - For React support
- **TypeScript** - For type checking
- **Path Aliases** - For clean imports
- **Environment Variables** - For configuration

### **TypeScript Configuration:**

The `tsconfig.json` includes:
- **React JSX** - For React components
- **Modern ES** - ES2022 target
- **Path Mapping** - For clean imports
- **Strict Mode** - For better type safety

## 🎨 Styling

### **Tailwind CSS:**
- **Utility Classes** - For rapid styling
- **Dark Theme** - Professional construction look
- **Responsive Design** - Mobile-first approach
- **Custom Colors** - GitHub-inspired color scheme

### **Component Styling:**
- **Card Components** - Consistent card layouts
- **Status Badges** - Color-coded status indicators
- **Charts** - Custom SVG charts and visualizations
- **Tables** - Responsive data tables
- **Forms** - Styled form inputs and buttons

## 🔌 API Integration

### **API Service:**
The `services/api.ts` file provides:
- **Axios Instance** - Configured HTTP client
- **Request/Response Interceptors** - Logging and error handling
- **Type-safe Methods** - TypeScript interfaces for all API calls
- **Error Handling** - Comprehensive error management

### **Available API Methods:**

#### **Dashboard:**
- `getDashboardOverview()` - Project overview data
- `getProjectTimeline()` - Gantt chart data
- `getRiskAssessment()` - Risk analysis data
- `getBudgetSummary()` - Budget tracking data

#### **Regulatory:**
- `getPermits()` - All permits
- `getComplianceStatus()` - Compliance status
- `getTownshipRequirements()` - Township requirements
- `submitPermit()` - Submit permit application
- `scheduleInspection()` - Schedule inspection

#### **Contractor Intelligence:**
- `searchContractors()` - Search licensed contractors
- `getTopContractors()` - Top contractors by category
- `analyzeContractor()` - AI contractor analysis
- `analyzeReviews()` - AI review analysis
- `verifyLicense()` - License verification

#### **Material Intelligence:**
- `searchMaterials()` - Search materials
- `getMaterialRecommendations()` - Material recommendations
- `getSuppliers()` - All suppliers
- `comparePrices()` - Price comparison
- `optimizeCosts()` - Cost optimization

#### **Construction Help:**
- `askQuestion()` - Ask construction question
- `askQuestionWithImages()` - Ask with image uploads
- `getRecentQuestions()` - Recent questions
- `findExperts()` - Find experts
- `getExpertNetwork()` - Expert network

#### **Construction Guidance:**
- `getConstructionPhases()` - Construction phases
- `getPhaseDetails()` - Phase details
- `calculateMaterials()` - Material calculations
- `getToolRecommendations()` - Tool recommendations
- `getSafetyProtocols()` - Safety protocols
- `getCustomPlan()` - Custom construction plan

## 🚀 Deployment

### **Development:**
```bash
npm run dev
```

### **Production Build:**
```bash
npm run build
```

### **Preview Production:**
```bash
npm run preview
```

### **Static Hosting:**
The built files can be deployed to any static hosting service:
- **Vercel** - `vercel --prod`
- **Netlify** - `netlify deploy --prod --dir=dist`
- **GitHub Pages** - Upload `dist` folder
- **AWS S3** - Upload `dist` folder to S3 bucket

## 🐛 Troubleshooting

### **Common Issues:**

#### **API Connection Issues:**
- Ensure backend is running on http://localhost:8001
- Check `VITE_API_BASE_URL` in `.env.local`
- Verify CORS settings in backend

#### **Build Issues:**
- Clear node_modules: `rm -rf node_modules && npm install`
- Clear Vite cache: `rm -rf .vite`
- Check TypeScript errors: `npm run type-check`

#### **Development Issues:**
- Check Node.js version: `node --version` (need 18+)
- Clear browser cache
- Check browser console for errors

### **Debug Mode:**
Enable debug logging in browser console:
```javascript
localStorage.setItem('debug', 'true');
```

## 📊 Performance

### **Optimizations:**
- **Vite** - Fast development and building
- **React 19** - Latest React features
- **Code Splitting** - Automatic code splitting
- **Tree Shaking** - Remove unused code
- **Minification** - Optimized production builds

### **Bundle Analysis:**
```bash
npm run build
npx vite-bundle-analyzer dist
```

## 🤝 Contributing

### **Development Setup:**
1. Fork the repository
2. Create feature branch: `git checkout -b feature/your-feature`
3. Make changes
4. Test thoroughly
5. Submit pull request

### **Code Style:**
- **TypeScript** - Use TypeScript for all components
- **ESLint** - Follow ESLint rules
- **Prettier** - Use Prettier for formatting
- **Components** - Use functional components with hooks

### **Testing:**
- Test all API integrations
- Test responsive design
- Test error handling
- Test loading states

## 📞 Support

### **Getting Help:**
- **GitHub Issues** - Report bugs and request features
- **Documentation** - Check main README.md
- **API Docs** - http://localhost:8001/docs

### **Development Resources:**
- **React Docs** - https://react.dev/
- **Vite Docs** - https://vitejs.dev/
- **Tailwind CSS** - https://tailwindcss.com/
- **TypeScript** - https://www.typescriptlang.org/

## 🎉 Success Indicators

You'll know everything is working if:
- ✅ **Frontend starts** without errors
- ✅ **Backend connects** successfully
- ✅ **All tabs load** correctly
- ✅ **API calls work** (check browser network tab)
- ✅ **Responsive design** works on different screen sizes
- ✅ **No console errors** in browser
- ✅ **Data displays** correctly in components

## 🚀 Next Steps

1. **Test All Features** - Use the frontend to test all backend agents
2. **Customize Styling** - Modify colors and layout for your brand
3. **Add Features** - Implement additional functionality
4. **Deploy** - Deploy to production environment
5. **Monitor** - Set up monitoring and analytics

---

**Built with ❤️ for the construction industry**

*MABA Frontend - Beautiful, responsive interface for construction management.*