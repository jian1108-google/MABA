# How to Scrape NJ Government Contractor Information

This guide provides step-by-step instructions for scraping contractor license information from the New Jersey Division of Consumer Affairs website.

## 📋 Overview

The NJ Division of Consumer Affairs provides contractor license verification at:
- **License Verification**: https://www.njconsumeraffairs.gov/verifylicense
- **Contractor Search**: https://www.njconsumeraffairs.gov/contractors

Since there's no public API, we need to use web scraping.

## 🛠️ Step 1: Install Required Libraries

First, install the necessary Python packages:

```bash
pip install beautifulsoup4 selenium requests httpx lxml
```

For Selenium, you'll also need ChromeDriver:
- Download from: https://chromedriver.chromium.org/
- Or use: `pip install webdriver-manager` (auto-downloads driver)

## 🔍 Step 2: Inspect the NJ Website Structure

Before writing the scraper, you need to understand the website structure:

1. **Open the verification page**:
   - Visit: https://www.njconsumeraffairs.gov/verifylicense
   - Open browser DevTools (F12)
   - Go to Network tab to see API calls
   - Go to Elements tab to see HTML structure

2. **Test a license search**:
   - Enter a license number (or search by name)
   - Observe how the form submits
   - Check if it uses:
     - GET request with query parameters
     - POST request with form data
     - JavaScript/AJAX calls
     - Dynamic content loading

3. **Identify data elements**:
   - Find HTML selectors for:
     - License number
     - License status
     - Contractor name
     - Expiration date
     - License type
     - Address
     - Violations/complaints

## 💻 Step 3: Implementation Approaches

### Approach A: Simple HTTP Requests (if static HTML)

If the page loads data directly in HTML:

```python
import httpx
from bs4 import BeautifulSoup

def scrape_license(license_number: str):
    url = "https://www.njconsumeraffairs.gov/verifylicense"
    
    # Try GET request first
    params = {"license": license_number}
    response = httpx.get(url, params=params, timeout=15.0)
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Extract data using CSS selectors
    # (You need to inspect the page to find correct selectors)
    license_info = {
        "license_number": license_number,
        "status": extract_status(soup),
        "name": extract_name(soup),
        # ... more fields
    }
    
    return license_info
```

### Approach B: Selenium (for dynamic/JavaScript content)

If the page uses JavaScript to load data:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def scrape_license_selenium(license_number: str):
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')  # Run without opening browser
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(
        ChromeDriverManager().install(),
        options=options
    )
    
    try:
        url = f"https://www.njconsumeraffairs.gov/verifylicense?license={license_number}"
        driver.get(url)
        
        # Wait for content to load
        wait = WebDriverWait(driver, 10)
        results = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "license-results"))
        )
        
        # Extract data
        license_info = {
            "license_number": license_number,
            "status": driver.find_element(By.ID, "status").text,
            "name": driver.find_element(By.ID, "contractor-name").text,
            # ... more fields
        }
        
        return license_info
        
    finally:
        driver.quit()
```

### Approach C: API Endpoint Discovery

Sometimes websites use hidden API endpoints. Check the Network tab:

1. Open DevTools → Network tab
2. Perform a search
3. Look for XHR/Fetch requests
4. Find the actual API endpoint
5. Use that endpoint directly (if allowed)

## 📝 Step 4: Update the Service Implementation

Update `backend/services/nj_license_service.py` with your scraper logic:

1. Replace the placeholder `_verify_with_scraping()` method
2. Replace the placeholder `_search_with_scraping()` method
3. Add proper error handling
4. Add rate limiting (respectful delays)

## ⚠️ Important Considerations

### Legal & Ethical

1. **Check Terms of Service**:
   - Visit: https://www.njconsumeraffairs.gov
   - Read their Terms of Service
   - Check robots.txt: https://www.njconsumeraffairs.gov/robots.txt

2. **Rate Limiting**:
   - Add delays between requests (1-2 seconds minimum)
   - Don't overwhelm the server
   - Use exponential backoff on errors

3. **User-Agent**:
   - Set a proper User-Agent header
   - Identify your bot clearly

### Technical

1. **Error Handling**:
   - Handle network errors
   - Handle parsing errors
   - Handle missing data gracefully

2. **Caching**:
   - Cache results to avoid repeated requests
   - License data doesn't change frequently

3. **Monitoring**:
   - Log scraping attempts
   - Track success/failure rates
   - Monitor for website structure changes

## 🧪 Step 5: Testing

Test your scraper with known license numbers:

```python
from services.nj_license_service import NJLicenseService

service = NJLicenseService()

# Test license verification
result = service.verify_license("NJ123456789")
print(result)

# Test name search
results = service.search_by_name("ABC Construction")
print(results)
```

## 🔄 Step 6: Handle Website Changes

Website structures change. Make your scraper resilient:

1. **Use multiple selectors**: Try different CSS selectors
2. **Validate data**: Check if extracted data makes sense
3. **Monitor failures**: Alert when scraping fails
4. **Version selectors**: Keep old selectors as fallbacks

## 📊 Example: Complete Implementation Template

See `backend/scripts/nj_license_scraper_example.py` for a complete template.

To implement:

1. Inspect the actual NJ website
2. Update the CSS selectors
3. Test with real license numbers
4. Integrate into `nj_license_service.py`

## 🚀 Quick Start Checklist

- [ ] Install required libraries (`beautifulsoup4`, `selenium`, etc.)
- [ ] Inspect NJ website structure (DevTools)
- [ ] Identify HTML selectors for data fields
- [ ] Test scraping with a real license number
- [ ] Update `_verify_with_scraping()` method
- [ ] Update `_search_with_scraping()` method
- [ ] Add error handling and rate limiting
- [ ] Test thoroughly
- [ ] Monitor for website changes

## 📚 Resources

- **BeautifulSoup Docs**: https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- **Selenium Docs**: https://www.selenium.dev/documentation/
- **NJ License Verification**: https://www.njconsumeraffairs.gov/verifylicense
- **NJ Contractors Page**: https://www.njconsumeraffairs.gov/contractors

## 💡 Alternative: Use Official Data Sources

If scraping is too complex or violates ToS, consider:

1. **Contact NJ Division of Consumer Affairs**:
   - Request official data access
   - Ask about bulk data downloads
   - Inquire about API availability

2. **Public Records Requests**:
   - Submit FOIA request for contractor data
   - May take time but is legally compliant

3. **Third-Party APIs**:
   - Cobalt Intelligence (paid service)
   - Other commercial data providers

