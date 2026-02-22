# 🧪 Authentication Testing Guide

This guide will help you test the authentication system step by step.

## 📋 Prerequisites

- Python 3.8+ installed
- Node.js 18+ installed (for frontend)
- Backend and frontend code updated with authentication features

## 🚀 Quick Start Testing

### Step 1: Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed python-jose cryptography passlib bcrypt ...
```

### Step 2: Set Up Backend Environment

Create or update `backend/.env` file:

```env
# Minimum required for testing (without Google OAuth)
SECRET_KEY=test-secret-key-change-in-production-12345
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Optional: Google OAuth (can test without this first)
# GOOGLE_CLIENT_ID=your-google-client-id
# GOOGLE_CLIENT_SECRET=your-google-client-secret
# GOOGLE_REDIRECT_URI=http://localhost:8001/api/auth/google/callback
```

**Note:** You can test email/password authentication without Google OAuth setup.

### Step 3: Start the Backend

```bash
cd backend
python start.py
```

**Expected output:**
```
🏗️  Multi-Agent Builder App (MABA) Backend
==================================================
✅ Python 3.x detected
📦 Installing dependencies...
✅ Dependencies installed successfully
✅ Database initialized successfully
🚀 Starting MABA Backend Server...
📡 API will be available at: http://localhost:8001
```

**Verify backend is running:**
- Open http://localhost:8001/docs in your browser
- You should see the API documentation
- Look for `/api/auth` endpoints

### Step 4: Install Frontend Dependencies

Open a **new terminal** window:

```bash
cd gui
npm install
```

**Expected output:**
```
added 150 packages, and audited 151 packages
```

### Step 5: Set Up Frontend Environment

Create or update `gui/.env` file:

```env
VITE_API_BASE_URL=http://localhost:8001

# Optional: Google OAuth (can test without this first)
# VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

**Note:** If you don't set `VITE_GOOGLE_CLIENT_ID`, the Google sign-in button will show an error, but email/password auth will still work.

### Step 6: Start the Frontend

```bash
cd gui
npm run dev
```

**Expected output:**
```
  VITE v6.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

## 🧪 Testing Authentication

### Test 0: Default Account (Quick Start!)

A default test account is automatically created when you start the backend:

**Default Credentials:**
- Email: `admin@maba.test`
- Password: `password`

**Quick Test:**
1. Open http://localhost:3000 (or your frontend port)
2. Login with the default credentials above
3. ✅ You should be logged in immediately!

**Note:** The default account is created automatically on first database initialization.

### Test 1: User Registration (Email/Password)

1. **Open the app:** http://localhost:5173
2. **You should see:** Login page (since you're not authenticated)
3. **Click:** "Don't have an account? Sign up"
4. **Fill in the form:**
   - Name: `Test User`
   - Email: `test@example.com`
   - Password: `password123` (minimum 6 characters)
5. **Click:** "Sign Up"

**Expected result:**
- ✅ You're automatically logged in
- ✅ You see the main dashboard
- ✅ Your name appears in the sidebar
- ✅ You can navigate to different sections

**Verify in backend:**
- Check `backend/maba.db` - a new user should be created
- Or check API: http://localhost:8001/api/auth/me (with token)

### Test 2: User Login (Email/Password)

**Option A: Login with Default Account**
1. **Logout first:** Click "Profile" in sidebar → Click "Logout"
2. **You should see:** Login page again
3. **Fill in:**
   - Email: `admin@maba.test`
   - Password: `password`
4. **Click:** "Sign In"

**Expected result:**
- ✅ You're logged in successfully
- ✅ Dashboard appears

**Option B: Login with Created Account**
1. **Logout first:** Click "Profile" in sidebar → Click "Logout"
2. **Fill in:**
   - Email: `test@example.com`
   - Password: `password123`
3. **Click:** "Sign In"

**Expected result:**
- ✅ You're logged in successfully
- ✅ Dashboard appears

### Test 3: Invalid Login Attempts

1. **Try wrong password:**
   - Email: `test@example.com`
   - Password: `wrongpassword`
   - Click "Sign In"

**Expected result:**
- ❌ Error message: "Incorrect email or password"

2. **Try non-existent email:**
   - Email: `nonexistent@example.com`
   - Password: `anypassword`
   - Click "Sign In"

**Expected result:**
- ❌ Error message: "Incorrect email or password"

### Test 4: Profile Management

1. **Navigate to Profile:**
   - Click "Profile" in the sidebar
2. **View profile:**
   - ✅ Your email is displayed (read-only)
   - ✅ Your name is displayed
   - ✅ Account status shows "Active"
3. **Edit profile:**
   - Click "Edit" next to your name
   - Change name to: `Updated Name`
   - Click "Save"

**Expected result:**
- ✅ Success message appears
- ✅ Name is updated
- ✅ Updated name appears in sidebar

### Test 5: Token Persistence

1. **Refresh the page** (F5 or Ctrl+R)
2. **Expected result:**
   - ✅ You remain logged in
   - ✅ No redirect to login page
   - ✅ Your session persists

**How it works:**
- Token is stored in `localStorage`
- Token is automatically included in API requests
- Token is verified on page load

### Test 6: Logout

1. **Click "Profile" in sidebar**
2. **Click "Logout" button**
3. **Expected result:**
   - ✅ You're redirected to login page
   - ✅ Token is removed from storage
   - ✅ You can't access protected routes

## 🔐 Testing Google OAuth (Optional)

### Prerequisites for Google OAuth

1. **Get Google Client ID:**
   - Go to https://console.cloud.google.com/
   - Create OAuth 2.0 credentials
   - Copy the Client ID

2. **Update environment files:**

   **Backend `.env`:**
   ```env
   GOOGLE_CLIENT_ID=your-client-id-here
   GOOGLE_CLIENT_SECRET=your-client-secret-here
   ```

   **Frontend `.env`:**
   ```env
   VITE_GOOGLE_CLIENT_ID=your-client-id-here
   ```

3. **Restart both servers** after updating `.env` files

### Test Google Sign-In

1. **Open login page**
2. **Click the Google sign-in button**
3. **Select your Google account**
4. **Grant permissions**

**Expected result:**
- ✅ You're automatically logged in
- ✅ Your Google profile picture appears in sidebar
- ✅ Your Google name is used
- ✅ New user is created in database (if first time)

## 🐛 Troubleshooting

### Issue: "Could not validate credentials"

**Solution:**
- Token may have expired (default: 30 minutes)
- Logout and login again
- Check that `SECRET_KEY` is set in backend `.env`

### Issue: "Google sign-in not working"

**Possible causes:**
1. **Google Client ID not set:**
   - Check `VITE_GOOGLE_CLIENT_ID` in `gui/.env`
   - Check `GOOGLE_CLIENT_ID` in `backend/.env`
   - Restart both servers

2. **Authorized origins not configured:**
   - In Google Cloud Console, add `http://localhost:5173` to authorized origins
   - Wait a few minutes for changes to propagate

3. **Browser console errors:**
   - Open browser DevTools (F12)
   - Check Console tab for errors
   - Common error: "Invalid client ID"

### Issue: "Database errors"

**Solution:**
- Ensure `backend/maba.db` file exists
- Check file permissions (should be writable)
- Restart backend server

### Issue: "CORS errors"

**Solution:**
- Check that backend is running on port 8001
- Check that frontend is connecting to correct URL
- Verify `VITE_API_BASE_URL` in `gui/.env`

### Issue: "Module not found" errors

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd gui
npm install
```

## ✅ Verification Checklist

Use this checklist to verify everything is working:

- [ ] Backend starts without errors
- [ ] Frontend starts without errors
- [ ] Login page appears when not authenticated
- [ ] Can register new user with email/password
- [ ] Can login with email/password
- [ ] Invalid credentials show error message
- [ ] Profile page shows user information
- [ ] Can edit profile name
- [ ] Logout works correctly
- [ ] Token persists after page refresh
- [ ] Protected routes require authentication
- [ ] (Optional) Google sign-in works

## 📊 Testing API Endpoints Directly

You can test the API endpoints directly using the Swagger UI:

1. **Open:** http://localhost:8001/docs
2. **Test endpoints:**

   **POST /api/auth/signup**
   ```json
   {
     "email": "test2@example.com",
     "name": "Test User 2",
     "password": "password123"
   }
   ```

   **POST /api/auth/login**
   - Click "Authorize" button
   - Use form data:
     - username: `test@example.com`
     - password: `password123`

   **GET /api/auth/me**
   - Click "Authorize"
   - Enter token: `Bearer <your-token>`
   - Click "Authorize"
   - Click "Try it out"

## 🎯 Next Steps

After testing authentication:

1. **Test protected routes:** Try accessing API endpoints without token
2. **Test token expiration:** Wait 30+ minutes and try to use the app
3. **Test multiple users:** Create several test accounts
4. **Test profile updates:** Update name, verify changes persist
5. **Test logout:** Verify token is cleared and routes are protected

## 📝 Notes

- **Development tokens:** Tokens expire after 30 minutes (configurable)
- **Database:** Users are stored in SQLite database (`maba.db`)
- **Security:** Never commit `.env` files with real credentials
- **Production:** Use strong `SECRET_KEY` and HTTPS in production

---

**Happy Testing! 🎉**

If you encounter any issues, check the browser console (F12) and backend terminal for error messages.

