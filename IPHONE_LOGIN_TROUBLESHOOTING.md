# 📱 iPhone Login Troubleshooting Guide

## Quick Diagnostic Steps

### Step 1: Verify Network Configuration

**Check your computer's IP address:**
```bash
# Windows
ipconfig | findstr IPv4

# Should show something like: 192.168.1.193
```

**Verify both servers are running:**
- Backend: `http://YOUR_IP:8001`
- Frontend: `http://YOUR_IP:3000`

### Step 2: Test Backend from iPhone

**On your iPhone Safari, try accessing:**
```
http://192.168.1.193:8001/health
```

**Expected result:**
```json
{"status":"healthy","agents":"active"}
```

**If this doesn't work:**
- ❌ Backend is not accessible from network
- Check Windows Firewall settings
- Verify backend is running with `--host 0.0.0.0`

### Step 3: Check Frontend Configuration

**Verify `gui/.env` file exists and contains:**
```env
VITE_API_BASE_URL=http://192.168.1.193:8001
```

**Important:**
- Replace `192.168.1.193` with YOUR actual IP address
- No trailing slash
- Must use `http://` (not `https://`)

**After updating `.env`, restart frontend:**
```bash
cd gui
# Stop the server (Ctrl+C)
npm run dev
```

### Step 4: Check iPhone Browser Console

**On iPhone Safari:**
1. Open the app: `http://YOUR_IP:3000`
2. Try to login
3. Check for errors in browser console

**To see console on iPhone:**
- Use Safari on Mac with iPhone connected
- Or use a remote debugging tool
- Or check the Network tab in Safari Developer Tools

## Common Issues & Solutions

### Issue 1: "Network Error" or "Connection Refused"

**Symptoms:**
- Can't connect to backend
- Login fails immediately

**Solutions:**

1. **Check Windows Firewall:**
   ```bash
   # Allow Python through firewall
   # Control Panel > Windows Defender Firewall > Allow an app
   # Check Python and Node.js
   ```

2. **Verify backend is accessible:**
   ```bash
   # From iPhone, test:
   http://YOUR_IP:8001/health
   ```

3. **Check backend is running on 0.0.0.0:**
   - Backend should show: `--host 0.0.0.0`
   - Not: `--host localhost` or `--host 127.0.0.1`

### Issue 2: "CORS Error"

**Symptoms:**
- Browser console shows CORS errors
- Requests are blocked

**Solution:**
- Backend already allows all origins (`allow_origins=["*"]`)
- If still seeing CORS errors, check backend logs

### Issue 3: "401 Unauthorized"

**Symptoms:**
- Login form submits but returns 401 error
- Credentials are correct

**Solutions:**

1. **Verify credentials:**
   - Email: `admin@maba.test`
   - Password: `password`

2. **Check if user exists:**
   ```bash
   cd backend
   python -c "from database.models import SessionLocal, User; db = SessionLocal(); user = db.query(User).filter(User.email == 'admin@maba.test').first(); print('User exists:', user is not None); db.close()"
   ```

3. **Recreate default user if needed:**
   ```bash
   cd backend
   python scripts/create_default_user.py
   ```

### Issue 4: API URL Still Points to Localhost

**Symptoms:**
- Frontend tries to connect to `localhost:8001`
- iPhone can't reach localhost (it's not the iPhone's localhost)

**Solution:**

1. **Check `gui/.env` file:**
   ```env
   VITE_API_BASE_URL=http://192.168.1.193:8001
   ```

2. **Verify Vite loaded the env:**
   - Restart frontend after changing `.env`
   - Check browser console for API requests
   - Should see requests to `http://192.168.1.193:8001`

3. **Hard refresh iPhone browser:**
   - Clear cache
   - Or use private/incognito mode

### Issue 5: "Timeout" or Slow Connection

**Symptoms:**
- Requests take too long
- Timeout errors

**Solutions:**

1. **Check network speed:**
   - Ensure iPhone and computer on same Wi-Fi
   - Check Wi-Fi signal strength

2. **Increase timeout (if needed):**
   - Edit `gui/services/api.ts`
   - Change `timeout: 10000` to `timeout: 30000`

## Step-by-Step Debugging

### 1. Test Backend Connectivity

**From iPhone Safari, try these URLs:**

```
http://192.168.1.193:8001/health
http://192.168.1.193:8001/
http://192.168.1.193:8001/docs
```

**All should work if backend is accessible.**

### 2. Test Frontend

**From iPhone Safari:**
```
http://192.168.1.193:3000
```

**Should show login page.**

### 3. Check Browser Console

**On iPhone (using Safari on Mac):**
1. Connect iPhone to Mac via USB
2. Enable "Web Inspector" on iPhone: Settings > Safari > Advanced
3. Open Safari on Mac > Develop > [Your iPhone] > [Your Tab]
4. Check Console for errors

**Common errors to look for:**
- `Network Error` - Backend not reachable
- `CORS Error` - CORS configuration issue
- `401 Unauthorized` - Authentication issue
- `404 Not Found` - Wrong API endpoint

### 4. Verify API Configuration

**Check what URL frontend is using:**

1. Open iPhone Safari
2. Go to `http://YOUR_IP:3000`
3. Open browser console (if possible)
4. Try to login
5. Check Network tab - see what URL is being called

**Should see requests to:**
```
POST http://192.168.1.193:8001/api/auth/login
```

**NOT:**
```
POST http://localhost:8001/api/auth/login
```

## Quick Fix Checklist

- [ ] Both servers are running
- [ ] iPhone is on same Wi-Fi network
- [ ] `gui/.env` has correct IP: `VITE_API_BASE_URL=http://YOUR_IP:8001`
- [ ] Frontend was restarted after changing `.env`
- [ ] Backend accessible from iPhone: `http://YOUR_IP:8001/health`
- [ ] Windows Firewall allows connections
- [ ] Default user exists: `admin@maba.test` / `password`
- [ ] Browser cache cleared on iPhone

## Manual Test from iPhone

**Step 1: Test Backend**
```
http://192.168.1.193:8001/health
```
Should return JSON.

**Step 2: Test Login API Directly**
```
http://192.168.1.193:8001/api/auth/login
```
Should show API documentation (GET) or accept POST.

**Step 3: Test Frontend**
```
http://192.168.1.193:3000
```
Should show login page.

**Step 4: Try Login**
- Email: `admin@maba.test`
- Password: `password`

## Still Not Working?

1. **Check backend logs** - Look for incoming requests
2. **Check frontend console** - Look for error messages
3. **Try from computer browser first** - Use `http://YOUR_IP:3000` on your computer
4. **Verify IP address** - Make sure it hasn't changed

---

**Need more help?** Check the specific error message and share it for targeted troubleshooting.

