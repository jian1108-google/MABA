# 🔓 Temporarily Disable Authentication

## Quick Setup

To temporarily disable the login screen for testing on iPhone:

### Step 1: Update `gui/.env`

Add or update this line:
```env
VITE_DISABLE_AUTH=true
```

### Step 2: Restart Frontend

```bash
cd gui
# Stop server (Ctrl+C)
npm run dev
```

### Step 3: Access from iPhone

Now you can access the app directly without login:
```
http://YOUR_IP:3000
```

## Re-enable Authentication

When you're done testing:

1. **Update `gui/.env`:**
   ```env
   VITE_DISABLE_AUTH=false
   ```
   Or remove the line entirely.

2. **Restart frontend:**
   ```bash
   cd gui
   npm run dev
   ```

## ⚠️ Important Notes

- **Development Only:** Never use this in production!
- **No Protection:** All routes are accessible without authentication
- **API Calls:** Some API calls may fail without authentication tokens
- **Temporary:** Remember to re-enable authentication when done testing

## What This Does

- ✅ Bypasses login screen
- ✅ Shows main app directly
- ✅ Allows you to browse all screens
- ⚠️ API calls may still require authentication (depending on endpoint)

---

**Quick Toggle:**
- Enable bypass: `VITE_DISABLE_AUTH=true`
- Disable bypass: `VITE_DISABLE_AUTH=false` or remove line

