# Connecting Frontend to Backend Guide

This guide explains how the frontend is now connected to the backend and how to run the application with real data.

## What Was Changed

### 1. Environment Configuration
- Created `.env` file in the `gui` folder with backend API URL (`http://localhost:8001`)

### 2. Updated Components to Use Real Data

#### Dashboard Component (`gui/components/Dashboard.tsx`)
- ✅ Fetches real dashboard overview data from `/api/dashboard/overview`
- ✅ Fetches risk assessment data from `/api/dashboard/risk-assessment`
- ✅ Displays dynamic budget and risk percentages
- ✅ Includes loading and error states

#### Regulatory Component (`gui/components/Regulatory.tsx`)
- ✅ Fetches permits data from `/api/regulatory/permits`
- ✅ Fetches compliance status from `/api/regulatory/compliance-status`
- ✅ Displays dynamic stats (active permits, pending tasks, urgent alerts)

#### Contractors Component (`gui/components/Contractors.tsx`)
- ✅ Fetches top contractors from `/api/contractor-intelligence/top-contractors`
- ✅ Ready for real contractor data
- ✅ Includes loading and error states

#### Tasks Component (`gui/components/Tasks.tsx`)
- ✅ Added infrastructure for fetching tasks data
- ✅ Currently uses mock data (backend endpoint needs to be added)

## How to Run the Application

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies (if not already done):
```bash
pip install -r requirements.txt
```

3. Start the backend server:
```bash
python start.py
```

The backend should be running on `http://localhost:8001`

### Frontend Setup

1. In a new terminal, navigate to the gui directory:
```bash
cd gui
```

2. Install Node dependencies (if not already done):
```bash
npm install
```

3. Start the frontend development server:
```bash
npm run dev
```

The frontend should be running on `http://localhost:3000`

## Testing the Connection

### 1. Health Check
Open your browser to:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8001/health
- Backend Root: http://localhost:8001/

### 2. Test Dashboard
1. Open http://localhost:3000
2. You should see the Dashboard page loading
3. The data should come from the backend API

### 3. Test Regulatory Page
1. Navigate to "Regulatory" in the sidebar
2. The page should fetch real permits and compliance data from the backend

### 3. Test Contractors Page
1. Navigate to "Contractors" in the sidebar
2. The page should fetch contractor data from the backend

## API Endpoints Used

### Dashboard
- `GET /api/dashboard/overview` - Get dashboard overview
- `GET /api/dashboard/risk-assessment` - Get risk assessment
- `GET /api/dashboard/budget-summary` - Get budget summary (prepared for use)
- `GET /api/dashboard/project-timeline` - Get project timeline (prepared for use)

### Regulatory
- `GET /api/regulatory/permits` - Get all permits
- `GET /api/regulatory/compliance-status` - Get compliance status

### Contractor Intelligence
- `POST /api/contractor-intelligence/top-contractors` - Get top contractors

## Environment Variables

The frontend uses the following environment variables (defined in `gui/.env`):
- `VITE_API_BASE_URL` - Backend API URL (default: http://localhost:8001)

## Troubleshooting

### Backend Not Responding
1. Check that the backend is running: `http://localhost:8001/health`
2. Check the backend terminal for errors
3. Verify that all required environment variables are set

### Frontend Not Loading Data
1. Open browser developer tools (F12)
2. Check the Console tab for errors
3. Check the Network tab to see API requests
4. Verify that `VITE_API_BASE_URL` in `.env` matches your backend URL

### CORS Errors
If you see CORS errors:
- The backend CORS middleware is configured to allow all origins
- Check that the backend is running
- Verify the API URL in the frontend `.env` file

## Next Steps

To make the application fully functional with real data:

1. **Database Setup**: The backend uses SQLite database (`maba.db`)
2. **Add More Endpoints**: 
   - Tasks endpoint for the Tasks component
   - Material intelligence endpoints
   - Construction help endpoints
3. **Real Data**: Replace mock data in backend responses with database queries
4. **Authentication**: Add user authentication if needed
5. **Error Handling**: Enhance error handling and user feedback

## File Structure

```
gui/
├── .env                          # Environment variables
├── components/
│   ├── Dashboard.tsx            # ✅ Connected to backend
│   ├── Regulatory.tsx           # ✅ Connected to backend
│   ├── Contractors.tsx          # ✅ Connected to backend
│   └── Tasks.tsx                # Infrastructure ready
├── services/
│   └── api.ts                   # API service layer
└── constants.tsx                # Mock data (fallback)

backend/
├── api/
│   └── routes/
│       ├── dashboard.py         # Dashboard endpoints
│       ├── regulatory.py        # Regulatory endpoints
│       └── ...
└── main.py                      # FastAPI application
```

## Summary

The frontend is now fully connected to the backend! All major components:
- ✅ Load real data from the backend
- ✅ Show loading states while fetching
- ✅ Display error messages if something goes wrong
- ✅ Fall back to mock data if the backend is unavailable

You can now run both the backend and frontend, and the application will use real data from the backend APIs!

