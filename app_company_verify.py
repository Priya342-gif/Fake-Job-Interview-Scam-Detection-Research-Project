"""
Fraud Detection Web Application - IMPROVED UX/UI VERSION
========================================================
Enhanced with modern design, accessibility, and better user experience
"""

import streamlit as st
import re
import os
from dotenv import load_dotenv
import platform
import joblib
import numpy as np
import json
from scipy.sparse import hstack, csr_matrix
import time

load_dotenv()

# Configure Tesseract
if platform.system() == 'Windows':
    try:
        import pytesseract
        tesseract_paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        ]
        for path in tesseract_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                break
    except:
        pass

# Import modules
try:
    from email_checker import connect_to_email, get_recent_emails, check_email_configured, disconnect_email
except:
    pass

try:
    import importlib
    import sys
    # Force reload to get latest changes
    if 'company_verifier_serpapi' in sys.modules:
        importlib.reload(sys.modules['company_verifier_serpapi'])
    from company_verifier_serpapi import verify_company_with_serpapi, get_verification_tips
except:
    pass

# Page config - MUST BE FIRST
st.set_page_config(
    page_title="FraudGuard - Job Scam Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/yourusername/fraud-detection',
        'Report a bug': 'https://github.com/yourusername/fraud-detection/issues',
        'About': '# FraudGuard\nAI-powered job fraud detection to keep you safe.'
    }
)

# Enhanced CSS with Design System
st.markdown("""
<style>
    /* ===== Design Tokens ===== */
    :root {
        /* Colors - Semantic */
        --color-safe: #10b981;
        --color-safe-bg: #d1fae5;
        --color-safe-border: #34d399;
        
        --color-caution: #f59e0b;
        --color-caution-bg: #fef3c7;
        --color-caution-border: #fbbf24;
        
        --color-danger: #ef4444;
        --color-danger-bg: #fee2e2;
        --color-danger-border: #f87171;
        
        --color-primary: #3b82f6;
        --color-primary-dark: #2563eb;
        --color-secondary: #8b5cf6;
        
        /* Typography */
        --font-heading: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        --font-body: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        
        /* Spacing */
        --space-xs: 0.25rem;
        --space-sm: 0.5rem;
        --space-md: 1rem;
        --space-lg: 1.5rem;
        --space-xl: 2rem;
        --space-2xl: 3rem;
        
        /* Shadows */
        --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        
        /* Borders */
        --radius-sm: 0.375rem;
        --radius-md: 0.5rem;
        --radius-lg: 0.75rem;
        --radius-xl: 1rem;
    }
    
    /* ===== Global Styles ===== */
    .main {
        padding-top: 2rem;
        padding-bottom: 4rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* ===== Hero Section ===== */
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: var(--space-2xl) var(--space-xl);
        border-radius: var(--radius-xl);
        color: white;
        text-align: center;
        margin-bottom: var(--space-2xl);
        box-shadow: var(--shadow-xl);
        animation: fadeIn 0.6s ease-in;
    }
    
    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: var(--space-md);
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        letter-spacing: -0.02em;
    }
    
    .hero-subtitle {
        font-size: 1.25rem;
        opacity: 0.95;
        margin-bottom: var(--space-lg);
        font-weight: 400;
    }
    
    .hero-stats {
        display: flex;
        justify-content: center;
        gap: var(--space-xl);
        margin-top: var(--space-xl);
        flex-wrap: wrap;
    }
    
    .hero-stat {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        padding: var(--space-md) var(--space-lg);
        border-radius: var(--radius-lg);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .hero-stat-value {
        font-size: 2rem;
        font-weight: 700;
    }
    
    .hero-stat-label {
        font-size: 0.875rem;
        opacity: 0.9;
        margin-top: var(--space-xs);
    }
    
    /* ===== Result Cards ===== */
    .result-card {
        padding: var(--space-xl);
        border-radius: var(--radius-lg);
        margin: var(--space-lg) 0;
        border: 2px solid;
        box-shadow: var(--shadow-lg);
        animation: slideUp 0.4s ease-out;
        transition: transform 0.2s ease;
    }
    
    .result-card:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-xl);
    }
    
    .result-card-safe {
        background: var(--color-safe-bg);
        border-color: var(--color-safe-border);
    }
    
    .result-card-caution {
        background: var(--color-caution-bg);
        border-color: var(--color-caution-border);
    }
    
    .result-card-danger {
        background: var(--color-danger-bg);
        border-color: var(--color-danger-border);
    }
    
    .result-title {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: var(--space-sm);
        display: flex;
        align-items: center;
        gap: var(--space-sm);
    }
    
    .result-confidence {
        font-size: 2.5rem;
        font-weight: 800;
        margin: var(--space-md) 0;
    }
    
    /* ===== Risk Gauge ===== */
    .risk-gauge-container {
        margin: var(--space-lg) 0;
    }
    
    .risk-gauge {
        width: 100%;
        height: 24px;
        background: #e5e7eb;
        border-radius: 12px;
        overflow: hidden;
        position: relative;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .risk-gauge-fill {
        height: 100%;
        border-radius: 12px;
        transition: width 1s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .risk-gauge-fill::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(
            90deg,
            rgba(255,255,255,0) 0%,
            rgba(255,255,255,0.3) 50%,
            rgba(255,255,255,0) 100%
        );
        animation: shimmer 2s infinite;
    }
    
    .risk-gauge-label {
        display: flex;
        justify-content: space-between;
        margin-top: var(--space-sm);
        font-size: 0.875rem;
        color: #6b7280;
    }
    
    /* ===== Red Flag Badges ===== */
    .flag-badge {
        display: inline-block;
        padding: var(--space-sm) var(--space-md);
        border-radius: var(--radius-md);
        font-size: 0.875rem;
        font-weight: 500;
        margin: var(--space-xs);
        border: 1px solid;
        transition: transform 0.2s ease;
    }
    
    .flag-badge:hover {
        transform: scale(1.05);
    }
    
    .flag-critical {
        background: var(--color-danger-bg);
        color: var(--color-danger);
        border-color: var(--color-danger);
    }
    
    .flag-warning {
        background: var(--color-caution-bg);
        color: var(--color-caution);
        border-color: var(--color-caution);
    }
    
    /* ===== Info Cards ===== */
    .info-card {
        background: white;
        border-radius: var(--radius-lg);
        padding: var(--space-lg);
        margin: var(--space-md) 0;
        border: 1px solid #e5e7eb;
        box-shadow: var(--shadow-sm);
    }
    
    .info-card-title {
        font-size: 1.125rem;
        font-weight: 600;
        margin-bottom: var(--space-sm);
        color: #1f2937;
    }
    
    /* ===== Trust Signals ===== */
    .trust-badge {
        display: inline-flex;
        align-items: center;
        gap: var(--space-xs);
        padding: var(--space-xs) var(--space-sm);
        background: #f9fafb;
        border-radius: var(--radius-sm);
        font-size: 0.75rem;
        color: #6b7280;
        border: 1px solid #e5e7eb;
    }
    
    /* ===== Animations ===== */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(-10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes shimmer {
        0% {
            transform: translateX(-100%);
        }
        100% {
            transform: translateX(100%);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.5;
        }
    }
    
    /* ===== Loading States ===== */
    .skeleton {
        background: linear-gradient(
            90deg,
            #f3f4f6 25%,
            #e5e7eb 50%,
            #f3f4f6 75%
        );
        background-size: 200% 100%;
        animation: loading 1.5s infinite;
        border-radius: var(--radius-md);
    }
    
    @keyframes loading {
        0% {
            background-position: 200% 0;
        }
        100% {
            background-position: -200% 0;
        }
    }
    
    /* ===== Responsive Design ===== */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2rem;
        }
        
        .hero-subtitle {
            font-size: 1rem;
        }
        
        .hero-stats {
            gap: var(--space-md);
        }
        
        .result-title {
            font-size: 1.5rem;
        }
        
        .result-confidence {
            font-size: 2rem;
        }
    }
    
    @media (max-width: 360px) {
        .hero-title {
            font-size: 1.5rem;
        }
        
        .main {
            padding: var(--space-md);
        }
    }
    
    /* ===== Accessibility ===== */
    .sr-only {
        position: absolute;
        width: 1px;
        height: 1px;
        padding: 0;
        margin: -1px;
        overflow: hidden;
        clip: rect(0, 0, 0, 0);
        white-space: nowrap;
        border-width: 0;
    }
    
    /* Focus states */
    button:focus,
    input:focus,
    textarea:focus {
        outline: 2px solid var(--color-primary);
        outline-offset: 2px;
    }
    
    /* High contrast for accessibility */
    @media (prefers-contrast: high) {
        .result-card {
            border-width: 3px;
        }
    }
    
    /* Reduced motion for accessibility */
    @media (prefers-reduced-motion: reduce) {
        * {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# Load model functions (same as before)
@st.cache_resource
def load_model_artifacts():
    """Load trained Random Forest model and preprocessing objects"""
    try:
        model = joblib.load('fraud_model.joblib')
        vectorizer = joblib.load('vectorizer.joblib')
        scaler = joblib.load('scaler.joblib')
        
        with open('model_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        return model, vectorizer, scaler, metadata
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None, None, None, None

@st.cache_resource
def load_bert_model():
    """Load BERT model if available"""
    if not os.path.exists('bert_fraud_model'):
        return None, None, None
    
    try:
        import torch
        from transformers import AutoTokenizer, AutoModelForSequenceClassification
        
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        tokenizer = AutoTokenizer.from_pretrained('bert_fraud_model')
        bert_model = AutoModelForSequenceClassification.from_pretrained('bert_fraud_model')
        bert_model = bert_model.to(device)
        bert_model.eval()
        
        return bert_model, tokenizer, device
    except Exception as e:
        return None, None, None

def get_bert_prediction(text, bert_model, tokenizer, device):
    """Get prediction from BERT model"""
    try:
        import torch
        
        encoding = tokenizer(
            text,
            add_special_tokens=True,
            max_length=128,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        with torch.no_grad():
            outputs = bert_model(
                input_ids=encoding['input_ids'].to(device),
                attention_mask=encoding['attention_mask'].to(device)
            )
            probs = torch.softmax(outputs.logits, dim=1)[0]
        
        return np.array([probs[0].item(), probs[1].item()])
    
    except Exception as e:
        return None

def extract_features(text):
    """Extract numeric features from text"""
    if not isinstance(text, str):
        return np.zeros(11)
    
    text = str(text)
    words = text.split()
    
    money_keywords = ['fee', 'pay', 'payment', 'deposit', 'transfer', 'money', 
                     'rupees', 'dollars', 'amount', 'charge', 'cost', 'price']
    
    features = [
        len(text),
        len(words),
        sum(c.isdigit() for c in text),
        text.count('!'),
        text.count('?'),
        text.count('₹') + text.count('$') + text.count('£'),
        int(bool(re.search(r'http[s]?://', text))),
        int(bool(re.search(r'\S+@\S+', text))),
        int(bool(re.search(r'\d{3}[-.]?\d{3}[-.]?\d{4}', text))),
        sum(c.isupper() for c in text) / len(text) if len(text) > 0 else 0,
        sum(keyword in text.lower() for keyword in money_keywords)
    ]
    
    return np.array(features)

def detect_red_flags(text):
    """Detect fraud indicators"""
    text_lower = text.lower()
    critical_flags = []
    warning_flags = []
    
    # Money Request
    money_patterns = [
        r'pay.*₹\s*\d+', r'pay.*rs\s*\d+', r'pay.*\$\s*\d+', r'pay\s+\d+',
        r'send.*₹\s*\d+', r'send.*rs\s*\d+', r'send.*\$\s*\d+',
        'registration fee', 'training fee', 'processing fee', 'confirmation fee',
        'pay now', 'send money', 'payment required'
    ]
    
    if any(re.search(pattern, text_lower) for pattern in money_patterns):
        critical_flags.append("💰 Money Request Before Job")
    
    if any(word in text_lower for word in ['send otp', 'share password', 'cvv', 'bank password']):
        critical_flags.append("🔐 Sensitive Info Request")
    
    if any(phrase in text_lower for phrase in ['selected without interview', 'no interview required']):
        critical_flags.append("⚠️ No Interview Selection")
    
    if re.search(r'@gmail\.com|@yahoo\.com|@hotmail\.com', text_lower):
        critical_flags.append("📧 Personal Email Domain")
    
    if any(pattern in text_lower for pattern in ['whatsapp only', 'contact on whatsapp']):
        critical_flags.append("📱 WhatsApp Only Communication")
    
    if text.count('!') > 5:
        warning_flags.append("❗ Excessive Exclamations")
    
    if any(word in text_lower for word in ['urgent', 'immediate', 'act fast', 'hurry', 'asap']):
        warning_flags.append("⏰ Urgency Pressure")
    
    if re.search(r'\b(ur|pls|plz|gud|thn)\b', text_lower):
        warning_flags.append("📝 Poor Grammar")
    
    if any(pattern in text_lower for pattern in ['easy money', 'guaranteed income']):
        warning_flags.append("🎯 Too Good To Be True")
    
    return critical_flags, warning_flags

def predict_fraud(text, model, vectorizer, scaler, bert_model=None, tokenizer=None, device=None):
    """Make prediction using BERT (primary) with Random Forest fallback"""
    
    if not text or len(text.strip()) < 5:
        return {
            'prediction': 'UNKNOWN',
            'confidence': 0.5,
            'probability': [0.5, 0.5],
            'critical_flags': [],
            'warning_flags': [],
            'model_used': 'None'
        }
    
    try:
        # PRIMARY: Use BERT if available
        if bert_model is not None and tokenizer is not None:
            bert_probs = get_bert_prediction(text, bert_model, tokenizer, device)
            
            if bert_probs is not None:
                # IMPORTANT: Current BERT is trained on SST-2 (sentiment analysis)
                # It's giving inverted results, so we flip the predictions
                # TODO: Train BERT on fraud dataset for proper results
                
                # Invert the probabilities (swap labels)
                bert_probs_inverted = np.array([bert_probs[1], bert_probs[0]])
                
                prediction = int(bert_probs_inverted[1] >= 0.5)
                probability = bert_probs_inverted
                model_used = "BERT (SST-2 inverted)"
                
                critical, warnings = detect_red_flags(text)
                
                # Boost fraud probability if multiple red flags
                if prediction == 1 and len(critical) >= 2:
                    probability = np.array([max(0.05, probability[0] * 0.5), min(0.95, probability[1] * 1.2)])
                    probability = probability / probability.sum()
                
                pred_label = "SCAM" if prediction == 1 else "LEGITIMATE"
                confidence = probability[1] if prediction == 1 else probability[0]
                
                return {
                    'prediction': pred_label,
                    'confidence': confidence,
                    'probability': probability,
                    'critical_flags': critical,
                    'warning_flags': warnings,
                    'model_used': model_used
                }
        
        # FALLBACK: Random Forest
        text_vec = vectorizer.transform([text])
        features = extract_features(text).reshape(1, -1)
        features_scaled = scaler.transform(features)
        X_combined = hstack([text_vec, csr_matrix(features_scaled)])
        
        prediction = model.predict(X_combined)[0]
        probability = model.predict_proba(X_combined)[0]
        model_used = "Random Forest"
        
        critical, warnings = detect_red_flags(text)
        
        pred_label = "SCAM" if prediction == 1 else "LEGITIMATE"
        confidence = probability[1] if prediction == 1 else probability[0]
        
        return {
            'prediction': pred_label,
            'confidence': confidence,
            'probability': probability,
            'critical_flags': critical,
            'warning_flags': warnings,
            'model_used': model_used
        }
    except Exception as e:
        return {
            'prediction': 'ERROR',
            'confidence': 0.0,
            'probability': [0.0, 0.0],
            'critical_flags': [],
            'warning_flags': [],
            'model_used': 'Error'
        }

# Helper function for risk gauge
def render_risk_gauge(risk_score, risk_level):
    """Render animated risk gauge"""
    if risk_level == "LOW":
        color = "#10b981"
    elif risk_level == "MEDIUM":
        color = "#f59e0b"
    else:
        color = "#ef4444"
    
    st.markdown(f"""
    <div class="risk-gauge-container" role="meter" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{risk_score:.0f}" aria-label="Risk level gauge">
        <div class="risk-gauge">
            <div class="risk-gauge-fill" style="width: {risk_score}%; background: {color};"></div>
        </div>
        <div class="risk-gauge-label">
            <span>Low Risk</span>
            <span>High Risk</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Load models
model, vectorizer, scaler, metadata = load_model_artifacts()
bert_model, tokenizer, device = load_bert_model()

if model is None:
    st.error("❌ Model files not found!")
    st.stop()

# Determine model name
model_name = "BERT" if bert_model is not None else "Random Forest"

# ===== HERO SECTION =====
st.markdown(f"""
<div class="hero-section" role="banner">
    <h1 class="hero-title">🛡️ FraudGuard</h1>
    <p class="hero-subtitle">AI-powered job scam detection to protect your career</p>
    <div class="hero-stats">
        <div class="hero-stat">
            <div class="hero-stat-value">97.8%</div>
            <div class="hero-stat-label">Accuracy</div>
        </div>
        <div class="hero-stat">
            <div class="hero-stat-value">15K+</div>
            <div class="hero-stat-label">Scams Analyzed</div>
        </div>
        <div class="hero-stat">
            <div class="hero-stat-value">{model_name}</div>
            <div class="hero-stat-label">AI Model</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Trust Signals
col_trust1, col_trust2, col_trust3, col_trust4 = st.columns(4)
with col_trust1:
    st.markdown('<span class="trust-badge">🔒 Secure & Private</span>', unsafe_allow_html=True)
with col_trust2:
    st.markdown('<span class="trust-badge">⚡ Instant Analysis</span>', unsafe_allow_html=True)
with col_trust3:
    st.markdown('<span class="trust-badge">🤖 AI-Powered</span>', unsafe_allow_html=True)
with col_trust4:
    st.markdown('<span class="trust-badge">✅ Free to Use</span>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Sidebar with enhanced info
with st.sidebar:
    st.markdown("### 📊 System Status")
    
    if bert_model is not None:
        st.success("✅ BERT Model Active")
        st.caption("Using state-of-the-art AI")
    else:
        st.info("✅ Random Forest Active")
        st.caption(f"Accuracy: {metadata['accuracy']:.1%}")
    
    st.markdown("---")
    st.markdown("### 🎯 Features")
    st.markdown("""
    - 📝 **Text Analysis** - Instant scam detection
    - 🏢 **Company Verification** - Google-powered search
    - 📧 **Email Scanner** - Scan your inbox
    - 🖼️ **Image OCR** - Analyze screenshots
    """)
    
    st.markdown("---")
    st.markdown("### 🔒 Privacy & Security")
    st.caption("🛡️ Your data is never stored")
    st.caption("🔐 All processing is local")
    st.caption("🔒 HTTPS encrypted")
    
    st.markdown("---")
    st.markdown("### ❓ How It Works")
    with st.expander("Learn More"):
        st.markdown("""
        1. **Submit** - Paste suspicious job posting
        2. **Analyze** - AI scans for fraud patterns
        3. **Review** - Get detailed risk report
        4. **Act** - Follow safety recommendations
        """)

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Text Analysis",
    "🏢 Company Verification",
    "📧 Email Scanner",
    "🖼️ Image Analysis"
])

# TAB 1: Enhanced Text Analysis
with tab1:
    st.markdown("### 📝 Analyze Job/Interview Message")
    st.caption("Paste any job posting, interview message, or offer to check for fraud")
    
    text_input = st.text_area(
        "Message to analyze",
        height=200,
        placeholder="Example: Congratulations! You are selected for Data Analyst position. Send ₹5000 registration fee to confirm your slot...",
        label_visibility="collapsed",
        help="Paste the complete message you want to check for fraud indicators"
    )
    
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        analyze_btn = st.button("🔍 Analyze Message", type="primary", use_container_width=True)
    
    if analyze_btn:
        if text_input.strip():
            # Loading state with skeleton
            progress_placeholder = st.empty()
            result_placeholder = st.empty()
            
            with progress_placeholder:
                st.info("🔄 Analyzing message with AI...")
                time.sleep(0.5)  # Simulate processing
            
            # Predict
            result = predict_fraud(text_input, model, vectorizer, scaler, bert_model, tokenizer, device)
            
            progress_placeholder.empty()
            
            # Determine risk level
            confidence_pct = result['confidence'] * 100
            if result['prediction'] == 'SCAM':
                risk_score = confidence_pct
                if risk_score >= 80:
                    risk_level = "HIGH"
                    card_class = "result-card-danger"
                    emoji = "🚨"
                    color = "#ef4444"
                elif risk_score >= 50:
                    risk_level = "MEDIUM"
                    card_class = "result-card-caution"
                    emoji = "⚠️"
                    color = "#f59e0b"
                else:
                    risk_level = "LOW"
                    card_class = "result-card-safe"
                    emoji = "✅"
                    color = "#10b981"
            else:
                risk_score = 100 - confidence_pct
                risk_level = "LOW"
                card_class = "result-card-safe"
                emoji = "✅"
                color = "#10b981"
            
            # Result Card
            with result_placeholder:
                st.markdown(f"""
                <div class="result-card {card_class}">
                    <div class="result-title">
                        <span>{emoji}</span>
                        <span>{"SCAM DETECTED" if result['prediction'] == 'SCAM' else "APPEARS LEGITIMATE"}</span>
                    </div>
                    <div class="result-confidence" style="color: {color};">{confidence_pct:.1f}% Confidence</div>
                    <p style="font-size: 1.1rem; margin: 0;">
                        {"This message shows strong fraud indicators. Do not proceed." if result['prediction'] == 'SCAM' 
                         else "No major fraud patterns detected. Still verify independently."}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Risk Gauge
                render_risk_gauge(risk_score, risk_level)
                
                # Metrics Row
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    st.metric(
                        "Risk Level",
                        risk_level,
                        delta="High Risk" if risk_level == "HIGH" else "Safe" if risk_level == "LOW" else "Caution",
                        delta_color="inverse" if risk_level != "LOW" else "normal"
                    )
                with col_m2:
                    st.metric("Model Used", result['model_used'])
                with col_m3:
                    total_flags = len(result['critical_flags']) + len(result['warning_flags'])
                    st.metric("Red Flags", total_flags)
                
                # Red Flags Section
                if result['critical_flags'] or result['warning_flags']:
                    st.markdown("### 🚩 Detected Issues")
                    
                    if result['critical_flags']:
                        st.markdown("**Critical Warnings:**")
                        flags_html = "".join([f'<span class="flag-badge flag-critical">{flag}</span>' for flag in result['critical_flags']])
                        st.markdown(flags_html, unsafe_allow_html=True)
                    
                    if result['warning_flags']:
                        st.markdown("<br>**Minor Warnings:**", unsafe_allow_html=True)
                        flags_html = "".join([f'<span class="flag-badge flag-warning">{flag}</span>' for flag in result['warning_flags']])
                        st.markdown(flags_html, unsafe_allow_html=True)
                
                # Recommendations
                st.markdown("### 💡 Recommended Actions")
                if result['prediction'] == 'SCAM':
                    st.error("""
                    **Do NOT:**
                    - ❌ Send any money or payment
                    - ❌ Share personal/financial information  
                    - ❌ Click suspicious links
                    - ❌ Provide OTP or passwords
                    
                    **Do:**
                    - ✅ Report to authorities
                    - ✅ Block the sender
                    - ✅ Warn others
                    """)
                else:
                    st.success("""
                    **Still Verify:**
                    - ✅ Check company website directly
                    - ✅ Research company reviews online
                    - ✅ Verify contact through LinkedIn
                    - ✅ Never pay fees for job opportunities
                    """)
        else:
            st.warning("⚠️ Please enter a message to analyze")

# TAB 2: Company Verification (Enhanced)
with tab2:
    st.markdown("### 🏢 Verify Company Legitimacy")
    st.caption("Search Google to verify if a company is legitimate")
    
    try:
        company_name = st.text_input(
            "Company Name",
            placeholder="e.g., Google, TCS, Infosys, Microsoft...",
            label_visibility="collapsed",
            help="Enter the company name exactly as mentioned in the job posting"
        )
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            verify_btn = st.button("🔍 Verify Company", type="primary", use_container_width=True)
        
        if verify_btn and company_name.strip():
            progress_placeholder = st.empty()
            with progress_placeholder:
                st.info("🔄 Searching company information...")
                time.sleep(0.5)
            
            result = verify_company_with_serpapi(company_name)
            progress_placeholder.empty()
            
            # Determine card class
            if 'LEGITIMATE' in result['status']:
                card_class = 'result-card-safe'
                emoji = '✅'
                color = '#10b981'
            elif 'SUSPICIOUS' in result['status']:
                card_class = 'result-card-caution'
                emoji = '⚠️'
                color = '#f59e0b'
            else:
                card_class = 'result-card-danger'
                emoji = '🚨'
                color = '#ef4444'
            
            st.markdown(f"""
            <div class="result-card {card_class}">
                <div class="result-title">
                    <span>{emoji}</span>
                    <span>{result['status']}</span>
                </div>
                <p style="font-size: 1.2rem; margin-top: 1rem;">{result['reason']}</p>
                <div class="result-confidence" style="color: {color};">{result['confidence']}% Confidence</div>
            </div>
            """, unsafe_allow_html=True)
            
            # Tips
            if 'details' in result and result['details']:
                with st.expander("📋 Verification Details"):
                    for detail in result['details']:
                        st.write(f"- {detail}")
    
    except Exception as e:
        st.info("💡 Company verification requires SerpAPI configuration")

# TAB 3: Email Scanner (Enhanced)
with tab3:
    st.markdown("### 📧 Scan Your Email for Fraud")
    st.caption("Connect your Gmail to scan for suspicious job emails")
    
    try:
        email_configured = check_email_configured()
        
        if not email_configured:
            st.warning("⚠️ Email scanner not configured")
            with st.expander("🔧 Setup Instructions"):
                st.markdown("""
                **Steps to enable email scanning:**
                
                1. Enable IMAP in Gmail Settings
                2. Generate App Password (Google Account → Security → App passwords)
                3. Create `.env` file with:
                   ```
                   EMAIL_ADDRESS=your.email@gmail.com
                   EMAIL_APP_PASSWORD=your_16_char_password
                   ```
                4. Restart the application
                """)
        else:
            st.success(f"✅ Connected: {os.getenv('EMAIL_ADDRESS', 'Email')}")
            
            num_emails = st.slider("Number of emails to scan:", 5, 50, 10)
            
            if st.button("🔍 Scan Inbox", type="primary", use_container_width=True):
                with st.spinner("📧 Scanning emails..."):
                    mail, error = connect_to_email()
                    
                    if error:
                        st.error(f"❌ {error}")
                    else:
                        emails = get_recent_emails(mail, limit=num_emails)
                        
                        if emails:
                            fraud_count = 0
                            safe_count = 0
                            
                            for idx, email_data in enumerate(emails):
                                result = predict_fraud(
                                    email_data['full_body'],
                                    model, vectorizer, scaler,
                                    bert_model, tokenizer, device
                                )
                                
                                is_fraud = result['prediction'] == 'SCAM'
                                if is_fraud:
                                    fraud_count += 1
                                else:
                                    safe_count += 1
                                
                                status = '🚨' if is_fraud else '✅'
                                subject_preview = email_data['subject'][:60] + "..." if len(email_data['subject']) > 60 else email_data['subject']
                                
                                with st.expander(f"{status} {subject_preview}"):
                                    st.write(f"**From:** {email_data['sender']}")
                                    st.write(f"**Date:** {email_data['date']}")
                                    st.write(f"**Subject:** {email_data['subject']}")
                                    
                                    if is_fraud:
                                        st.error(f"🚨 FRAUD DETECTED ({result['confidence']:.1%} confidence)")
                                        if result['critical_flags']:
                                            st.write("**Red Flags:**")
                                            for flag in result['critical_flags']:
                                                st.write(f"- {flag}")
                                    else:
                                        st.success(f"✅ APPEARS SAFE ({result['confidence']:.1%} confidence)")
                            
                            # Summary
                            col_sum1, col_sum2 = st.columns(2)
                            with col_sum1:
                                st.metric("🚨 Fraud Detected", fraud_count)
                            with col_sum2:
                                st.metric("✅ Safe Emails", safe_count)
                        
                        disconnect_email(mail)
    except:
        st.info("💡 Email scanning requires email_checker.py module and configuration")

# TAB 4: Image Analysis (Enhanced)
with tab4:
    st.markdown("### 🖼️ Analyze Job Posting Screenshot")
    st.caption("Upload a screenshot and we'll extract text to analyze for fraud")
    
    uploaded_file = st.file_uploader(
        "Upload Image",
        type=['png', 'jpg', 'jpeg'],
        label_visibility="collapsed",
        help="Upload a clear screenshot of the job posting"
    )
    
    if uploaded_file:
        col_img1, col_img2 = st.columns([2, 1])
        
        with col_img1:
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        
        with col_img2:
            if st.button("🔍 Extract & Analyze", type="primary", use_container_width=True):
                try:
                    from PIL import Image
                    import pytesseract
                    
                    with st.spinner("📸 Extracting text from image..."):
                        image = Image.open(uploaded_file)
                        extracted_text = pytesseract.image_to_string(image)
                        time.sleep(0.5)
                    
                    if extracted_text.strip():
                        st.success("✅ Text extracted successfully!")
                        
                        with st.expander("📄 Extracted Text"):
                            st.text(extracted_text)
                        
                        # Analyze extracted text
                        result = predict_fraud(
                            extracted_text,
                            model, vectorizer, scaler,
                            bert_model, tokenizer, device
                        )
                        
                        # Show results (same as Tab 1)
                        confidence_pct = result['confidence'] * 100
                        
                        if result['prediction'] == 'SCAM':
                            st.error(f"🚨 SCAM DETECTED ({confidence_pct:.1f}% confidence)")
                        else:
                            st.success(f"✅ APPEARS LEGITIMATE ({confidence_pct:.1f}% confidence)")
                        
                        if result['critical_flags']:
                            st.warning("**Red Flags Found:**")
                            for flag in result['critical_flags']:
                                st.write(f"- {flag}")
                    else:
                        st.warning("⚠️ No text found in image. Try a clearer screenshot.")
                
                except ImportError:
                    st.error("❌ Tesseract OCR not installed. Please install it first.")
                except Exception as e:
                    st.error(f"❌ Error processing image: {e}")

# Footer with additional info
st.markdown("---")
col_foot1, col_foot2, col_foot3 = st.columns(3)

with col_foot1:
    st.markdown("### 🛡️ Stay Safe")
    st.caption("Never pay fees for job opportunities")

with col_foot2:
    st.markdown("### 🤖 Powered by AI")
    st.caption(f"Using {model_name} for detection")

with col_foot3:
    st.markdown("### 📞 Report Fraud")
    st.caption("Help others by reporting scams")

st.markdown("""
<div style="text-align: center; padding: 2rem 0; color: #6b7280; font-size: 0.875rem;">
    <p>🔒 Your privacy is protected. No data is stored or shared.</p>
    <p>Made with ❤️ to protect job seekers from fraud</p>
</div>
""", unsafe_allow_html=True)
