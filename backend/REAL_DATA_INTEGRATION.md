# Real Data Integration Guide

This guide shows how to replace mock data with real data sources in MABA agents.

## 📊 Current Mock Data Usage

The following agents currently use mock/simulated data:

1. **Contractor Intelligence Agent** - Simulated NJ contractor database
2. **Material Intelligence Agent** - Simulated material search
3. **Regulatory Agent** - Simulated township API calls
4. **Task Agent** - Hardcoded tasks
5. **Project Agent** - Mock project data

## 🔌 Real Data Sources Available

### 1. Contractor Data

**Option A: NJ State Database (Web Scraping)**
- URL: https://www.njconsumeraffairs.gov/contractors
- Can scrape contractor license information
- Requires web scraping library (BeautifulSoup, Scrapy)

**Option B: Third-Party APIs**
- HomeAdvisor API
- Angie's List API
- Thumbtack API
- Google Places API (for contractor businesses)

**Option C: Database Storage**
- Store contractor data in SQLite/PostgreSQL
- Populate from manual entry or imports
- Use SQLAlchemy models

### 2. Material Data

**Option A: Retailer APIs**
- Home Depot API (requires partnership)
- Lowe's API (requires partnership)
- Menards API (requires partnership)

**Option B: Web Scraping**
- Scrape product pages (with rate limiting)
- Use BeautifulSoup or Selenium

**Option C: Database Storage**
- Store material catalog in database
- Update prices periodically
- Use SQLAlchemy models

### 3. Regulatory Data

**Option A: Township APIs**
- Newark API (if available)
- Jersey City API (if available)
- Municipal government portals

**Option B: Web Scraping**
- Scrape permit status from township websites
- Use Selenium for dynamic content

**Option C: Database Storage**
- Store permit data in database
- Manual entry or CSV imports

### 4. Task & Project Data

**Option A: Database (Recommended)**
- Use SQLite/PostgreSQL
- Store tasks and projects in database
- Already have models in `database/models.py`

## 🚀 Implementation Strategy

### Strategy 1: Database-First (Recommended)

Store all data in database and populate from:
- Manual entry
- CSV imports
- API integrations
- Web scraping scripts

### Strategy 2: API Integration

Connect directly to external APIs:
- Real-time data
- Requires API keys
- Rate limits apply

### Strategy 3: Hybrid Approach

- Use database for core data
- Use APIs for real-time updates
- Fallback to mock data if APIs fail

## 📝 Step-by-Step Implementation

### Step 1: Set Up Database Models

Already have models in `database/models.py`. Enhance them as needed.

### Step 2: Create Data Services

Create service modules for each data source:
- `services/contractor_service.py` - Contractor data
- `services/material_service.py` - Material data
- `services/regulatory_service.py` - Permit data
- `services/task_service.py` - Task data

### Step 3: Update Agents

Modify agents to:
1. Try real data source first
2. Fallback to mock data if unavailable
3. Log data source used

### Step 4: Data Population

Populate database with:
- Manual entry via admin interface
- CSV imports
- API integrations
- Web scraping scripts

## 🔧 Quick Start: Database Integration

The easiest way to use real data is to store it in the database.

### Example: Tasks Agent

Tasks can already use the database. Update `task_agent.py` to:
1. Query database for tasks
2. Create/update tasks in database
3. Remove hardcoded data

### Example: Projects Agent

Projects can use the database. Update `project_agent.py` to:
1. Query database for projects
2. Store project data in database
3. Remove mock data

## 📚 Next Steps

1. **Choose your approach** (Database, API, or Hybrid)
2. **Set up data sources** (APIs, scraping, or manual entry)
3. **Update agents** to use real data
4. **Test thoroughly** with real data
5. **Monitor and maintain** data sources

## 🛠️ Tools Needed

### For Database:
- SQLAlchemy (already installed)
- Database migrations (Alembic)

### For Web Scraping:
- `beautifulsoup4` - HTML parsing
- `selenium` - Dynamic content
- `requests` - HTTP requests

### For API Integration:
- `httpx` (already installed)
- `requests` - HTTP requests
- API keys from providers

## 📋 Implementation Checklist

- [ ] Choose data integration approach
- [ ] Set up database models (if needed)
- [ ] Create data service modules
- [ ] Update agents to use real data
- [ ] Add fallback to mock data
- [ ] Test with real data
- [ ] Set up data population scripts
- [ ] Monitor data quality
- [ ] Document data sources

---

**Ready to implement?** See the examples in the next sections!

