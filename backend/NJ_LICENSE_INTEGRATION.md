# New Jersey Contractor License Integration Guide

This guide explains how to integrate with the New Jersey Division of Consumer Affairs contractor license database to get real license information.

## 📋 Overview

The NJ state doesn't provide a public API for contractor license data. We have several options:

1. **NJDCA Standard Licensee Lists** (⭐ Recommended - Free & Official)
   - Official data from NJ Division of Consumer Affairs
   - Hosted on Box.com (public file-sharing platform)
   - Legal, reliable, no risk of IP ban
   - Includes: License numbers, names, addresses, status, dates
   - Updated periodically by NJDCA
   - **This is the best free option!**

2. **Cobalt Intelligence API** (Paid Service)
   - Real-time license verification
   - Violations and complaints data
   - Easy integration
   - Requires API key and subscription

3. **Web Scraping** (Free but complex)
   - Scrape NJ Division of Consumer Affairs website
   - Requires handling dynamic content
   - May need Selenium for JavaScript-heavy pages
   - Must respect rate limits and terms of service
   - ⚠️ Risk of IP ban or legal issues

4. **Manual Data Import** (Free)
   - Download license data from NJ website
   - Import into your database
   - Update periodically

## 🚀 Option 1: NJDCA Standard Licensee Lists (⭐ Recommended - Free & Official)

### Overview

The NJ Division of Consumer Affairs provides official "Standard Licensee Lists" hosted on Box.com. This is the **legal, most reliable way** to get contractor data without risking an IP ban or legal action.

**Repository Location:**
- Visit: https://www.njconsumeraffairs.gov/verifylicense
- Look for "Standard Files" or "Standard Licensee Lists" link
- Files are hosted on Box.com (public file-sharing platform)

**File Types:**
- Look for "Home Improvement Contractors" (HIC) folder/file
- Files are typically CSV (.csv) or Excel (.xlsx) format
- Can be easily imported into database

### Data Included:

- ✅ **License/Registration Number** (e.g., 13VH...)
- ✅ **Full Name** (Individual or Business)
- ✅ **Mailing Address** (Street, City, Zip, County)
- ✅ **License Status** (Active, Expired, Suspended)
- ✅ **Issue and Expiration Dates**

### Data Excluded:

- ❌ Email addresses (purposely excluded to prevent spam)
- ❌ Phone numbers (purposely excluded to prevent spam)

### Step 1: Download the File

1. Go to: https://www.njconsumeraffairs.gov/verifylicense
2. Find the "Standard Licensee Lists" or "Standard Files" link
3. Navigate to "Home Improvement Contractors" (HIC) folder
4. Download the latest file (CSV or Excel format)
5. Note the download URL (Box.com shared link)

### Step 2: Import to Database

Use the automated import script:

```bash
# Download and import from Box.com URL
python scripts/download_njdca_licensees.py --url "https://box.com/shared/static/..."

# Or import from local file (if already downloaded)
python scripts/download_njdca_licensees.py --file "hic_licensees.csv"

# Update existing contractors (instead of skipping duplicates)
python scripts/download_njdca_licensees.py --file "hic_licensees.csv" --update
```

### Step 3: Update Periodically

Set up a scheduled task to re-import data monthly or quarterly:

```bash
# Add to cron job or scheduled task
0 0 1 * * cd /path/to/backend && python scripts/download_njdca_licensees.py --url "YOUR_BOX_URL"
```

### What You Get:

- ✅ Official NJDCA contractor license data
- ✅ No risk of IP ban or legal issues
- ✅ Reliable, structured data
- ✅ Easy to import and update
- ✅ Complete license information

### Script Features:

- ✅ Automatic file download from Box.com
- ✅ Supports CSV and Excel formats
- ✅ Handles different column name variations
- ✅ Duplicate detection and skipping
- ✅ Error handling and logging
- ✅ Import statistics

## 💰 Option 2: Cobalt Intelligence API (Paid Service)

### Step 1: Sign Up for Cobalt Intelligence

1. Go to [Cobalt Intelligence](https://cobaltintelligence.com)
2. Sign up for an account
3. Subscribe to their Contractor License API
4. Get your API key

### Step 2: Configure API Key

Add to your `.env` file:

```env
COBALT_API_KEY=your_cobalt_api_key_here
```

### Step 3: Restart Backend

The service will automatically use Cobalt API for license verification.

### What You Get:

- ✅ Real-time license verification
- ✅ License status (Active/Expired/Revoked)
- ✅ Expiration dates
- ✅ Insurance status
- ✅ Bond status
- ✅ Violations count
- ✅ Complaints count
- ✅ License type verification

## 🔧 Option 3: Web Scraping (Free but Risky)

### 📖 Complete Guide

**See `SCRAPING_NJ_CONTRACTORS.md` for a comprehensive step-by-step guide** on how to implement web scraping, including:
- How to inspect the NJ website structure
- Implementation approaches (BeautifulSoup vs Selenium)
- Complete code examples
- Error handling and rate limiting
- Legal considerations

### Quick Start:

1. **Install Required Libraries:**

```bash
pip install beautifulsoup4 selenium httpx lxml webdriver-manager
```

2. **Inspect the NJ Website:**

- Visit: https://www.njconsumeraffairs.gov/verifylicense
- Open browser DevTools (F12)
- Inspect the HTML structure to find selectors

3. **Update the Scraper:**

- See `scripts/nj_license_scraper_example.py` for implementation template
- Update CSS selectors to match actual page structure
- Integrate into `nj_license_service.py`

### Important Notes:

- ⚠️ **Rate Limiting**: Add delays (1-2 seconds) between requests
- ⚠️ **Terms of Service**: Check NJ website's terms before scraping
- ⚠️ **Website Changes**: Website structure may change, breaking your scraper
- ⚠️ **Legal**: Ensure your scraping complies with laws and website terms
- ⚠️ **robots.txt**: Check https://www.njconsumeraffairs.gov/robots.txt

## 📥 Option 4: Manual Data Import

### Step 1: Download License Data

1. Visit: https://www.njconsumeraffairs.gov/contractors
2. Export or download contractor license data (if available)
3. Convert to CSV format

### Step 2: Import to Database

Use the populate script:

```bash
python scripts/populate_contractors.py --csv nj_contractors.csv
```

### Step 3: Update Periodically

Set up a scheduled task to re-import data monthly or quarterly.

## 🔍 How It Works

The `NJLicenseService` automatically:

1. **Enriches contractor data** with license information when available
2. **Verifies licenses** when contractors are searched
3. **Adds license details** including violations and complaints

### Integration Points:

- **Contractor Service**: Automatically enriches contractors with license data
- **Contractor Intelligence Agent**: Uses license data for verification
- **API Endpoints**: `/api/contractor-intelligence/verify-license`

## 📊 Data Available

When license integration is working, you'll get:

- ✅ **License Number**: Real NJ license number
- ✅ **License Status**: Active, Expired, Revoked, Suspended
- ✅ **License Type**: General Contractor, Electrical, Plumbing, etc.
- ✅ **Expiration Date**: When license expires
- ✅ **Insurance Status**: Current insurance information
- ✅ **Bond Status**: Bonding information
- ✅ **Violations**: Number of violations
- ✅ **Complaints**: Number of complaints filed

## 🛠️ Testing

### Test License Verification:

```python
from services.nj_license_service import NJLicenseService

service = NJLicenseService()
result = service.verify_license("NJ123456789")
print(result)
```

### Test with Contractor Service:

The contractor service automatically enriches results:

```python
from services.contractor_service import ContractorService

service = ContractorService()
contractors = service.search_contractors(
    state="New Jersey",
    contractor_type="General Contractor",
    location="Newark, NJ",
    radius=25
)
# Contractors will have license info if available
```

## 📝 API Usage

### Verify License Endpoint:

```bash
POST /api/contractor-intelligence/verify-license
{
  "contractor_id": "contractor_123",
  "state": "New Jersey"
}
```

### Response:

```json
{
  "success": true,
  "data": {
    "license_number": "NJ123456789",
    "license_status": "Active",
    "license_type": "General Contractor",
    "expiration_date": "2025-12-31",
    "insurance_status": "Current",
    "bond_status": "Active",
    "violations": 0,
    "complaints": 0,
    "verified": true
  }
}
```

## 🔗 Resources

- **NJ Division of Consumer Affairs**: https://www.njconsumeraffairs.gov/contractors
- **License Verification**: https://www.njconsumeraffairs.gov/verifylicense
- **Cobalt Intelligence**: https://cobaltintelligence.com
- **Cobalt API Docs**: https://cobaltintelligence.com/docs

## ⚠️ Important Notes

1. **Cobalt API** is a paid service - check pricing before subscribing
2. **Web scraping** may violate terms of service - check before implementing
3. **License data** should be verified regularly as it changes
4. **Rate limits** apply to both API and scraping methods

## 🚀 Quick Start

### Recommended Approach (Free & Official):

1. **Get NJDCA Standard Licensee Lists**:
   - Visit: https://www.njconsumeraffairs.gov/verifylicense
   - Find "Standard Licensee Lists" link
   - Download Home Improvement Contractors (HIC) file

2. **Import to Database**:
   ```bash
   python scripts/download_njdca_licensees.py --url "YOUR_BOX_URL"
   # or
   python scripts/download_njdca_licensees.py --file "hic_licensees.csv"
   ```

3. **Restart Backend**: The system will automatically use license data from database

### Alternative Options:

- **For paid service**: Get Cobalt API key → Add to `.env` → Restart backend
- **For web scraping**: See `SCRAPING_NJ_CONTRACTORS.md` (not recommended)
- **For manual import**: Download data → Import via CSV script

The system will automatically use license data when available!

