"""
Example implementation of NJ license web scraping
This is a template - you'll need to adapt it based on the actual NJ website structure

Requirements:
    pip install beautifulsoup4 selenium httpx lxml webdriver-manager

Note: This is just an example. The actual NJ website structure may vary.
You may need to use Selenium for JavaScript-heavy pages.

IMPORTANT: Before using this scraper:
1. Inspect the actual NJ website structure using browser DevTools
2. Check the website's Terms of Service and robots.txt
3. Respect rate limits (add delays between requests)
4. Handle errors gracefully
5. Update CSS selectors to match the actual page structure
"""

import httpx
from bs4 import BeautifulSoup
from typing import Optional, Dict, Any, List
import re
import time
import logging
from urllib.parse import quote, urlencode

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def verify_license_scraping(license_number: str) -> Optional[Dict[str, Any]]:
    """
    Scrape NJ license verification page using BeautifulSoup
    
    WARNING: This is a template only. You must:
    1. Inspect the actual NJ website structure using DevTools
    2. Adapt the selectors to match the real page
    3. Handle rate limiting and errors
    4. Respect terms of service
    
    Args:
        license_number: NJ contractor license number to verify
        
    Returns:
        Dictionary with license information or None if not found/error
    """
    
    # NJ License Verification URL (verify actual URL structure)
    base_url = "https://www.njconsumeraffairs.gov/verifylicense"
    
    # Headers to mimic a real browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
    }
    
    try:
        # Option 1: GET request with license in query params
        # (Check actual website to see if this works)
        params = {"license": license_number}
        url = f"{base_url}?{urlencode(params)}"
        
        logger.info(f"Scraping license verification: {license_number}")
        
        with httpx.Client(headers=headers, timeout=15.0, follow_redirects=True) as client:
            response = client.get(url)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Initialize license info structure
            license_info = {
                "license_number": license_number,
                "license_status": "Unknown",
                "license_type": "",
                "contractor_name": "",
                "expiration_date": "",
                "insurance_status": "Unknown",
                "bond_status": "Unknown",
                "violations": 0,
                "complaints": 0,
                "address": "",
                "phone": "",
                "data_source": "web_scraping"
            }
            
            # TODO: INSPECT THE ACTUAL PAGE AND UPDATE THESE SELECTORS
            # Use browser DevTools to find the correct CSS selectors or XPath
            
            # Example selectors (you MUST replace these with actual selectors):
            
            # Method 1: Find by class name
            # status_element = soup.find('div', class_='license-status')
            # if status_element:
            #     license_info["license_status"] = status_element.get_text(strip=True)
            
            # Method 2: Find by ID
            # name_element = soup.find('span', id='contractor-name')
            # if name_element:
            #     license_info["contractor_name"] = name_element.get_text(strip=True)
            
            # Method 3: Find by text pattern
            # expiration_label = soup.find(string=re.compile("Expiration", re.I))
            # if expiration_label:
            #     expiration_elem = expiration_label.find_parent()
            #     license_info["expiration_date"] = expiration_elem.find_next_sibling().get_text(strip=True)
            
            # Method 4: Find in table
            # table = soup.find('table', class_='license-details')
            # if table:
            #     rows = table.find_all('tr')
            #     for row in rows:
            #         cells = row.find_all('td')
            #         if len(cells) == 2:
            #             label = cells[0].get_text(strip=True)
            #             value = cells[1].get_text(strip=True)
            #             if "Status" in label:
            #                 license_info["license_status"] = value
            #             elif "Name" in label:
            #                 license_info["contractor_name"] = value
            
            # Debug: Print page structure to help identify selectors
            # Uncomment to see the HTML structure:
            # print(soup.prettify()[:2000])  # First 2000 chars
            
            # Check if license was found (adapt to actual page structure)
            # error_message = soup.find('div', class_='error-message')
            # if error_message and "not found" in error_message.get_text().lower():
            #     logger.warning(f"License {license_number} not found")
            #     return None
            
            # Rate limiting - be respectful
            time.sleep(2)  # Wait 2 seconds between requests
            
            logger.info(f"Successfully scraped license: {license_number}")
            return license_info
            
    except httpx.HTTPError as e:
        logger.error(f"HTTP error scraping license {license_number}: {str(e)}")
        return None
    except Exception as e:
        logger.error(f"Error scraping license {license_number}: {str(e)}")
        return None


def search_by_name_scraping(name: str, license_type: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Search contractors by name using web scraping
    
    WARNING: This is a template only. You must adapt selectors to actual page.
    
    Args:
        name: Contractor name to search for
        license_type: Optional license type filter
        
    Returns:
        List of contractor dictionaries with license info
    """
    
    # NJ Contractor Search URL (verify actual URL structure)
    base_url = "https://www.njconsumeraffairs.gov/contractors"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    
    try:
        # Build search parameters
        params = {"name": name}
        if license_type:
            params["type"] = license_type
        
        logger.info(f"Searching contractors by name: {name}")
        
        with httpx.Client(headers=headers, timeout=15.0, follow_redirects=True) as client:
            response = client.get(base_url, params=params)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            contractors = []
            
            # TODO: INSPECT THE ACTUAL PAGE AND UPDATE THESE SELECTORS
            
            # Example: Find all contractor result containers
            # results = soup.find_all('div', class_='contractor-result')
            # or
            # results = soup.find_all('tr', class_='contractor-row')
            
            # for result in results:
            #     contractor = {
            #         "name": extract_name(result),
            #         "license_number": extract_license_number(result),
            #         "license_type": extract_license_type(result),
            #         "license_status": extract_status(result),
            #         "address": extract_address(result),
            #         "phone": extract_phone(result),
            #         "data_source": "web_scraping"
            #     }
            #     contractors.append(contractor)
            
            # Example extraction functions (adapt to actual structure):
            # def extract_name(element):
            #     name_elem = element.find('h3') or element.find('td', class_='name')
            #     return name_elem.get_text(strip=True) if name_elem else ""
            
            # Handle pagination if results span multiple pages
            # next_page = soup.find('a', class_='next-page')
            # if next_page:
            #     # Recursively fetch next page results
            #     pass
            
            time.sleep(2)  # Rate limiting
            
            logger.info(f"Found {len(contractors)} contractors matching '{name}'")
            return contractors
            
    except httpx.HTTPError as e:
        logger.error(f"HTTP error searching contractors: {str(e)}")
        return []
    except Exception as e:
        logger.error(f"Error searching contractors: {str(e)}")
        return []


def verify_license_selenium(license_number: str) -> Optional[Dict[str, Any]]:
    """
    Scrape license using Selenium for JavaScript-heavy pages
    
    Use this if the page loads content dynamically with JavaScript.
    
    Requirements:
        pip install selenium webdriver-manager
    
    Args:
        license_number: NJ contractor license number to verify
        
    Returns:
        Dictionary with license information or None if error
    """
    try:
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        
        # Setup Chrome driver with options
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')  # Run without opening browser window
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        # Auto-download and setup ChromeDriver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        try:
            # Navigate to license verification page
            url = f"https://www.njconsumeraffairs.gov/verifylicense?license={quote(license_number)}"
            logger.info(f"Loading page with Selenium: {url}")
            driver.get(url)
            
            # Wait for page to load (adapt selector to actual page)
            wait = WebDriverWait(driver, 15)
            
            # Wait for content to appear (update selector)
            # Example: wait.until(EC.presence_of_element_located((By.ID, "license-results")))
            
            # Initialize license info
            license_info = {
                "license_number": license_number,
                "license_status": "Unknown",
                "license_type": "",
                "contractor_name": "",
                "expiration_date": "",
                "insurance_status": "Unknown",
                "bond_status": "Unknown",
                "violations": 0,
                "complaints": 0,
                "data_source": "selenium_scraping"
            }
            
            # TODO: UPDATE THESE SELECTORS TO MATCH ACTUAL PAGE STRUCTURE
            
            # Method 1: Find by ID
            # status = wait.until(EC.presence_of_element_located((By.ID, "license-status")))
            # license_info["license_status"] = status.text
            
            # Method 2: Find by CSS selector
            # name = driver.find_element(By.CSS_SELECTOR, ".contractor-name")
            # license_info["contractor_name"] = name.text
            
            # Method 3: Find by XPath
            # expiration = driver.find_element(By.XPATH, "//td[contains(text(), 'Expiration')]/following-sibling::td")
            # license_info["expiration_date"] = expiration.text
            
            # Method 4: Find in table
            # table = driver.find_element(By.CSS_SELECTOR, "table.license-details")
            # rows = table.find_elements(By.TAG_NAME, "tr")
            # for row in rows:
            #     cells = row.find_elements(By.TAG_NAME, "td")
            #     if len(cells) >= 2:
            #         label = cells[0].text
            #         value = cells[1].text
            #         if "Status" in label:
            #             license_info["license_status"] = value
            #         elif "Name" in label:
            #             license_info["contractor_name"] = value
            
            # Debug: Take screenshot to see what's on the page
            # driver.save_screenshot(f"debug_{license_number}.png")
            
            # Check for error messages
            # error_elements = driver.find_elements(By.CSS_SELECTOR, ".error-message")
            # if error_elements:
            #     error_text = error_elements[0].text
            #     if "not found" in error_text.lower():
            #         logger.warning(f"License {license_number} not found")
            #         return None
            
            time.sleep(1)  # Small delay before closing
            
            logger.info(f"Successfully scraped license with Selenium: {license_number}")
            return license_info
            
        except Exception as e:
            logger.error(f"Selenium scraping error: {str(e)}")
            # Take screenshot on error for debugging
            try:
                driver.save_screenshot(f"error_{license_number}.png")
            except:
                pass
            return None
        finally:
            driver.quit()
            
    except ImportError:
        logger.error("Selenium not installed. Install with: pip install selenium webdriver-manager")
        return None
    except Exception as e:
        logger.error(f"Selenium setup error: {str(e)}")
        return None


def inspect_page_structure(url: str):
    """
    Helper function to inspect page structure and print HTML elements
    Useful for identifying selectors when implementing the scraper
    """
    try:
        from bs4 import BeautifulSoup
        import httpx
        
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        with httpx.Client(headers=headers, timeout=15.0) as client:
            response = client.get(url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            print("=" * 80)
            print("PAGE STRUCTURE ANALYSIS")
            print("=" * 80)
            print(f"\nURL: {url}")
            print(f"Title: {soup.title.string if soup.title else 'No title'}")
            
            # Find all IDs
            print("\n--- Elements with IDs ---")
            elements_with_ids = soup.find_all(id=True)
            for elem in elements_with_ids[:20]:  # First 20
                print(f"  ID: {elem.get('id')} | Tag: {elem.name}")
            
            # Find all classes
            print("\n--- Common CSS Classes ---")
            all_classes = set()
            for elem in soup.find_all(class_=True):
                classes = elem.get('class', [])
                all_classes.update(classes)
            for cls in list(all_classes)[:20]:  # First 20
                print(f"  .{cls}")
            
            # Find tables
            print("\n--- Tables Found ---")
            tables = soup.find_all('table')
            for i, table in enumerate(tables[:5], 1):
                print(f"\n  Table {i}:")
                rows = table.find_all('tr')[:5]  # First 5 rows
                for row in rows:
                    cells = row.find_all(['td', 'th'])
                    if cells:
                        print(f"    {[cell.get_text(strip=True)[:50] for cell in cells]}")
            
            print("\n" + "=" * 80)
            print("Use this information to update the CSS selectors in the scraper functions")
            print("=" * 80)
            
    except Exception as e:
        print(f"Error inspecting page: {str(e)}")


if __name__ == "__main__":
    print("=" * 80)
    print("NJ LICENSE SCRAPER - IMPLEMENTATION GUIDE")
    print("=" * 80)
    print("\n⚠️  WARNING: This is a template. You MUST adapt it to the actual website structure.")
    print("\n📋 Steps to implement:")
    print("  1. Visit: https://www.njconsumeraffairs.gov/verifylicense")
    print("  2. Open browser DevTools (F12)")
    print("  3. Inspect the page structure (Elements tab)")
    print("  4. Find HTML elements containing license data")
    print("  5. Update CSS selectors in verify_license_scraping() and other functions")
    print("  6. Test with a real license number")
    print("  7. Add error handling and rate limiting")
    print("  8. Check Terms of Service and robots.txt")
    print("\n🔍 To inspect page structure programmatically, run:")
    print("  python -c \"from nj_license_scraper_example import inspect_page_structure; inspect_page_structure('https://www.njconsumeraffairs.gov/verifylicense')\"")
    print("\n📚 See SCRAPING_NJ_CONTRACTORS.md for detailed instructions")
    print("=" * 80)

