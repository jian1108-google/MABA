# Gemini 3.0 Integration Setup Guide

This guide explains how to set up and use Google Gemini 3.0 with the MABA Construction Help Agent.

## 📋 Prerequisites

1. **Google AI Studio Account**
   - Sign up at: https://makersuite.google.com/app/apikey
   - Or use: https://aistudio.google.com/app/apikey

2. **Python 3.8+** (already installed)

## 🚀 Setup Steps

### Step 1: Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (starts with `AIza...`)

### Step 2: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

This will install:
- `google-generativeai` - Google's Gemini API SDK
- `Pillow` - For image processing

### Step 3: Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp env.example .env
   ```

2. Edit `.env` and add your Gemini API key:
   ```env
   GEMINI_API_KEY=AIzaSyYour_Actual_API_Key_Here
   GEMINI_MODEL=gemini-2.0-flash-exp
   ```

   **Available Models:**
   - `gemini-2.0-flash-exp` - Fast, experimental (recommended)
   - `gemini-1.5-pro` - More capable, slower
   - `gemini-1.5-flash` - Fast, balanced

### Step 4: Restart Backend

```bash
python start.py
```

You should see:
```
🚀 All agents initialized successfully!
```

## ✅ Verification

### Test 1: Check Gemini Service Status

The Construction Help Agent will automatically use Gemini if:
- API key is configured
- SDK is installed
- Service initializes successfully

### Test 2: Test Q&A Feature

1. Start the frontend: `cd gui && npm run dev`
2. Navigate to "Help & Q&A" page
3. Ask a construction question
4. Check the response - it should be powered by Gemini 3.0

### Test 3: Test Image Analysis

1. Upload a construction image
2. Ask a question about it
3. The image will be analyzed by Gemini Vision

## 🔧 How It Works

### Construction Help Agent Integration

The agent now uses Gemini 3.0 for:

1. **Question Answering** (`ask_question`)
   - Uses Gemini to generate comprehensive, expert-level answers
   - Includes step-by-step instructions
   - Provides safety notes and tool recommendations

2. **Image Analysis** (`analyze_image`, `ask_question_with_images`)
   - Uses Gemini Vision to analyze construction images
   - Detects construction elements, issues, and provides recommendations
   - Supports JPEG, PNG, and other image formats

### Fallback Behavior

If Gemini is not available (no API key, network issues, etc.):
- The agent automatically falls back to predefined responses
- No errors are shown to users
- System continues to function normally

## 📊 API Usage

### Text Generation

```python
from services.gemini_service import get_gemini_service

gemini = get_gemini_service()
result = gemini.generate_text(
    prompt="How do I install an electrical outlet?",
    system_instruction="You are a construction expert...",
    temperature=0.7
)
```

### Image Analysis

```python
with open("construction_image.jpg", "rb") as f:
    image_data = f.read()

result = gemini.analyze_image(
    image_data=image_data,
    prompt="Analyze this construction image for safety issues"
)
```

## 🛠️ Troubleshooting

### Issue: "Gemini service not available"

**Solutions:**
1. Check API key is set in `.env`
2. Verify API key is valid (not expired)
3. Check internet connection
4. Verify SDK is installed: `pip list | grep google-generativeai`

### Issue: "ImportError: No module named 'google.generativeai'"

**Solution:**
```bash
pip install google-generativeai Pillow
```

### Issue: API Rate Limits

**Solutions:**
1. Check your Google AI Studio quota
2. Implement rate limiting in your code
3. Use caching for repeated queries

### Issue: Image Analysis Not Working

**Solutions:**
1. Ensure image is in supported format (JPEG, PNG)
2. Check image size (max 20MB for Gemini)
3. Verify image data is properly encoded

## 🔐 Security Notes

1. **Never commit `.env` file** - It contains your API key
2. **Add `.env` to `.gitignore`** if not already there
3. **Rotate API keys** if exposed
4. **Use environment variables** in production

## 📈 Next Steps

### Optional Enhancements:

1. **Add Caching**
   - Cache common questions/answers
   - Reduce API calls and costs

2. **Add Rate Limiting**
   - Prevent API quota exhaustion
   - Implement request throttling

3. **Add Logging**
   - Track API usage
   - Monitor costs and performance

4. **Extend to Other Agents**
   - Contractor Intelligence Agent (for review analysis)
   - Material Intelligence Agent (for quality assessment)

## 📚 Resources

- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Gemini Python SDK](https://github.com/google/generative-ai-python)
- [Google AI Studio](https://aistudio.google.com/)

## ✅ Success Checklist

- [ ] Gemini API key obtained
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file configured with `GEMINI_API_KEY`
- [ ] Backend restarted successfully
- [ ] Q&A feature tested and working
- [ ] Image analysis tested and working

---

**Need Help?** Check the main README.md or open an issue on GitHub.

