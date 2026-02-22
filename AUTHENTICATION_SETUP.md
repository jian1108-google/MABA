# Authentication Setup Guide

This guide will help you set up user authentication with Google OAuth for the MABA application.

## Features

- ✅ User registration with email and password
- ✅ User login with email and password
- ✅ Google OAuth sign-in
- ✅ User profile management
- ✅ JWT token-based authentication
- ✅ Protected routes

## Backend Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

The following packages are required for authentication:
- `python-jose[cryptography]` - JWT token handling
- `passlib[bcrypt]` - Password hashing
- `authlib` - OAuth support
- `bcrypt` - Password hashing algorithm

### 2. Configure Environment Variables

Create a `.env` file in the `backend` directory (or update your existing one):

```env
# Security
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Google OAuth Configuration
GOOGLE_CLIENT_ID=your-google-client-id-here
GOOGLE_CLIENT_SECRET=your-google-client-secret-here
GOOGLE_REDIRECT_URI=http://localhost:8001/api/auth/google/callback
```

**Important:** Generate a strong `SECRET_KEY` for production. You can use:
```python
import secrets
print(secrets.token_urlsafe(32))
```

### 3. Database Migration

The User model will be automatically created when you start the backend. The database will include a new `users` table with the following fields:
- `id` - Primary key
- `email` - Unique email address
- `name` - User's full name
- `picture` - Profile picture URL (from Google)
- `google_id` - Google user ID (for OAuth users)
- `password_hash` - Hashed password (for email/password users)
- `is_active` - Account status
- `created_at` - Account creation timestamp
- `updated_at` - Last update timestamp

## Frontend Setup

### 1. Install Dependencies

```bash
cd gui
npm install
```

The following package is required:
- `@react-oauth/google` - Google OAuth React component

### 2. Configure Environment Variables

Create a `.env` file in the `gui` directory (or update your existing one):

```env
VITE_API_BASE_URL=http://localhost:8001
VITE_GOOGLE_CLIENT_ID=your-google-client-id-here
```

**Note:** The `VITE_GOOGLE_CLIENT_ID` should be the same as `GOOGLE_CLIENT_ID` in your backend `.env` file.

## Google OAuth Setup

### 1. Create Google OAuth Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the **Google+ API** (or **Google Identity Services**)
4. Go to **APIs & Services** > **Credentials**
5. Click **Create Credentials** > **OAuth client ID**
6. Choose **Web application**
7. Add authorized JavaScript origins:
   - `http://localhost:5173` (Vite dev server)
   - `http://localhost:3000` (if using different port)
8. Add authorized redirect URIs:
   - `http://localhost:5173` (for frontend)
   - `http://localhost:8001/api/auth/google/callback` (for backend)
9. Copy the **Client ID** and **Client Secret**

### 2. Update Environment Variables

Add the Client ID to both:
- Backend `.env`: `GOOGLE_CLIENT_ID=your-client-id`
- Frontend `.env`: `VITE_GOOGLE_CLIENT_ID=your-client-id`

Add the Client Secret to:
- Backend `.env`: `GOOGLE_CLIENT_SECRET=your-client-secret`

## Running the Application

### 1. Start the Backend

```bash
cd backend
python start.py
```

The backend will start on `http://localhost:8001`

### 2. Start the Frontend

```bash
cd gui
npm run dev
```

The frontend will start on `http://localhost:5173` (or another port if 5173 is busy)

## Usage

### User Registration

1. Navigate to the login page (shown automatically if not logged in)
2. Click "Don't have an account? Sign up"
3. Fill in:
   - Full Name
   - Email
   - Password (minimum 6 characters)
4. Click "Sign Up"

### User Login

1. Enter your email and password
2. Click "Sign In"

### Google Sign-In

1. Click the Google sign-in button on the login page
2. Select your Google account
3. Grant permissions if prompted
4. You'll be automatically logged in

### Profile Management

1. After logging in, click "Profile" in the sidebar
2. View your profile information
3. Click "Edit" to update your name
4. Click "Logout" to sign out

## API Endpoints

### Authentication Endpoints

- `POST /api/auth/signup` - Register a new user
- `POST /api/auth/login` - Login with email/password
- `POST /api/auth/google` - Authenticate with Google OAuth
- `GET /api/auth/me` - Get current user information
- `PUT /api/auth/profile` - Update user profile
- `GET /api/auth/verify` - Verify JWT token

### Protected Routes

All other API endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

The frontend automatically includes the token in all API requests.

## Security Notes

1. **Never commit `.env` files** - They contain sensitive information
2. **Use strong SECRET_KEY** - Generate a random, secure key for production
3. **HTTPS in production** - Always use HTTPS for OAuth in production
4. **Token expiration** - Tokens expire after 30 minutes (configurable)
5. **Password requirements** - Consider adding password strength requirements

## Troubleshooting

### Google Sign-In Not Working

1. Verify `VITE_GOOGLE_CLIENT_ID` is set in frontend `.env`
2. Verify `GOOGLE_CLIENT_ID` is set in backend `.env`
3. Check that the authorized origins match your frontend URL
4. Check browser console for errors

### Token Verification Fails

1. Check that `SECRET_KEY` is set in backend `.env`
2. Verify token hasn't expired (default: 30 minutes)
3. Check that token is being sent in Authorization header

### Database Errors

1. Ensure the database file exists (`maba.db`)
2. Check that SQLite has write permissions
3. Verify database models are created (restart backend)

## Next Steps

- Add password reset functionality
- Add email verification
- Implement role-based access control (RBAC)
- Add two-factor authentication (2FA)
- Add session management
- Implement refresh tokens

