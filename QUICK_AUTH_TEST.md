# ⚡ Quick Authentication Test

## 🚀 Fast Setup (5 minutes)

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
```

Create `backend/.env`:
```env
SECRET_KEY=test-secret-key-12345
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Start backend:
```bash
python start.py
```
✅ Backend running on http://localhost:8001

### 2. Frontend Setup
```bash
cd gui
npm install
```

Create `gui/.env`:
```env
VITE_API_BASE_URL=http://localhost:8001
```

Start frontend:
```bash
npm run dev
```
✅ Frontend running on http://localhost:3000 (or 5173)

### 3. Test It!

**Option A: Use Default Account (Easiest!)**
1. **Open:** http://localhost:3000 (or the port shown in terminal)
2. **You'll see:** Login page
3. **Login with default account:**
   - Email: `admin@maba.test`
   - Password: `password`
4. **Click:** "Sign In"
5. **✅ Success!** You're logged in and see the dashboard

**Option B: Create New Account**
1. **Click:** "Don't have an account? Sign up"
2. **Fill in:**
   - Name: `Test User`
   - Email: `test@example.com`
   - Password: `test123`
3. **Click:** "Sign Up"
4. **✅ Success!** You're logged in and see the dashboard

## 🧪 Quick Tests

### Test Login
1. Click "Profile" → "Logout"
2. Login with default account: `admin@maba.test` / `password`
   - Or use your created account: `test@example.com` / `test123`
3. ✅ Should log in successfully

### Test Profile
1. Click "Profile" in sidebar
2. Click "Edit" next to name
3. Change name → "Save"
4. ✅ Name updates

### Test Logout
1. Click "Profile" → "Logout"
2. ✅ Redirected to login page

## 🐛 Quick Fixes

**"Module not found"**
```bash
cd backend && pip install -r requirements.txt
cd gui && npm install
```

**"Could not validate credentials"**
- Logout and login again
- Check `SECRET_KEY` in `backend/.env`

**"Google sign-in error"**
- That's OK! Email/password still works
- To fix: Add `VITE_GOOGLE_CLIENT_ID` to `gui/.env`

**Backend won't start**
- Check Python version: `python --version` (need 3.8+)
- Check port 8001 is free

**Frontend won't start**
- Check Node.js: `node --version` (need 18+)
- Delete `node_modules` and run `npm install` again

## ✅ Success Indicators

- ✅ Login page shows when not authenticated
- ✅ Can create account and login
- ✅ Dashboard appears after login
- ✅ Name shows in sidebar
- ✅ Profile page works
- ✅ Logout works

---

**That's it!** For detailed testing, see `AUTHENTICATION_TESTING.md`

