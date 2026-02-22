# NJDCA Official License Data - Quick Start Guide

## 🎯 Overview

The **best way** to get NJ contractor license data is through the official **NJDCA Standard Licensee Lists** hosted on Box.com. This is:
- ✅ **Legal** - Official data source
- ✅ **Free** - No subscription required
- ✅ **Reliable** - No risk of IP ban
- ✅ **Complete** - Includes all licensed contractors

## 🚀 Quick Start (3 Steps)

### Step 1: Find the Official File

1. Visit: **https://www.njconsumeraffairs.gov/verifylicense**
2. Look for **"Standard Licensee Lists"** or **"Standard Files"** link
3. Navigate to **"Home Improvement Contractors"** (HIC) folder
4. Download the latest file (CSV or Excel)
5. **Copy the download URL** (Box.com shared link)

### Step 2: Install Dependencies

```bash
pip install pandas openpyxl
```

### Step 3: Import to Database

```bash
# Option A: Download and import from URL
python scripts/download_njdca_licensees.py --url "YOUR_BOX_URL_HERE"

# Option B: Import from local file (if already downloaded)
python scripts/download_njdca_licensees.py --file "hic_licensees.csv"
```

That's it! The data is now in your database and will be used automatically.

## 📊 What Data You Get

The official NJDCA Standard Licensee Lists include:

- ✅ **License/Registration Number** (e.g., 13VH...)
- ✅ **Full Name** (Individual or Business)
- ✅ **Mailing Address** (Street, City, Zip, County)
- ✅ **License Status** (Active, Expired, Suspended)
- ✅ **Issue and Expiration Dates**

**Note:** Email and phone numbers are **purposely excluded** by NJDCA to prevent spam.

## 🔄 Keeping Data Updated

The NJDCA updates these files periodically. To keep your data fresh:

### Manual Update:
```bash
python scripts/download_njdca_licensees.py --url "YOUR_BOX_URL" --update
```

### Automated Update (Cron/Scheduled Task):
```bash
# Run monthly on the 1st at midnight
0 0 1 * * cd /path/to/backend && python scripts/download_njdca_licensees.py --url "YOUR_BOX_URL"
```

## 🎯 How It Works

Once imported, the `NJLicenseService` automatically:
1. **Checks database first** (official NJDCA data)
2. Falls back to Cobalt API (if configured)
3. Falls back to web scraping (if needed)

The system prioritizes the official data source!

## 📝 Example Usage

After importing, license verification works automatically:

```python
from services.nj_license_service import NJLicenseService

service = NJLicenseService()
result = service.verify_license("13VH12345678")
print(result)
# Returns license info from official NJDCA data
```

## ❓ Troubleshooting

### File Not Found
- Make sure you're using the correct Box.com URL
- Check that the file hasn't been moved
- Try downloading manually first, then use `--file` option

### Import Errors
- Check file format (CSV or Excel)
- Verify column names match expected format
- Check logs for specific error messages

### No Data Found
- Verify the file contains contractor data
- Check that license numbers are in the correct format
- Ensure the file is the Home Improvement Contractors list

## 🔗 Resources

- **NJDCA License Verification**: https://www.njconsumeraffairs.gov/verifylicense
- **Standard Licensee Lists**: Look for link on verification page
- **Full Documentation**: See `NJ_LICENSE_INTEGRATION.md`

## 💡 Tips

1. **Bookmark the Box.com URL** - Makes updates easier
2. **Set up automated updates** - Keep data fresh automatically
3. **Check file dates** - NJDCA updates periodically
4. **Use `--update` flag** - Updates existing contractors instead of skipping

