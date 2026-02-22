# 🚀 Quick iPhone Login Fix

## Most Common Issue: Wrong API URL

The frontend is probably still trying to connect to `localhost:8001` instead of your network IP.

## ✅ Quick Fix (3 Steps)

### Step 1: Update Frontend Configuration

**Create or edit `gui/.env` file:**
```env
VITE_API_BASE_URL=http://192.168.1.193:8001
```

**⚠️ Replace `192.168.1.193` with YOUR actual IP address!**

### Step 2: Restart Frontend

**Stop the frontend (Ctrl+C) and restart:**
```bash
cd gui
npm run dev
```

**Look for this in the console:**
```
🔗 API Base URL: http://192.168.1.193:8001
```

### Step 3: Clear iPhone Browser Cache

**On iPhone Safari:**
1. Settings > Safari > Clear History and Website Data
2. Or use Private/Incognito mode
3. Try again: `http://192.168.1.193:3000`

## 🔍 Verify It's Working

**On iPhone, open Safari and test:**

1. **Backend health check:**
   ```
   http://192.168.1.193:8001/health
   ```
   Should show: `{"status":"healthy","agents":"active"}`

2. **Frontend:**
   ```
   http://192.168.1.193:3000
   ```
   Should show login page

3. **Login:**
   - Email: `admin@maba.test`
   - Password: `password`

## 🐛 Still Not Working?

### Check 1: Is Backend Running?

```bash
cd backend
python start.py
```

Should show:
```
📡 Network access: http://192.168.1.193:8001
```

### Check 2: Windows Firewall

**Allow Python through firewall:**
1. Windows Defender Firewall
2. Allow an app through firewall
3. Find Python and check both Private and Public
4. Click OK

### Check 3: Same Wi-Fi Network?

- ✅ iPhone and computer must be on same Wi-Fi
- ❌ iPhone on cellular won't work
- ❌ Different Wi-Fi networks won't work

### Check 4: IP Address Changed?

**Find your current IP:**
```bash
ipconfig | findstr IPv4
```

**Update `gui/.env` with new IP and restart frontend.**

## 📱 Test from iPhone Browser Console

**If you can access Safari DevTools (Mac + iPhone):**
1. Look for errors in Console
2. Check Network tab - see what URL is being called
3. Should see: `POST http://192.168.1.193:8001/api/auth/login`
4. NOT: `POST http://localhost:8001/api/auth/login`

## 🎯 Most Likely Issues (in order)

1. **❌ `gui/.env` not set or wrong IP** → Fix: Update `.env` and restart
2. **❌ Frontend not restarted** → Fix: Stop and restart `npm run dev`
3. **❌ iPhone browser cache** → Fix: Clear cache or use private mode
4. **❌ Backend not running** → Fix: Start backend with `python start.py`
5. **❌ Windows Firewall blocking** → Fix: Allow Python through firewall
6. **❌ Different Wi-Fi networks** → Fix: Connect both to same network

---

**Quick Test:** Try accessing `http://YOUR_IP:8001/health` from iPhone first. If that works, the issue is with the frontend configuration.

