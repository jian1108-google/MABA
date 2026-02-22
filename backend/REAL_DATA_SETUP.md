# Real Contractor Data Integration - Setup Guide

This guide explains how to set up and use real contractor data in MABA.

## ✅ What's Been Implemented

1. **Contractor Service** (`services/contractor_service.py`)
   - Database integration for stored contractors
   - Google Places API integration for real-time search
   - Automatic fallback between data sources

2. **Updated Contractor Intelligence Agent**
   - Priority 1: Real data (database + Google Places)
   - Priority 2: AI-generated data (Gemini)
   - Priority 3: Mock data (fallback)

3. **Data Population Script** (`scripts/populate_contractors.py`)
   - Import from Google Places API
   - Import from CSV files
   - Manual entry

## 🚀 Quick Start

### Step 1: Get Google Places API Key (Optional but Recommended)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable these APIs:
   - **Places API**
   - **Geocoding API**
4. Create credentials (API Key)
5. Copy your API key

### Step 2: Configure Environment

Add to your `.env` file:

```env
# Google Places API (for real contractor search)
GOOGLE_PLACES_API_KEY=your_google_places_api_key_here
```

### Step 3: Populate Database (Choose One Method)

#### Option A: Import from Google Places API

```bash
cd backend
python scripts/populate_contractors.py --google-places --location "Newark, NJ" --type "General Contractor" --limit 20
```

#### Option B: Import from CSV

Create a CSV file with columns:
- contractor_id
- name
- specialty (or license_type)
- license_number
- rating
- phone
- email
- address
- years_experience
- insurance_status
- bonded

Then run:
```bash
python scripts/populate_contractors.py --csv contractors.csv
```

#### Option C: Manual Entry

```bash
python scripts/populate_contractors.py --manual
```

### Step 4: Restart Backend

```bash
python start.py
```

## 📊 How It Works

### Search Priority

When you search for contractors, the system tries in this order:

1. **Database** - Checks for contractors stored in your database
2. **Google Places API** - Searches Google Places if database doesn't have enough results
3. **AI-Generated** - Uses Gemini AI to generate contractor data
4. **Mock Data** - Falls back to hardcoded sample data

### Data Sources

- **Database**: Your local SQLite database (`maba.db`)
- **Google Places**: Real businesses from Google Maps
- **AI-Generated**: Simulated data from Gemini AI
- **Mock**: Hardcoded sample contractors

## 🔍 Testing Real Data

1. **Check if database has contractors:**
   ```bash
   # The search will automatically use database if contractors exist
   ```

2. **Import some contractors:**
   ```bash
   python scripts/populate_contractors.py --google-places --location "Princeton, NJ" --type "General Contractor"
   ```

3. **Search in the UI:**
   - Go to Local Contractors page
   - Enter location (e.g., "Princeton, NJ")
   - Select contractor type
   - Click Search
   - Results should show real contractors from database/Google Places

## 📝 API Response Format

The API response includes a `data_source` field indicating where the data came from:

- `"database"` - From your local database
- `"google_places"` - From Google Places API
- `"ai_search"` - AI-generated data
- `"mock_data"` - Hardcoded sample data

## 🛠️ Troubleshooting

### No contractors found

1. **Check database:**
   - Make sure you've imported contractors
   - Check if database file exists: `backend/maba.db`

2. **Check Google Places API:**
   - Verify API key is set in `.env`
   - Check if APIs are enabled in Google Cloud Console
   - Check API quota/limits

3. **Check logs:**
   - Look for error messages in backend console
   - Check for API errors

### Google Places API errors

- **"API key not valid"**: Check your API key
- **"Places API not enabled"**: Enable Places API in Google Cloud Console
- **"Quota exceeded"**: You've hit API limits (free tier: $200/month credit)

## 📚 Next Steps

1. **Add more contractors** to your database
2. **Set up scheduled imports** to keep data fresh
3. **Add license verification** from NJ state database
4. **Integrate review data** from Google Reviews API
5. **Add contractor photos** and additional details

## 🔗 Related Files

- `services/contractor_service.py` - Main service for contractor data
- `agents/contractor_intelligence_agent.py` - Agent using real data
- `scripts/populate_contractors.py` - Data import script
- `database/models.py` - Contractor database model
- `services/database_service.py` - Database operations

