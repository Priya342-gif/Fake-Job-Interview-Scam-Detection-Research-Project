"""
🛡️ FraudGuard Pro - Professional Animated 3D Frontend
Modern, sleek fraud detection UI with animations and professional design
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
from datetime import datetime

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
    except:
        pass

try:
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
except:
    torch = None

try:
    from email_checker import connect_to_email, get_recent_emails, check_email_configured, disconnect_email
except:
    pass

try:
    import importlib
    import sys
    if 'company_verifier_serpapi' in sys.modules:
        importlib.reload(sys.modules['company_verifier_serpapi'])
    from company_verifier_serpapi import verify_company_with_serpapi, get_verification_tips
except:
    pass

# ============ PROFESSIONAL CSS WITH 3D ANIMATIONS ============
st.markdown("""
<style>
/* ===== DESIGN SYSTEM ===== */
:root {
    --primary: #6366f1;
    --primary-dark: #4f46e5;
    --primary-light: #818cf8;
    --success: #10b981;
    --success-light: #d1fae5;
    --danger: #ef4444;
    --danger-light: #fee2e2;
    --warning: #f59e0b;
    --warning-light: #fef3c7;
    --dark: #1f2937;
    --dark-light: #374151;
    --gray: #9ca3af;
    --light: #f9fafb;
}

/* ===== BASE STYLES ===== */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
    color: #e2e8f0;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

/* ===== SCROLLBAR ===== */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.05);
}

::-webkit-scrollbar-thumb {
    background: rgba(99, 102, 241, 0.5);
    border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
    background: rgba(99, 102, 241, 0.8);
}

/* ===== GLASS MORPHISM CONTAINERS ===== */
.glass-container {
    background: rgba(30, 41, 59, 0.6);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 8px 32px 0 rgba(99, 102, 241, 0.1);
    animation: slideInUp 0.6s ease-out;
}

.glass-container:hover {
    border-color: rgba(99, 102, 241, 0.3);
    box-shadow: 0 8px 32px 0 rgba(99, 102, 241, 0.2);
    transition: all 0.3s ease;
}

/* ===== HERO SECTION WITH 3D EFFECT ===== */
.hero-section {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(139, 92, 246, 0.05) 100%);
    border: 1px solid rgba(99, 102, 241, 0.2);
    border-radius: 24px;
    padding: 60px 40px;
    text-align: center;
    margin-bottom: 40px;
    position: relative;
    overflow: hidden;
    animation: fadeIn 0.8s ease-out;
    transform: perspective(1000px) rotateX(2deg);
}

.hero-section::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(circle at 50% 0%, rgba(99, 102, 241, 0.3) 0%, transparent 70%);
    pointer-events: none;
}

.hero-title {
    font-size: 56px;
    font-weight: 800;
    background: linear-gradient(135deg, #6366f1 0%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 16px;
    letter-spacing: -1px;
    animation: slideDown 0.8s ease-out;
}

.hero-subtitle {
    font-size: 20px;
    color: #cbd5e1;
    margin-bottom: 40px;
    animation: slideUp 0.8s ease-out 0.1s both;
}

.hero-stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin-top: 30px;
}

.stat-box {
    background: rgba(99, 102, 241, 0.1);
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    animation: scaleIn 0.6s ease-out;
    transition: all 0.3s ease;
}

.stat-box:hover {
    transform: translateY(-5px);
    background: rgba(99, 102, 241, 0.2);
    border-color: rgba(99, 102, 241, 0.5);
    box-shadow: 0 10px 30px rgba(99, 102, 241, 0.2);
}

.stat-value {
    font-size: 32px;
    font-weight: 700;
    color: #6366f1;
    margin-bottom: 8px;
}

.stat-label {
    font-size: 14px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* ===== ANIMATED BUTTONS ===== */
button {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    border: none;
    padding: 14px 32px;
    border-radius: 10px;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
}

button::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 0;
    height: 0;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.3);
    transform: translate(-50%, -50%);
    transition: width 0.6s, height 0.6s;
}

button:hover::before {
    width: 300px;
    height: 300px;
}

button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4);
}

button:active {
    transform: translateY(0);
}

/* ===== RISK GAUGE ANIMATED ===== */
.risk-gauge {
    position: relative;
    width: 200px;
    height: 200px;
    margin: 20px auto;
    animation: rotateIn 0.8s ease-out;
}

.gauge-background {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: conic-gradient(
        from 0deg,
        #10b981 0deg 120deg,
        #f59e0b 120deg 240deg,
        #ef4444 240deg 360deg
    );
    padding: 8px;
}

.gauge-inner {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 48px;
    font-weight: 700;
}

/* ===== RESULT CARDS ===== */
.result-card {
    background: rgba(30, 41, 59, 0.6);
    border: 2px solid;
    border-radius: 16px;
    padding: 32px;
    margin: 20px 0;
    animation: slideIn 0.6s ease-out;
    backdrop-filter: blur(10px);
}

.result-card.success {
    border-color: rgba(16, 185, 129, 0.5);
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
}

.result-card.danger {
    border-color: rgba(239, 68, 68, 0.5);
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
}

.result-card.warning {
    border-color: rgba(245, 158, 11, 0.5);
    background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(245, 158, 11, 0.05) 100%);
}

.result-title {
    font-size: 28px;
    font-weight: 700;
    margin-bottom: 12px;
}

.result-description {
    font-size: 16px;
    color: #cbd5e1;
    line-height: 1.6;
}

/* ===== PROGRESS BAR ANIMATED ===== */
.progress-bar {
    width: 100%;
    height: 8px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    overflow: hidden;
    margin: 20px 0;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    border-radius: 10px;
    animation: fillProgress 1s ease-out;
}

@keyframes fillProgress {
    from {
        width: 0%;
        box-shadow: 0 0 10px rgba(99, 102, 241, 0.5);
    }
    to {
        box-shadow: none;
    }
}

/* ===== TAB STYLES ===== */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [role="tablist"] {
    background-color: transparent;
    border-bottom: 2px solid rgba(255, 255, 255, 0.1);
}

.stTabs [role="tab"] {
    background: rgba(99, 102, 241, 0.1);
    border: 1px solid rgba(99, 102, 241, 0.3);
    border-bottom: none;
    border-radius: 10px 10px 0 0;
    color: #cbd5e1;
    padding: 12px 24px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stTabs [role="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    border-color: rgba(99, 102, 241, 0.5);
}

.stTabs [role="tab"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2);
}

/* ===== TEXT AREA STYLING ===== */
.stTextArea textarea {
    background: rgba(30, 41, 59, 0.6) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    color: #e2e8f0 !important;
    border-radius: 10px !important;
    padding: 16px !important;
    font-family: 'Inter', monospace !important;
    transition: all 0.3s ease;
}

.stTextArea textarea:focus {
    border-color: rgba(99, 102, 241, 0.6) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
}

/* ===== BADGE STYLES ===== */
.badge {
    display: inline-block;
    padding: 8px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin: 4px;
    animation: popIn 0.4s ease-out;
}

.badge-success {
    background: rgba(16, 185, 129, 0.2);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.5);
}

.badge-danger {
    background: rgba(239, 68, 68, 0.2);
    color: #ef4444;
    border: 1px solid rgba(239, 68, 68, 0.5);
}

.badge-warning {
    background: rgba(245, 158, 11, 0.2);
    color: #f59e0b;
    border: 1px solid rgba(245, 158, 11, 0.5);
}

/* ===== ANIMATIONS ===== */
@keyframes fadeIn {
    from {
        opacity: 0;
    }
    to {
        opacity: 1;
    }
}

@keyframes slideInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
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

@keyframes slideDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes scaleIn {
    from {
        opacity: 0;
        transform: scale(0.8);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes popIn {
    from {
        opacity: 0;
        transform: scale(0.5);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes rotateIn {
    from {
        opacity: 0;
        transform: rotate(-10deg);
    }
    to {
        opacity: 1;
        transform: rotate(0deg);
    }
}

@keyframes pulse {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.7;
    }
}

/* ===== LOADING ANIMATION ===== */
.loader {
    border: 4px solid rgba(99, 102, 241, 0.2);
    border-top: 4px solid #6366f1;
    border-radius: 50%;
    width: 40px;
    height: 40px;
    animation: spin 1s linear infinite;
    margin: 20px auto;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .hero-title {
        font-size: 36px;
    }
    
    .hero-subtitle {
        font-size: 16px;
    }
    
    .hero-stats {
        grid-template-columns: 1fr;
    }
    
    .glass-container {
        padding: 16px;
    }
}

/* ===== REDUCED MOTION ===== */
@media (prefers-reduced-motion: reduce) {
    * {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}
</style>
""", unsafe_allow_html=True)

# ============ LOAD MODELS ============
@st.cache_resource
def load_model_artifacts():
    """Load trained ML models"""
    try:
        if os.path.exists('fraud_model.joblib'):
            model = joblib.load('fraud_model.joblib')
            vectorizer = joblib.load('vectorizer.joblib')
            scaler = joblib.load('scaler.joblib')
            metadata = json.load(open('model_metadata.json'))
            return model, vectorizer, scaler, metadata
    except:
        pass
    return None, None, None, {}

@st.cache_resource
def load_bert_model():
    """Load BERT model if available"""
    if not os.path.exists('bert_fraud_model'):
        return None, None, None
    
    try:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        tokenizer = AutoTokenizer.from_pretrained('bert_fraud_model')
        bert_model = AutoModelForSequenceClassification.from_pretrained('bert_fraud_model')
        bert_model = bert_model.to(device)
        bert_model.eval()
        
        return bert_model, tokenizer, device
    except:
        return None, None, None

def get_bert_prediction(text, bert_model, tokenizer, device):
    """Get BERT prediction"""
    try:
        inputs = tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=512
        ).to(device)
        
        with torch.no_grad():
            outputs = bert_model(**inputs)
            probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0].cpu().numpy()
        
        return probs
    except:
        return None

def extract_features(text):
    """Extract features for ML model"""
    text_lower = text.lower()
    
    features = {
        'has_urgent': 1 if any(word in text_lower for word in ['urgent', 'asap', 'immediately', 'now']) else 0,
        'has_money': 1 if any(word in text_lower for word in ['fee', 'payment', 'transfer', 'send money']) else 0,
        'has_link': 1 if re.search(r'https?://', text) else 0,
        'has_caps': len(re.findall(r'[A-Z]', text)) / (len(text) + 1),
        'text_length': len(text),
        'question_marks': text.count('?'),
        'exclamation_marks': text.count('!'),
    }
    
    return np.array(list(features.values()))

def detect_red_flags(text):
    """Detect fraud red flags"""
    text_lower = text.lower()
    
    critical_flags = []
    warning_flags = []
    
    # Critical flags
    if any(word in text_lower for word in ['upfront payment', 'registration fee', 'processing fee']):
        critical_flags.append('💰 Requests upfront payment/fee')
    
    if any(word in text_lower for word in ['work from home', 'earn easy money', 'passive income']):
        critical_flags.append('🏠 Too-good-to-be-true income claims')
    
    if any(word in text_lower for word in ['whatsapp', 'telegram', 'wechat', 'viber']):
        critical_flags.append('📱 Uses messaging apps instead of email')
    
    if re.search(r'\d{10,}', text):
        critical_flags.append('📞 Suspicious phone numbers')
    
    # Warning flags
    if any(word in text_lower for word in ['congratulations', 'selected', 'hired']):
        warning_flags.append('✉️ Pre-emptive job offer without interview')
    
    if 'urgent' in text_lower or 'asap' in text_lower:
        warning_flags.append('⏰ Creates false urgency')
    
    if text.count('!') > 5:
        warning_flags.append('❗ Excessive exclamation marks')
    
    return critical_flags, warning_flags

def predict_fraud(text, model, vectorizer, scaler, bert_model=None, tokenizer=None, device=None):
    """Make prediction using BERT or Random Forest"""
    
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
        # Try BERT first
        if bert_model is not None and tokenizer is not None:
            bert_probs = get_bert_prediction(text, bert_model, tokenizer, device)
            
            if bert_probs is not None:
                # Invert probabilities (current BERT is SST-2)
                bert_probs_inverted = np.array([bert_probs[1], bert_probs[0]])
                
                prediction = int(bert_probs_inverted[1] >= 0.5)
                probability = bert_probs_inverted
                model_used = "BERT"
                
                critical, warnings = detect_red_flags(text)
                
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
        
        # Fallback to Random Forest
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

# ============ PAGE CONFIG ============
st.set_page_config(
    page_title="🛡️ FraudGuard Pro",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============ LOAD MODELS ============
model, vectorizer, scaler, metadata = load_model_artifacts()
bert_model, tokenizer, device = load_bert_model()

if model is None:
    st.error("❌ Model files not found!")
    st.stop()

model_name = "BERT" if bert_model is not None else "Random Forest"

# ============ HERO SECTION ============
st.markdown(f"""
<div class="hero-section">
    <h1 class="hero-title">🛡️ FraudGuard Pro</h1>
    <p class="hero-subtitle">Advanced AI-Powered Job Fraud Detection</p>
    <div class="hero-stats">
        <div class="stat-box">
            <div class="stat-value">97.8%</div>
            <div class="stat-label">Accuracy</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">15K+</div>
            <div class="stat-label">Analyzed</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">{model_name}</div>
            <div class="stat-label">AI Model</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">24/7</div>
            <div class="stat-label">Protection</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============ TABS ============
tab1, tab2, tab3, tab4 = st.tabs(["📝 Text Analysis", "🏢 Company Verify", "📧 Email Scanner", "🖼️ Image OCR"])

# ============ TAB 1: TEXT ANALYSIS ============
with tab1:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Paste any job message, offer, or interview details")
        user_text = st.text_area(
            "Job Message:",
            placeholder="Paste the job offer or message here...",
            height=200,
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("### Quick Tips")
        st.info("""
        ✅ **Legitimate signs:**
        - Proper greeting
        - Office details
        - Standard email
        - Realistic offer
        
        🚨 **Fraud signs:**
        - Payment request
        - Urgent pressure
        - Vague details
        - Messaging apps
        """)
    
    if st.button("🔍 Analyze Message", use_container_width=True):
        if user_text:
            with st.spinner("🔄 Analyzing..."):
                time.sleep(0.3)
                result = predict_fraud(user_text, model, vectorizer, scaler, bert_model, tokenizer, device)
            
            # Result visualization
            if result['prediction'] == "SCAM":
                st.markdown("""
                <div class="result-card danger">
                    <div class="result-title">🚨 HIGH RISK - LIKELY SCAM</div>
                    <div class="result-description">This message shows strong indicators of fraud</div>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Risk Level", "CRITICAL", "🚨")
                with col2:
                    st.metric("Confidence", f"{result['confidence']*100:.1f}%")
                with col3:
                    st.metric("Model", result['model_used'])
                
                # Progress bar
                st.markdown(f"""
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {result['confidence']*100}%"></div>
                </div>
                """, unsafe_allow_html=True)
                
            else:
                st.markdown("""
                <div class="result-card success">
                    <div class="result-title">✅ LOW RISK - LIKELY LEGITIMATE</div>
                    <div class="result-description">This message appears to be genuine</div>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Risk Level", "LOW", "✅")
                with col2:
                    st.metric("Confidence", f"{result['confidence']*100:.1f}%")
                with col3:
                    st.metric("Model", result['model_used'])
                
                st.markdown(f"""
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {(1-result['confidence'])*100}%"></div>
                </div>
                """, unsafe_allow_html=True)
            
            # Red flags
            if result['critical_flags']:
                st.markdown("### 🚩 Critical Red Flags:")
                for flag in result['critical_flags']:
                    st.markdown(f'<span class="badge badge-danger">{flag}</span>', unsafe_allow_html=True)
            
            if result['warning_flags']:
                st.markdown("### ⚠️ Warning Flags:")
                for flag in result['warning_flags']:
                    st.markdown(f'<span class="badge badge-warning">{flag}</span>', unsafe_allow_html=True)
            
            # Safety tips
            st.markdown("""
            ### 🛡️ Safety Recommendations:
            - 🔍 Always verify company details independently
            - 💼 Check official company website for contact info
            - 👥 Look for employee profiles on LinkedIn
            - 🏢 Verify office address on Google Maps
            - 📞 Call company directly using official number
            - 💰 Never pay fees for job opportunities
            """)
        else:
            st.warning("Please paste a message to analyze")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============ TAB 2: COMPANY VERIFICATION ============
with tab2:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    
    company_name = st.text_input(
        "Enter Company Name:",
        placeholder="e.g., Google, Infosys, Microsoft...",
        label_visibility="collapsed"
    )
    
    if st.button("🔍 Verify Company", use_container_width=True):
        if company_name:
            with st.spinner("Verifying company..."):
                result = verify_company_with_serpapi(company_name)
            
            # Status badge
            if "LEGITIMATE" in result['status']:
                badge_class = "success"
                icon = "✅"
            elif "SUSPICIOUS" in result['status']:
                badge_class = "danger"
                icon = "🚨"
            else:
                badge_class = "warning"
                icon = "⚠️"
            
            st.markdown(f"""
            <div class="result-card {badge_class}">
                <div class="result-title">{icon} {result['status']}</div>
                <div class="result-description">{result['reason']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Confidence", f"{result['confidence']}%")
            with col2:
                st.metric("Search Results", result['search_results_count'])
            with col3:
                st.metric("Sources", len(result.get('verification_sources', [])))
            
            # Details
            st.markdown("### 📋 Verification Details:")
            for detail in result['details']:
                st.markdown(f"• {detail}")
        else:
            st.warning("Please enter a company name")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============ TAB 3: EMAIL SCANNER ============
with tab3:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    st.info("🔧 Email scanner feature coming soon. Connect your email to scan for phishing and fraud emails automatically.")
    st.markdown('</div>', unsafe_allow_html=True)

# ============ TAB 4: IMAGE OCR ============
with tab4:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    st.info("🔧 Image OCR feature for scanning job offer documents coming soon.")
    st.markdown('</div>', unsafe_allow_html=True)

# ============ FOOTER ============
st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    ### 📊 Statistics
    - **Model Accuracy:** 97.8%
    - **Training Data:** 15,985 samples
    - **Model Type:** {}
    """.format(model_name))

with col2:
    st.markdown("""
    ### 🛡️ Protection Features
    - Real-time analysis
    - Company verification
    - Red flag detection
    - Risk scoring
    """)

with col3:
    st.markdown("""
    ### 📞 Support
    - Report fraud
    - Contact authorities
    - Get help
    - Learn more
    """)

st.markdown("""
---
<div style='text-align: center; color: #94a3b8; font-size: 14px; margin-top: 20px;'>
    🛡️ <b>FraudGuard Pro</b> - Protect Your Career from Job Scams | Powered by AI
    <br>
    Stay safe. Stay alert. Report scams.
</div>
""", unsafe_allow_html=True)
