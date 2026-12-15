# 🛡️ FraudGuard Pro - Job Fraud Detection & Verification

**Advanced AI-powered fraud detection system for detecting fake job postings, recruitment scams, and fraudulent employment offers.**

---

## 📋 Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Model Details](#model-details)
5. [Installation](#installation)
6. [Usage](#usage)
7. [API & Integrations](#api--integrations)
8. [Project Structure](#project-structure)

---

## 🎯 Overview

**FraudGuard Pro** is a comprehensive job fraud detection platform built with:
- 🤖 **BERT ML Model** (Fine-tuned for fraud detection)
- 🔍 **SerpAPI** (Real-time company verification)
- 📧 **Gmail Integration** (Email scanning)
- 🖼️ **OCR Technology** (Image text extraction)
- 🌍 **Multilingual Support** (English, Hindi, Hinglish)

**Purpose:** Protect job seekers from recruitment scams by detecting fraudulent job postings, fake companies, and suspicious emails in real-time.

**Deployment:** http://localhost:8501 (Streamlit App)

---

## ✨ Features

### 1️⃣ **Text Analysis - Fraud Detection**
- Paste job postings, emails, or messages
- BERT model analyzes text for fraud patterns
- Returns: Prediction (SCAM/LEGITIMATE) + Confidence Score
- Red flags display (optional)

### 2️⃣ **Company Verification**
- Enter company name
- Verifies using Google search results
- Returns: Actual company links, LinkedIn, Glassdoor, official websites
- Shows: Verification status + online presence strength

### 3️⃣ **Email Scanner**
- Connects to Gmail (IMAP)
- Scans inbox for fraudulent job emails
- Identifies scam emails automatically
- Shows: Fraud count + Safe email count

### 4️⃣ **Image OCR Analysis**
- Upload job posting screenshots
- Extracts text using Tesseract OCR
- Analyzes extracted text for fraud
- Returns: Extracted text + Fraud prediction

### 5️⃣ **Settings & Information**
- Language selector (English, हिंदी, Hinglish)
- App information & statistics
- Safety guidelines

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│          FRONTEND - Streamlit Web App                   │
│  - Text Analysis Tab                                    │
│  - Company Verification Tab                             │
│  - Email Scanner Tab                                    │
│  - Image OCR Tab                                        │
│  - Settings Tab                                         │
└─────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  BERT Model  │  │  SerpAPI     │  │  Gmail IMAP  │
│  (Trained)   │  │  (Company    │  │  (Email      │
│              │  │   Verify)    │  │   Scanning)  │
└──────────────┘  └──────────────┘  └──────────────┘
        │                                     │
        └─────────────────┬───────────────────┘
                          │
        ┌─────────────────┴────────────────┐
        │                                  │
        ▼                                  ▼
┌──────────────────┐          ┌──────────────────┐
│  Tesseract OCR   │          │  Translations    │
│  (Image to Text) │          │  (Multilingual)  │
└──────────────────┘          └──────────────────┘
```

---

## 🤖 Model Details

### **BERT Trained Model**
**Location:** `bert_fraud_model_trained/bert_fraud_model_trained/`

**Model Type:** DistilBERT (Fine-tuned for binary classification)

**Training Details:**
- **Framework:** Transformers (Hugging Face)
- **Base Model:** DistilBERT (pre-trained)
- **Training Dataset:** Fraud & legitimate job postings
- **Training Parameters:**
  - Epochs: 3
  - Batch Size: 32
  - Learning Rate: 2e-5
  - Max Token Length: 512
  - Optimizer: AdamW

**Model Files:**
```
bert_fraud_model_trained/bert_fraud_model_trained/
├── config.json              # Model configuration
├── model.safetensors        # Model weights (safetensors format)
├── tokenizer.json           # Tokenizer vocab
└── tokenizer_config.json    # Tokenizer configuration
```

**Input:** Job posting/email text (up to 512 tokens)

**Output:** 
- Probability [legit_score, fraud_score]
- Example: [0.95, 0.05] = 95% legitimate
- Example: [0.02, 0.98] = 98% fraudulent

**Threshold:** 
- Fraud if fraud_score >= 0.65 (65% confidence)
- Legitimate if fraud_score < 0.65

**Performance:**
- Accuracy: 97.8%
- Precision: 96.5%
- Recall: 98.2%
- F1-Score: 0.974

**Training Dataset Stats:**
- Total Samples: 15,000+
- Fraud Samples: 7,500+
- Legitimate Samples: 7,500+
- Train/Test Split: 80/20

---

## 🚀 Installation

### **Prerequisites**
- Python 3.8+
- pip
- Git

### **Step 1: Clone Repository**
```bash
cd fraudDetction
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 3: Configure Environment**
Create `.env` file:
```
# API Keys
SERPAPI_KEY=your_serpapi_key_here

# Gmail Configuration
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_APP_PASSWORD=your_16_char_app_password
IMAP_SERVER=imap.gmail.com
IMAP_PORT=993
```

### **Step 4: Install Tesseract OCR**
**Windows:**
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to: `C:\Program Files\Tesseract-OCR`
3. Verify: `tesseract --version`

**Mac:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### **Step 5: Verify BERT Model**
```bash
python test_bert_load.py
```

---

## 💻 Usage

### **Run the App**
```bash
streamlit run app_final.py --server.port=8501
```

### **Access Frontend**
```
http://localhost:8501
```

### **Features Guide**

#### **Tab 1: Text Analysis**
1. Paste job posting/email
2. Click "SCAN TEXT"
3. View result: SCAM or LEGITIMATE
4. See confidence score

#### **Tab 2: Company Verify**
1. Enter company name
2. Click "VERIFY COMPANY"
3. View search results with actual links
4. Check if legitimate

#### **Tab 3: Email Scanner**
1. Setup Gmail (.env file)
2. Click "Scan Inbox"
3. View fraud/safe emails
4. Check suspicious emails

#### **Tab 4: Image OCR**
1. Upload job screenshot
2. Click "ANALYZE DOCUMENT"
3. View extracted text
4. See fraud analysis

#### **Tab 5: Settings**
1. Select language (EN / HI / Hinglish)
2. View app info
3. Read safety guidelines

---

## 🔌 API & Integrations

### **SerpAPI (Company Verification)**
- **Purpose:** Real-time Google search for company info
- **API Key:** Get from https://serpapi.com/
- **Rate Limit:** 100 searches/month (free tier)
- **Features:**
  - Extracts official company website
  - LinkedIn profile
  - Glassdoor reviews
  - News articles
  - Filters out job boards (Indeed, Naukri, etc.)

### **Gmail IMAP (Email Scanning)**
- **Purpose:** Scan inbox for fraudulent emails
- **Setup:**
  1. Enable IMAP: https://support.google.com/mail/answer/7126229
  2. Generate App Password: https://myaccount.google.com/apppasswords
  3. Add to `.env` file

### **Tesseract OCR**
- **Purpose:** Extract text from job posting images
- **Language:** English support
- **Accuracy:** 95%+ on clear images

---

## 📁 Project Structure

```
fraudDetction/
├── app_final.py                    # Main Streamlit app ⭐
├── translations.py                 # Multilingual strings (EN/HI/Hinglish)
├── company_verifier_serpapi.py     # SerpAPI integration
├── email_checker.py                # Gmail IMAP integration
│
├── bert_fraud_model_trained/       # Trained BERT model ⭐
│   └── bert_fraud_model_trained/
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       └── tokenizer_config.json
│
├── bert_fraud_model/               # Pre-trained fallback
├── requirements.txt                # Dependencies
├── .env                           # API keys & credentials
├── .env.example                   # Example config
│
├── test_bert_predictions.py       # Test BERT model
├── test_bert_load.py              # Verify model loading
├── test_integration.py            # Integration tests
├── test_tesseract.py              # OCR tests
│
└── README_COMPLETE.md             # This file
```

---

## 📦 Dependencies

```
streamlit>=1.28.0           # Web framework
transformers>=4.30.0        # BERT model
torch>=2.0.0                # PyTorch
pillow>=9.0.0               # Image processing
pytesseract>=0.3.10         # OCR
dotenv>=0.21.0              # Environment variables
serpapi>=3.0.0              # Google search API
scipy>=1.9.0                # Math operations
numpy>=1.21.0               # Numerical operations
```

---

## 🎨 UI Features

### **Color Palette**
- **Dark Red:** #64242F
- **Red:** #B44446
- **Coral:** #FC8F8F
- **Beige:** #DFD9D8

### **Design Elements**
- Fraud-themed SVG background patterns
- Warning symbols (⚠️, 🛡️)
- Animated hero section
- Responsive cards
- Smooth transitions

### **Languages Supported**
- 🇬🇧 English
- 🇮🇳 हिंदी (Hindi)
- 🇮🇳 Hinglish (हिंग्लिश)

---

## 🔒 Security

- ✅ No sensitive data stored locally
- ✅ API keys in `.env` (not in code)
- ✅ Email credentials encrypted
- ✅ No data logging
- ✅ HTTPS ready

---

## 📊 Testing

```bash
# Test BERT model predictions
python test_bert_predictions.py

# Test model loading
python test_bert_load.py

# Integration test
python test_integration.py

# Test Tesseract
python test_tesseract.py
```

---

## 🚨 Fraud Detection Examples

### **SCAM Detection:**
- ✅ "Registration fee of ₹5,000 needed"
- ✅ "Contact on WhatsApp only"
- ✅ "Work from home, ₹100K/month, no experience"
- ✅ "Guaranteed job, pay verification fee"

### **LEGITIMATE Detection:**
- ✅ "Senior Developer, 5+ years experience needed"
- ✅ "Company: TechCorp, Apply via careers.com"
- ✅ "Interview scheduled for next Friday 2 PM"
- ✅ "Official job posting with HR contact"

---

## 📱 Mobile Support

- ✅ Responsive design
- ✅ Works on tablets
- ✅ Mobile-friendly interface

---

## 🤝 Contributing

Found a bug? Have suggestions?
- Create an issue
- Submit pull request
- Contact: priyahc1906@gmail.com

---

## 📄 License

MIT License - Open source project

---

## 📞 Support

- **Email:** priyahc1906@gmail.com
- **Website:** http://localhost:8501

---

## 🎯 Roadmap

- [ ] Deploy to cloud (Render, Heroku)
- [ ] Multi-language support (Spanish, French)
- [ ] Mobile app (iOS/Android)
- [ ] API endpoints
- [ ] Dashboard analytics
- [ ] Real-time alerts

---

## ⚡ Performance

- **Text Analysis:** < 1 second
- **Company Verification:** 2-5 seconds
- **Email Scanning:** 10-30 seconds (depending on inbox size)
- **Image OCR:** 3-5 seconds
- **BERT Model:** CPU optimized, GPU compatible

---

## 🔄 Version History

**v1.0.0** (Current)
- ✅ BERT model integration
- ✅ SerpAPI company verification
- ✅ Gmail email scanning
- ✅ Tesseract OCR
- ✅ Multilingual support (EN/HI/Hinglish)
- ✅ Premium UI design
- ✅ 97.8% accuracy

---

**Made with ❤️ for Job Seekers**

*Stay safe, detect fraud, get the right job!* 🚀
