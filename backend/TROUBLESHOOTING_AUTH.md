# 🔧 Authentication Troubleshooting Guide

## Common Startup Errors

### Error: "Could not create default user"

**Symptoms:**
- Backend starts but default user is not created
- Warning message about bcrypt or password hashing

**Solutions:**

1. **Install/Update bcrypt:**
   ```bash
   pip install --upgrade bcrypt passlib
   ```

2. **Check bcrypt version:**
   ```bash
   pip show bcrypt
   ```
   - If version is < 4.0, update: `pip install --upgrade bcrypt`

3. **Manual user creation:**
   ```bash
   cd backend
   python scripts/create_default_user.py
   ```

### Error: "Module 'bcrypt' has no attribute '__about__'"

**Cause:** Version compatibility issue between passlib and bcrypt

**Solution:**
```bash
pip install --upgrade passlib[bcrypt] bcrypt
```

### Error: "Circular import" or "ImportError"

**Symptoms:**
- Error during database initialization
- Import errors related to auth_service

**Solution:**
- The code has been updated to avoid circular imports
- If you still see this, try:
  ```bash
  # Delete Python cache
  find . -type d -name __pycache__ -exec rm -r {} +
  # Or on Windows:
  # Remove __pycache__ folders manually
  
  # Restart backend
  python start.py
  ```

### Error: "SECRET_KEY not set"

**Symptoms:**
- JWT token errors
- Authentication fails

**Solution:**
1. Create or update `backend/.env`:
   ```env
   SECRET_KEY=your-secret-key-here-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

2. Generate a secure key:
   ```python
   import secrets
   print(secrets.token_urlsafe(32))
   ```

### Error: "Database locked" or "SQLite errors"

**Symptoms:**
- Database initialization fails
- Permission errors

**Solutions:**

1. **Check file permissions:**
   - Ensure `maba.db` is writable
   - On Windows: Right-click → Properties → Security → Allow write

2. **Delete and recreate database:**
   ```bash
   # Backup if needed
   cp maba.db maba.db.backup
   
   # Delete database
   rm maba.db  # or del maba.db on Windows
   
   # Restart backend (will recreate)
   python start.py
   ```

3. **Check if database is in use:**
   - Close any database viewers
   - Stop other instances of the backend

### Error: "Table 'users' already exists"

**Symptoms:**
- Database migration errors
- User table conflicts

**Solution:**
This is usually not an error - the table already exists. If you need to reset:
```bash
# Delete database
rm maba.db  # or del maba.db on Windows

# Restart backend
python start.py
```

## Testing Default User

### Check if default user exists:

```bash
cd backend
python -c "from database.models import SessionLocal, User; db = SessionLocal(); user = db.query(User).filter(User.email == 'admin@maba.test').first(); print('User exists!' if user else 'User not found'); db.close()"
```

### Manually create default user:

```bash
cd backend
python scripts/create_default_user.py
```

## Verification Steps

1. **Check backend starts:**
   ```bash
   cd backend
   python start.py
   ```
   - Should see: "✅ Database initialized successfully"
   - Should see: "🔐 Default test account available"

2. **Check database:**
   - File `maba.db` should exist in `backend/` directory
   - Should be readable/writable

3. **Test authentication:**
   - Start frontend
   - Try logging in with: `admin@maba.test` / `password`

## Still Having Issues?

1. **Check Python version:**
   ```bash
   python --version
   ```
   - Need Python 3.8+

2. **Reinstall dependencies:**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **Check logs:**
   - Backend terminal shows detailed errors
   - Check for specific error messages

4. **Clean install:**
   ```bash
   # Remove virtual environment (if using)
   # Remove __pycache__ folders
   # Reinstall dependencies
   pip install --upgrade -r requirements.txt
   ```

---

**If errors persist, check the specific error message in the backend terminal output.**

