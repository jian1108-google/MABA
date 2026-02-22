# 📱 Mobile Access Setup Guide

This guide will help you access the MABA application from your iPhone or other mobile devices on the same network.

## Prerequisites

- Your computer and iPhone must be on the **same Wi-Fi network**
- Backend and frontend servers must be running
- Firewall must allow connections on ports 8001 (backend) and 3000 (frontend)

## Step 1: Find Your Computer's IP Address

### Windows:
```bash
ipconfig | findstr IPv4
```

### Mac/Linux:
```bash
ifconfig | grep "inet "
# or
ip addr show | grep "inet "
```

**Example output:** `192.168.1.193` (your IP address)

## Step 2: Start Backend with Network Access

The backend is already configured to accept network connections (`--host 0.0.0.0`).

```bash
cd backend
python start.py
```

**You should see:**
```
📡 API will be available at: http://localhost:8001
📡 Network access: http://192.168.1.193:8001
```

## Step 3: Start Frontend with Network Access

The frontend Vite server is already configured for network access.

```bash
cd gui
npm run dev
```

**You should see:**
```
➜  Local:   http://localhost:3000/
➜  Network: http://192.168.1.193:3000/
```

## Step 4: Configure Frontend to Use Network IP

### Option A: Update Environment Variable (Recommended)

Create or update `gui/.env`:

```env
VITE_API_BASE_URL=http://192.168.1.193:8001
```

**Replace `192.168.1.193` with your actual IP address!**

Then restart the frontend:
```bash
cd gui
npm run dev
```

### Option B: Use Network URL Directly

Access the frontend using the network URL shown in the terminal:
```
http://192.168.1.193:3000
```

## Step 5: Access from iPhone

1. **Make sure iPhone is on the same Wi-Fi network**
2. **Open Safari on iPhone**
3. **Navigate to:** `http://192.168.1.193:3000`
   - Replace `192.168.1.193` with your computer's IP
4. **You should see the login page!**

## Troubleshooting

### "Can't connect" or "Connection refused"

**Check:**
1. ✅ Both servers are running
2. ✅ iPhone is on the same Wi-Fi network
3. ✅ Firewall allows connections (see below)
4. ✅ Using the correct IP address

### Windows Firewall

**Allow connections:**
1. Open Windows Defender Firewall
2. Click "Allow an app through firewall"
3. Add Python and Node.js to allowed apps
4. Or temporarily disable firewall for testing

**Quick test:**
```bash
# From iPhone, try accessing backend directly:
http://192.168.1.193:8001/health
# Should return: {"status":"healthy","agents":"active"}
```

### "CORS error" in browser

The backend already allows all origins (`allow_origins=["*"]`), so this shouldn't happen. If it does:
- Check that backend is running
- Verify the API URL in frontend `.env` file

### IP Address Changed?

If your computer gets a new IP address:
1. Find new IP: `ipconfig | findstr IPv4` (Windows)
2. Update `gui/.env` with new IP
3. Restart frontend server

## Quick Reference

**Your Setup:**
- Backend: `http://192.168.1.193:8001`
- Frontend: `http://192.168.1.193:3000`
- iPhone URL: `http://192.168.1.193:3000`

**Replace `192.168.1.193` with your actual IP address!**

## Security Notes

⚠️ **Development Only:**
- This setup is for local network access only
- Don't expose these ports to the internet
- Use HTTPS in production
- Consider using a VPN for remote access

## Alternative: Use ngrok for Remote Access

If you want to access from outside your network:

1. **Install ngrok:**
   ```bash
   # Download from https://ngrok.com/
   ```

2. **Create tunnel:**
   ```bash
   ngrok http 3000
   ```

3. **Use the ngrok URL on iPhone:**
   - Example: `https://abc123.ngrok.io`
   - Update `VITE_API_BASE_URL` to point to ngrok backend tunnel

---

**Happy Mobile Testing! 📱**

