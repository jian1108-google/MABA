# Update to Gemini 3

Your `.env` file currently has `GEMINI_MODEL=gemini-2.0-flash-exp`. To use Gemini 3, update it:

## Quick Fix:

1. **Open your `.env` file** in the `backend/` directory

2. **Find this line:**
   ```
   GEMINI_MODEL=gemini-2.0-flash-exp
   ```

3. **Change it to:**
   ```
   GEMINI_MODEL=gemini-3-pro-preview
   ```

4. **Save the file**

5. **Restart your backend server** (stop and start it again)

6. **Verify** by checking:
   ```
   http://localhost:8001/api/contractor-intelligence/status
   ```
   
   You should see: `"gemini_model": "gemini-3-pro-preview"`

## Alternative Gemini 3 Models:

If `gemini-3-pro-preview` doesn't work, try:
- `GEMINI_MODEL=gemini-3.0-flash`
- `GEMINI_MODEL=gemini-3.0-pro`

## Your `.env` file should look like:

```env
GEMINI_API_KEY=your_actual_api_key_here
GEMINI_MODEL=gemini-3-pro-preview
```

## After Updating:

The system will automatically use Gemini 3 Pro. If it's not available, it will fall back to `gemini-1.5-flash` automatically.

