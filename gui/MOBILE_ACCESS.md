# 📱 Accessing MABA from iPhone

## Quick Setup

### 1. Find Your Computer's IP Address

**Windows:**
```bash
ipconfig | findstr IPv4
```

**Mac/Linux:**
```bash
ifconfig | grep "inet "
```

**Example:** `192.168.1.193`

### 2. Update Frontend Configuration

Edit `gui/.env`:
```env
VITE_API_BASE_URL=http://192.168.1.193:8001
```

**Replace `192.168.1.193` with your actual IP address!**

### 3. Start Servers

**Terminal 1 - Backend:**
```bash
cd backend
python start.py
```

**Terminal 2 - Frontend:**
```bash
cd gui
npm run dev
```

### 4. Access from iPhone

1. Make sure iPhone is on the **same Wi-Fi network**
2. Open Safari
3. Go to: `http://192.168.1.193:3000`
   - Replace with your IP address
4. Login with: `admin@maba.test` / `password`

## Troubleshooting

**Can't connect?**
- ✅ Check both servers are running
- ✅ Verify iPhone is on same Wi-Fi
- ✅ Check Windows Firewall allows connections
- ✅ Try accessing backend directly: `http://YOUR_IP:8001/health`

**IP Address Changed?**
- Find new IP and update `gui/.env`
- Restart frontend server

---

See `MOBILE_ACCESS_SETUP.md` for detailed instructions.

