# How to Load and Use NJ Contractor Data

You've downloaded multiple NJ contractor files:
- **All_contractor.txt**: All active contractors (~737,000)
- **Plumber.txt**: Plumbers
- **electric_1.txt**: Electrical contractors
- **HVAC.txt**, **HVAC_2.txt**: HVAC contractors
- **Landscaper.txt**: Landscapers
- **Interior_design.txt**: Interior designers
- **Apprasial.txt**: Appraisers

Here's how to load them all into your application.

## Quick Start - Import ALL Files (Recommended)

### Step 1: Import All Contractor Files

From the `backend` directory, run:

```bash
cd backend
python scripts/import_all_contractors.py --all
```

This will automatically find and import **all** contractor files in your project directory.

### Step 2: Test with a Small Sample First (Recommended)

Before importing everything, test with a small sample:

```bash
python scripts/import_all_contractors.py --all --limit 100
```

This imports only the first 100 contractors from each file so you can verify everything works.

## Alternative: Import Specific Files

### Import Single File
```bash
python scripts/import_all_contractors.py --file "../All_contractor.txt"
```

### Import Multiple Specific Files
```bash
python scripts/import_all_contractors.py --files "../All_contractor.txt" "../Plumber.txt" "../electric_1.txt"
```

## What Gets Imported

The script maps your file columns to the database:

| File Column | Database Field | Notes |
|------------|---------------|-------|
| `full_name` or `first_name` + `last_name` | `name` | Full contractor name |
| `profession_name` or `license_type_name` | `specialty` | Type of contractor |
| `license_no` | `license_number` | NJ license number |
| `addr_line_1`, `addr_line_2`, `addr_city`, `addr_state`, `addr_zipcode` | `address` | Full address string |
| `addr_email` | `email` | Email address |
| `license_status_name` | `insurance_status` | License status (Active, Expired, etc.) |

**Note:** Some fields like `rating`, `phone`, `years_experience`, and `bonded` are not in your source file, so they default to empty/zero values.

## Import Options

### Import All Files (Recommended)
```bash
python scripts/import_all_contractors.py --all
```

### Import All Files with Limit (for testing)
```bash
python scripts/import_all_contractors.py --all --limit 1000
```

### Import Specific Files
```bash
# Single file
python scripts/import_all_contractors.py --file "../All_contractor.txt"

# Multiple files
python scripts/import_all_contractors.py --files "../Plumber.txt" "../electric_1.txt"
```

### Resume After Interruption (single file only)
If the import stops, you can resume from a specific row:
```bash
python scripts/import_all_contractors.py --file "../All_contractor.txt" --skip 50000
```

## How Long Does It Take?

- **Small test (100 contractors per file)**: ~10-20 seconds
- **Medium batch (10,000 contractors per file)**: ~2-5 minutes per file
- **Full import (all files)**: ~1-2 hours (depending on your system and number of files)

The script shows progress for each file and final statistics when complete. It automatically handles duplicates across files (same license number won't be imported twice).

## Using the Data

Once imported, the contractors are available through:

### 1. API Endpoints
```bash
# Get all contractors
GET /api/contractors

# Search by specialty
GET /api/contractors?specialty=Electrical Contractors

# Get specific contractor
GET /api/contractors/{contractor_id}
```

### 2. Database Service (Python)
```python
from services.database_service import DatabaseService

db = DatabaseService()
contractors = db.get_contractors(specialty="Electrical Contractors")
```

### 3. Contractor Agent
The contractor intelligence agent automatically uses this data when answering questions about contractors.

## Troubleshooting

### "File not found" Error
- Make sure you're running from the `backend` directory
- Check the file path is correct (use `../All_contractor.txt` if file is in project root)

### Duplicate Errors
- The script automatically skips contractors that already exist (based on license number)
- This is normal if you run the import multiple times

### Import is Slow
- This is normal for 737,000 records
- The script processes ~10,000-20,000 records per minute
- You can use `--limit` to import in batches

### Out of Memory
- If you have memory issues, use `--limit` to import in smaller batches
- Example: Import 50,000 at a time, then resume with `--skip 50000`

## What Files Are Imported?

The `--all` option automatically finds and imports these files:
- `All_contractor.txt` (all active contractors)
- `Plumber.txt`
- `electric_1.txt`
- `HVAC.txt`
- `HVAC_2.txt`
- `Landscaper.txt`
- `Interior_design.txt`
- `Apprasial.txt`

Any other `.txt` files with the contractor format will also be detected and imported.

## File Format

All files are **pipe-delimited** (uses `|` as separator) with these columns:

- `full_name`, `first_name`, `middle_name`, `last_name`, `name_suffix`
- `profession_name`, `license_type_name`
- `license_no`
- `issue_date`, `expiration_date`
- `addr_line_1`, `addr_line_2`, `addr_city`, `addr_state`, `addr_zipcode`, `addr_county`
- `addr_email`
- `license_status_name`

The script handles all these columns automatically.

## Next Steps

After importing:

1. **Verify the import**: Check how many contractors are in your database
   ```bash
   python scripts/check_contractors_table.py
   ```

2. **Search contractors**: Use the API or frontend to search for contractors

3. **Filter by specialty**: The data includes many types (Electrical, Plumbing, HVAC, etc.)

4. **Use in your app**: The contractor data is now available to all your agents and API endpoints

## Questions?

- Check `backend/scripts/import_all_contractors.py` for the import logic
- See `backend/services/database_service.py` for how contractors are stored
- See `backend/services/contractor_service.py` for how contractors are queried

