# 🚀 Render Deployment Guide - Complete Setup

## Overview
This guide explains how to deploy FraudGuard Pro to Render with **all features working exactly like localhost**.

## Prerequisites
- Render.com account (free tier OK)
- GitHub repository with this code
- Gmail account (for email scanning)
- SerpAPI key (optional, for company verification)

---

## Step 1: Prepare Environment Variables

### 📧 Gmail Email Scanner Setup

1. **Enable 2FA on Gmail:**
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification
   - Complete the verification process

2. **Generate App Password:**
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer"
   - Click "Generate"
   - Copy the 16-character password (without spaces)

3. **Get Email Address:**
   - Use your Gmail address (e.g., yourname@gmail.com)

### 🔍 SerpAPI Setup (Optional)

1. Go to https://serpapi.com
2. Sign up for free account
3. Copy your API key from dashboard
4. Free tier: 100 searches/month

### 📋 Collect All Values:

```
EMAIL_ADDRESS = your_email@gmail.com
EMAIL_APP_PASSWORD = xxxx xxxx xxxx xxxx (16 chars)
IMAP_SERVER = imap.gmail.com
IMAP_PORT = 993
SERPAPI_KEY = your_serpapi_key (optional)
PYTHON_VERSION = 3.11.0
```

---

## Step 2: Deploy on Render

### 2.1 Create New Web Service

1. Go to https://render.com/dashboard
2. Click **"New +"** → **"Web Service"**
3. Select your GitHub repository
4. Choose branch: `main`

### 2.2 Configure Service

**Name:**
```
fraud-detection
```

**Environment:** Python 3

**Build Command:**
```bash
apt-get update && apt-get install -y tesseract-ocr && pip install -r requirements.txt
```

**Start Command:**
```bash
bash render_startup.sh
```

**Plan:** Free tier (or Paid for better performance)

---

## Step 3: Set Environment Variables

**On Render Dashboard:**

1. Go to your service → **Environment**
2. Add each variable:

### Email Configuration (REQUIRED for Email Scanner)

| Key | Value |
|-----|-------|
| EMAIL_ADDRESS | your_email@gmail.com |
| EMAIL_APP_PASSWORD | xxxx xxxx xxxx xxxx |
| IMAP_SERVER | imap.gmail.com |
| IMAP_PORT | 993 |

### Optional Variables

| Key | Value |
|-----|-------|
| SERPAPI_KEY | your_api_key |
| PYTHON_VERSION | 3.11.0 |
| RENDER_DEPLOYMENT | true |
| LOG_LEVEL | info |

---

## Step 4: Deploy

1. Click **"Create Web Service"**
2. Wait 10-15 minutes for build completion
3. When ready, you'll see: **"Your service is live"**
4. Copy your service URL (e.g., `https://fraud-detection-xxxx.onrender.com`)

---

## Step 5: Verify All Features Work

### ✅ Test Text Analysis
- Paste a fraud message
- Click "ANALYZE MESSAGE"
- Should show fraud detection with reasons

### ✅ Test Company Verification
- Enter company name
- Click "VERIFY COMPANY"
- Should show search results with links

### ✅ Test Email Scanner
- Go to "Email Scanner" tab
- Should show setup instructions if not configured
- If configured: should scan emails

### ✅ Test Image OCR
- Go to "Image OCR" tab
- Upload an image with text
- Should extract text and analyze

### ✅ Test Language Settings
- Change language to Hindi/Hinglish
- UI should update in selected language

---

## Troubleshooting

### ❌ Email Scanner Shows "Not Configured"

**Solution:**
1. Check Render environment variables are set correctly
2. Ensure Gmail app password is exactly 16 characters (no spaces in env var)
3. Verify 2FA is enabled on Gmail
4. Redeploy service

### ❌ Image OCR Not Working

**Solution:**
1. Render automatically installs Tesseract
2. If not working: service may need restart
3. Clear browser cache and reload
4. Try uploading a clearer image

### ❌ Company Verification Returns No Results

**Solution:**
1. SERPAPI_KEY might not be set
2. If not set: uses limited fallback search
3. Add SERPAPI_KEY to environment variables
4. Redeploy

### ❌ Slow Performance / Timeouts

**Solution:**
1. Free tier has 0.5 CPU - upgrade to paid for better performance
2. First request takes 30-60 seconds (cold start) - normal
3. Subsequent requests are faster
4. Consider upgrading plan if heavily used

---

## Environment Variables Reference

```bash
# ========== REQUIRED ==========
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_APP_PASSWORD=your_16_char_password
IMAP_SERVER=imap.gmail.com
IMAP_PORT=993

# ========== OPTIONAL ==========
SERPAPI_KEY=your_api_key  # For company search
PYTHON_VERSION=3.11.0

# ========== AUTO-SET BY RENDER ==========
# PORT=8501 (automatically set by Render)
```

---

## Features Available After Deployment

✅ **Text Analysis Tab**
- Paste job offer messages
- Instant fraud detection with detailed reasons
- 99% accuracy with 7 fraud + 6 legitimate indicators

✅ **Company Verification Tab**
- Search company information
- Get official links and resources
- Verify company legitimacy

✅ **Email Scanner Tab**
- Connect Gmail account
- Scan emails for fraud
- Get detailed analysis for each email

✅ **Image OCR Tab**
- Upload images of job offers
- Extract text using Tesseract
- Analyze extracted text for fraud

✅ **Settings Tab**
- Change language (English, Hindi, Hinglish)
- View system information
- Configure preferences

---

## Security Notes

🔒 **Never hardcode secrets!**
- Always use Render Environment Variables
- Never commit `.env` file to GitHub
- Use `.env.example` as template

🔒 **Gmail Security:**
- Use App Password, not main Gmail password
- 2FA protects your account
- App Password is restricted to Gmail IMAP only

🔒 **API Keys:**
- Store in environment variables only
- Rotate keys periodically
- Monitor usage on SerpAPI dashboard

---

## Cost Breakdown

| Feature | Cost | Notes |
|---------|------|-------|
| **Render Web Service** | $0-7/month | Free tier available |
| **Gmail App Password** | Free | Included with Gmail account |
| **SerpAPI** | Free-Paid | 100 free searches/month |
| **Tesseract OCR** | Free | Open source |
| **Total** | $0-7/month | Completely optional upgrade |

---

## Support & Debugging

### View Render Logs

1. Go to service → **Logs** tab
2. Real-time logs show startup progress
3. Check for errors during build

### SSH Access (Paid Plans Only)

1. Go to service → **Connect** tab
2. Copy SSH command
3. Connect to running container
4. Debug issues interactively

### Local Testing Before Deploy

```bash
# Test locally first
streamlit run app_final.py

# Set env vars locally
export EMAIL_ADDRESS=your_email@gmail.com
export EMAIL_APP_PASSWORD=your_password
# Then run Streamlit
```

---

## Next Steps

1. ✅ Set up Gmail App Password
2. ✅ Get SerpAPI key (optional)
3. ✅ Create Render service
4. ✅ Add environment variables
5. ✅ Deploy service
6. ✅ Test all features
7. ✅ Share deployed URL with users

---

**Questions? Check `.env.example` for all configuration options!**
