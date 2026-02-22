# 🔐 Default Test Account

A default test account is automatically created when you initialize the database.

## Default Credentials

**Email:** `admin@maba.test`  
**Password:** `password`

## How It Works

The default user is automatically created when:
- You run `python backend/start.py` for the first time
- The database is initialized
- The user doesn't already exist

## Usage

### Option 1: Use the Default Account

1. Start the backend: `python backend/start.py`
2. Start the frontend: `npm run dev` (in gui directory)
3. Open the login page
4. Login with:
   - Email: `admin@maba.test`
   - Password: `password`

### Option 2: Create the Default Account Manually

If you need to recreate the default user:

```bash
cd backend
python scripts/create_default_user.py
```

## Security Notes

⚠️ **Important:** This default account is for **development and testing only**!

- The password is weak and publicly known
- Never use this account in production
- Change the password if deploying to a shared environment
- Consider disabling default user creation in production

## Disabling Default User Creation

To disable automatic default user creation, you can:

1. **Remove from database initialization:**
   - Edit `backend/database/models.py`
   - Remove or comment out the default user creation code in `create_tables()`

2. **Use environment variable:**
   - Add `CREATE_DEFAULT_USER=false` to `backend/.env`
   - Update the code to check this variable

## Customizing Default User

To change the default user credentials, edit `backend/database/models.py`:

```python
default_email = "your-email@example.com"
default_name = "Your Name"
default_password = "your-password"
```

Or modify `backend/scripts/create_default_user.py` and run it manually.

## Testing

You can test the default account by:

1. **Login test:**
   - Use credentials: `admin@maba.test` / `password`
   - Should successfully log in

2. **Profile test:**
   - Login with default account
   - Go to Profile page
   - Edit name and save
   - Changes should persist

3. **Multiple users:**
   - Create additional test accounts
   - Default account remains available

---

**Happy Testing! 🎉**

