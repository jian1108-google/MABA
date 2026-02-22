# Phone Number Search Guide

The system can now automatically find phone numbers for contractors using Google Places API!

## How It Works

When contractors are loaded from your files, the system automatically:
1. Searches Google Places API using contractor name + address
2. Retrieves phone numbers from Google's business database
3. Adds phone numbers to contractor data

## Automatic Phone Enrichment

Phone numbers are **automatically** added when you search for contractors:

```python
# When you search contractors, phone numbers are automatically enriched
contractors = service.search_contractors(
    state="New Jersey",
    contractor_type="Plumber",
    location="08540",
    radius=25
)
# Contractors now have phone numbers from Google Places!
```

## Manual Phone Search

You can also search for a phone number for a specific contractor:

### Python API

```python
from services.contractor_service import ContractorService

service = ContractorService()

# Search for phone number
phone = service.get_contractor_phone(
    contractor_name="Rapid Rooter Plumbing",
    address="6 West Black Horse Pike",
    city="Williamstown",
    state="NJ",
    zipcode="08094"
)
print(phone)  # e.g., "(609) 555-1234"
```

### REST API

**POST** `/api/contractor-intelligence/search-phone`

Request:
```json
{
  "contractor_name": "Rapid Rooter Plumbing",
  "address": "6 West Black Horse Pike",
  "city": "Williamstown",
  "state": "NJ",
  "zipcode": "08094"
}
```

Response:
```json
{
  "success": true,
  "phone": "(609) 555-1234",
  "found": true
}
```

## Enrich Multiple Contractors

Enrich a list of contractors with phone numbers:

**POST** `/api/contractor-intelligence/enrich-with-phones`

Request:
```json
[
  {
    "name": "Rapid Rooter Plumbing",
    "address": "6 West Black Horse Pike, Williamstown, NJ 08094"
  },
  {
    "name": "ABC Electric",
    "address": "123 Main St, Newark, NJ 07102"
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
      "phone": "(609) 555-1234",
      "phone_source": "google_places"
    },
    {
      "name": "ABC Electric",
      "phone": "(973) 555-5678",
      "phone_source": "google_places"
    }
  ]
}
```

## Setup

### 1. Enable Google Places API

Add to your `.env` file:
```
GOOGLE_PLACES_API_KEY=your_api_key_here
```

Get your API key from: https://console.cloud.google.com/

### 2. Enable Places API

In Google Cloud Console:
1. Go to APIs & Services > Library
2. Search for "Places API"
3. Click "Enable"

### 3. That's It!

Phone numbers will be automatically fetched when contractors are searched.

## Rate Limits

- Google Places API has rate limits
- Phone enrichment is limited to **50 contractors per search** to avoid rate limits
- If you need more, use the manual enrichment endpoint with a limit

## What Gets Enriched

When contractors are loaded from files, the system:
1. ✅ Gets name, address, city, state, zipcode from files
2. ✅ Searches Google Places for matching business
3. ✅ Retrieves phone number
4. ✅ Adds to contractor data

## Phone Number Format

Phone numbers are returned in Google's format:
- `(609) 555-1234` (formatted)
- `+1 609-555-1234` (international format)

## Notes

- **Not all contractors will have phone numbers** - depends on if they're listed on Google
- **Phone numbers may not match exactly** - Google may have different business listings
- **Rate limits apply** - be mindful of API usage
- **Phone numbers are cached** - same contractor won't be searched twice in the same session

## Troubleshooting

### No Phone Numbers Found
- Check that Google Places API key is set
- Verify Places API is enabled in Google Cloud Console
- Check that contractor name + address matches Google's business listing
- Some contractors may not be listed on Google

### Rate Limit Errors
- Reduce the number of contractors being enriched
- Use the `limit` parameter to control enrichment
- Wait a few minutes and try again

### Phone Numbers Don't Match
- Google may have multiple listings for the same business
- The search uses name + address matching
- Manual verification may be needed for accuracy

## Example Usage

```python
from services.contractor_service import ContractorService
from services.database_service import DatabaseService

# Initialize
db = DatabaseService()
service = ContractorService(database_service=db)

# Search contractors (phone numbers automatically enriched)
contractors = service.search_contractors(
    state="New Jersey",
    contractor_type="Plumber",
    location="08094",
    radius=25
)

# Check phone numbers
for contractor in contractors:
    if contractor.get("phone"):
        print(f"{contractor['name']}: {contractor['phone']}")
    else:
        print(f"{contractor['name']}: No phone found")
```

## Integration

Phone search is automatically integrated into:
- ✅ Contractor file search
- ✅ Main contractor search
- ✅ API endpoints

No additional setup needed - just enable Google Places API key!

