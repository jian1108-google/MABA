# Contractor File Search & Review Search Guide

This guide explains how to use the new file-based contractor search and review search features.

## Overview

The system now supports:
1. **File-based search**: Search contractors from files in the `contractors/` directory
2. **Review search**: Find reviews and ratings for contractors by name

## File-Based Contractor Search

### What Files Are Searched?

The system automatically searches all `.txt` files in the `contractors/` directory:
- `All_contractor.txt`
- `Plumber.txt`
- `electric_1.txt`
- `HVAC.txt`, `HVAC_2.txt`
- `Landscaper.txt`
- `Interior_design.txt`
- `Apprasial.txt`
- Any other `.txt` files with contractor data

### Search Methods

#### 1. Search by Name

```python
from services.contractor_file_search import ContractorFileSearch

search = ContractorFileSearch()
results = search.search_by_name("John Smith", exact_match=False)
```

#### 2. Search by Zip Code

```python
results = search.search_by_zipcode("08540", contractor_type="Plumber")
```

#### 3. Search by Name and Zip Code

```python
results = search.search_by_name_and_zipcode("John Smith", "08540")
```

#### 4. Search by Phone

```python
results = search.search_by_phone("609-555-1234")
```

### API Endpoint

**POST** `/api/contractor-intelligence/search-files`

Request body:
```json
{
  "name": "John Smith",
  "zipcode": "08540",
  "phone": null,
  "contractor_type": "Plumber",
  "limit": 50
}
```

Response:
```json
{
  "success": true,
  "total_found": 5,
  "contractors": [
    {
      "contractor_id": "file_36BI00990600",
      "name": "A BRUCE RYDH",
      "specialty": "Master Plumbers",
      "license_number": "36BI00990600",
      "address": "6 WEST BLACK HORSE PIKE, WILLIAMSTOWN, NJ, 08094",
      "zipcode": "08094",
      "phone": "",
      "email": "bruce64@comcast.net",
      "data_source": "contractor_files",
      "source_file": "Plumber.txt"
    }
  ],
  "data_source": "contractor_files"
}
```

## Review Search

### How It Works

The review search uses:
1. **Google Places API** (if available) - Gets real reviews and ratings
2. **Web scraping** (fallback) - Can be enhanced with scraping libraries

### Search Reviews by Contractor Name

```python
from services.contractor_review_search import ContractorReviewSearch

review_search = ContractorReviewSearch()
reviews = review_search.search_reviews_by_name(
    "Rapid Rooter Plumbing",
    location="Williamstown, NJ",
    zipcode="08094",
    limit=20
)
```

### API Endpoint

**POST** `/api/contractor-intelligence/search-reviews`

Request body:
```json
{
  "contractor_name": "Rapid Rooter Plumbing",
  "location": "Williamstown, NJ",
  "zipcode": "08094",
  "limit": 20
}
```

Response:
```json
{
  "success": true,
  "data": {
    "contractor_name": "Rapid Rooter Plumbing",
    "rating": 4.5,
    "total_reviews": 127,
    "reviews": [
      {
        "review_id": "google_1234567890",
        "reviewer_name": "John Doe",
        "rating": 5,
        "review_text": "Excellent service! Very professional...",
        "date": "2024-01-15",
        "source": "Google",
        "verified": true,
        "helpful_count": 0
      }
    ],
    "address": "6 West Black Horse Pike, Williamstown, NJ 08094",
    "phone": "(609) 555-1234",
    "website": "https://rapidrooter.com",
    "sources": ["Google Places"],
    "found": true
  }
}
```

### Enrich Contractors with Reviews

You can add reviews to multiple contractors at once:

**POST** `/api/contractor-intelligence/enrich-with-reviews`

Request body:
```json
[
  {
    "name": "Rapid Rooter Plumbing",
    "address": "6 West Black Horse Pike, Williamstown, NJ 08094",
    "zipcode": "08094"
  },
  {
    "name": "ABC Electric",
    "address": "123 Main St, Newark, NJ 07102",
    "zipcode": "07102"
  }
]
```

Response:
```json
{
  "success": true,
  "total": 2,
  "contractors": [
    {
      "name": "Rapid Rooter Plumbing",
      "rating": 4.5,
      "total_reviews": 127,
      "reviews": [...],
      "reviews_found": true
    },
    {
      "name": "ABC Electric",
      "rating": 4.2,
      "total_reviews": 89,
      "reviews": [...],
      "reviews_found": true
    }
  ]
}
```

## Integration with Existing Search

The file search is automatically integrated into the main contractor search:

```python
from services.contractor_service import ContractorService

service = ContractorService(database_service=db_service)

# This now searches:
# 1. Database
# 2. Google Places API
# 3. Contractor files (if needed)
results = service.search_contractors(
    state="New Jersey",
    contractor_type="Plumber",
    location="08540",
    radius=25
)
```

## Setup

### 1. Ensure Contractor Files Are in Place

Make sure your contractor files are in the `contractors/` directory:
```
contractors/
  ├── All_contractor.txt
  ├── Plumber.txt
  ├── electric_1.txt
  ├── HVAC.txt
  └── ...
```

### 2. Enable Google Places API (for reviews)

Add to your `.env` file:
```
GOOGLE_PLACES_API_KEY=your_api_key_here
```

Get your API key from: https://console.cloud.google.com/

### 3. Use the Services

The services are automatically initialized when you use `ContractorService`. They're also available through the API endpoints.

## Example Usage

### Complete Workflow

```python
from services.contractor_service import ContractorService
from services.database_service import DatabaseService

# Initialize
db_service = DatabaseService()
contractor_service = ContractorService(database_service=db_service)

# 1. Search contractors from files
file_results = contractor_service.search_contractors_from_files(
    name="Smith",
    zipcode="08540",
    contractor_type="Plumber",
    limit=10
)

# 2. Get reviews for each contractor
for contractor in file_results:
    reviews = contractor_service.get_contractor_reviews(
        contractor_name=contractor["name"],
        location=contractor.get("address", ""),
        zipcode=contractor.get("zipcode", ""),
        limit=10
    )
    
    # Add review data to contractor
    contractor["rating"] = reviews.get("rating", 0.0)
    contractor["total_reviews"] = reviews.get("total_reviews", 0)
    contractor["reviews"] = reviews.get("reviews", [])

# 3. Or enrich all at once
enriched = contractor_service.enrich_contractors_with_reviews(
    file_results, limit_per_contractor=10
)
```

## Notes

- **File search is fast**: Searches are done in-memory after files are loaded
- **Duplicate handling**: Same license number across files is only returned once
- **Review search requires API key**: Google Places API key is needed for review search
- **Rate limits**: Google Places API has rate limits - be mindful when searching many contractors
- **Phone numbers**: Phone numbers may not be in all contractor files - check your file format

## Troubleshooting

### No Results from File Search
- Check that files are in `contractors/` directory
- Verify file format (pipe-delimited with `license_no` and `full_name` columns)
- Check file permissions

### No Reviews Found
- Verify Google Places API key is set in `.env`
- Check that contractor name matches business name on Google
- Try with more specific location/zipcode

### Slow Performance
- File search loads files on-demand (first search may be slower)
- Review search makes API calls - batch requests when possible
- Use `limit` parameter to reduce results

## API Examples

### cURL Examples

**Search files:**
```bash
curl -X POST "http://localhost:8000/api/contractor-intelligence/search-files" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Smith",
    "zipcode": "08540",
    "limit": 10
  }'
```

**Search reviews:**
```bash
curl -X POST "http://localhost:8000/api/contractor-intelligence/search-reviews" \
  -H "Content-Type: application/json" \
  -d '{
    "contractor_name": "Rapid Rooter Plumbing",
    "zipcode": "08094",
    "limit": 20
  }'
```

## Next Steps

1. Import your contractor files using `import_all_contractors.py`
2. Set up Google Places API key for review search
3. Test file search with your contractor data
4. Integrate review search into your contractor display

