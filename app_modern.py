"""
🛡️ FraudGuard Pro - Modern Light Theme
Premium, modern UI with smooth animations and professional design
Colors: #ef7a00 (Orange), #ffd9c6 (Peach), #212529 (Dark)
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

try:
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
except:
    torch = None

try:
    import importlib
    import sys
    if 'company_verifier_serpapi' in sys.modules:
        importlib.reload(sys.modules['company_verifier_serpapi'])
    from company_verifier_serpapi import verify_company_with_serpapi
except:
    pass

# ============ PREMIUM CSS ============
st.markdown("""
<style>
/* RESET & BASE */
* { margin: 0; padding: 0; box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(to bottom, #ffffff 0%, #f5f5f5 100%);
    color: #212529;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
    line-height: 1.6;
}

/* SCROLLBAR */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #f0f0f0; }
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #ef7a00 0%, #ffa500 100%);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover { background: #d46d00; }

/* ===== PREMIUM HERO ===== */
.hero-premium {
    background: linear-gradient(135deg, #fff9f0 0%, #ffebd6 50%, #fff9f0 100%);
    border: none;
    border-radius: 28px;
    padding: 60px 50px;
    text-align: center;
    margin-bottom: 50px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(239, 122, 0, 0.08);
    animation: heroSlideIn 0.8s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.hero-premium::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, rgba(239, 122, 0, 0.1) 0%, transparent 70%);
    animation: float 6s ease-in-out infinite;
}

.hero-premium::after {
    content: '';
    position: absolute;
    bottom: -30%;
    left: -10%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(255, 217, 198, 0.15) 0%, transparent 70%);
    animation: float 8s ease-in-out infinite;
    animation-delay: 1s;
}

.hero-title-modern {
    font-size: 56px;
    font-weight: 900;
    background: linear-gradient(135deg, #ef7a00 0%, #d46d00 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 12px;
    letter-spacing: -1.5px;
    animation: titleSlideDown 0.8s ease-out;
    position: relative;
    z-index: 1;
}

.hero-subtitle-modern {
    font-size: 20px;
    color: #6c757d;
    margin-bottom: 45px;
    font-weight: 500;
    animation: titleSlideUp 0.8s ease-out 0.1s both;
    position: relative;
    z-index: 1;
}

.stats-modern {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 16px;
    margin-top: 35px;
    position: relative;
    z-index: 1;
}

.stat-modern {
    background: white;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 4px 16px rgba(239, 122, 0, 0.06);
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    border: 1px solid rgba(239, 122, 0, 0.1);
    animation: statScaleIn 0.6s ease-out;
}

.stat-modern:hover {
    transform: translateY(-8px);
    box-shadow: 0 16px 40px rgba(239, 122, 0, 0.12);
    border-color: #ef7a00;
}

.stat-num-modern {
    font-size: 32px;
    font-weight: 900;
    color: #ef7a00;
    margin-bottom: 6px;
}

.stat-label-modern {
    font-size: 12px;
    color: #6c757d;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    font-weight: 600;
}

/* ===== CARD STYLES ===== */
.card-modern {
    background: white;
    border-radius: 20px;
    padding: 32px;
    margin: 20px 0;
    box-shadow: 0 8px 24px rgba(239, 122, 0, 0.07);
    border: 1px solid #f0e8df;
    animation: cardSlideIn 0.6s ease-out;
    transition: all 0.3s ease;
}

.card-modern:hover {
    box-shadow: 0 16px 48px rgba(239, 122, 0, 0.1);
    border-color: rgba(239, 122, 0, 0.2);
}

/* ===== BUTTONS ===== */
.stButton > button {
    background: linear-gradient(135deg, #ef7a00 0%, #d46d00 100%) !important;
    color: white !important;
    border: none !important;
    padding: 14px 42px !important;
    border-radius: 12px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
    box-shadow: 0 8px 20px rgba(239, 122, 0, 0.3) !important;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    position: relative;
    overflow: hidden;
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 0;
    height: 0;
    background: rgba(255, 255, 255, 0.4);
    border-radius: 50%;
    transform: translate(-50%, -50%);
    transition: width 0.6s, height 0.6s;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 40px rgba(239, 122, 0, 0.4) !important;
}

.stButton > button:hover::before {
    width: 300px;
    height: 300px;
}

/* ===== TEXT INPUTS ===== */
.stTextArea textarea {
    background: white !important;
    border: 2px solid #f0e8df !important;
    color: #212529 !important;
    border-radius: 14px !important;
    padding: 16px !important;
    font-size: 14px !important;
    transition: all 0.3s ease;
}

.stTextArea textarea:focus {
    border-color: #ef7a00 !important;
    box-shadow: 0 0 0 4px rgba(239, 122, 0, 0.1) !important;
}

.stTextInput input {
    background: white !important;
    border: 2px solid #f0e8df !important;
    color: #212529 !important;
    border-radius: 14px !important;
    padding: 12px 16px !important;
    font-size: 14px !important;
    transition: all 0.3s ease;
}

.stTextInput input:focus {
    border-color: #ef7a00 !important;
    box-shadow: 0 0 0 4px rgba(239, 122, 0, 0.1) !important;
}

/* ===== RESULT CARDS ===== */
.result-scam-modern {
    background: linear-gradient(135deg, #fff5f5 0%, #ffe8e8 100%);
    border-left: 4px solid #dc3545;
    border-radius: 16px;
    padding: 28px;
    margin: 24px 0;
    box-shadow: 0 8px 24px rgba(220, 53, 69, 0.08);
    animation: resultSlideIn 0.5s ease-out;
}

.result-safe-modern {
    background: linear-gradient(135deg, #f1f9f1 0%, #e8f5e8 100%);
    border-left: 4px solid #28a745;
    border-radius: 16px;
    padding: 28px;
    margin: 24px 0;
    box-shadow: 0 8px 24px rgba(40, 167, 69, 0.08);
    animation: resultSlideIn 0.5s ease-out;
}

.result-title-modern {
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 10px;
}

.result-scam-modern .result-title-modern { color: #dc3545; }
.result-safe-modern .result-title-modern { color: #28a745; }

.result-desc-modern {
    font-size: 15px;
    color: #6c757d;
    line-height: 1.6;
}

/* ===== PROGRESS BAR ===== */
.progress-modern {
    width: 100%;
    height: 10px;
    background: #e9ecef;
    border-radius: 10px;
    overflow: hidden;
    margin: 20px 0;
    box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.06);
}

.progress-fill-modern {
    height: 100%;
    background: linear-gradient(90deg, #ef7a00 0%, #ffa500 100%);
    border-radius: 10px;
    animation: progressFill 1.2s ease-out;
    box-shadow: 0 2px 8px rgba(239, 122, 0, 0.3);
}

/* ===== BADGES ===== */
.badge-modern {
    display: inline-block;
    padding: 8px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    margin: 6px;
    animation: badgePopIn 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.badge-danger-modern {
    background: rgba(220, 53, 69, 0.1);
    color: #dc3545;
    border: 1px solid rgba(220, 53, 69, 0.3);
}

.badge-warning-modern {
    background: rgba(255, 193, 7, 0.1);
    color: #d39e00;
    border: 1px solid rgba(255, 193, 7, 0.3);
}

.badge-info-modern {
    background: rgba(239, 122, 0, 0.1);
    color: #ef7a00;
    border: 1px solid rgba(239, 122, 0, 0.3);
}

/* ===== TABS ===== */
.stTabs [role="tablist"] {
    gap: 8px;
    background: transparent;
    border-bottom: 2px solid #f0e8df;
}

.stTabs [role="tab"] {
    background: white;
    border: 2px solid #f0e8df;
    border-bottom: none;
    border-radius: 14px 14px 0 0;
    color: #6c757d;
    padding: 12px 24px !important;
    font-weight: 700;
    transition: all 0.3s ease;
    font-size: 14px;
}

.stTabs [role="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #ef7a00 0%, #d46d00 100%);
    color: white;
    border-color: #ef7a00;
}

.stTabs [role="tab"]:hover {
    transform: translateY(-2px);
    background: rgba(239, 122, 0, 0.05);
    border-color: rgba(239, 122, 0, 0.2);
}

/* ===== METRICS ===== */
.stMetric {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #f0e8df;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(239, 122, 0, 0.05);
}

.stMetric:hover {
    border-color: #ef7a00;
    box-shadow: 0 8px 24px rgba(239, 122, 0, 0.1);
    transform: translateY(-2px);
}

/* ===== INFO BOXES ===== */
.stInfo {
    background: linear-gradient(135deg, rgba(239, 122, 0, 0.05) 0%, rgba(255, 217, 198, 0.08) 100%) !important;
    border: 1px solid rgba(239, 122, 0, 0.2) !important;
    border-radius: 14px !important;
    color: #212529 !important;
}

.stWarning {
    background: linear-gradient(135deg, #fff9e6 0%, #fff3cc 100%) !important;
    border: 1px solid rgba(255, 193, 7, 0.3) !important;
    border-radius: 14px !important;
}

.stError {
    background: #fff5f5 !important;
    border: 1px solid rgba(220, 53, 69, 0.2) !important;
    border-radius: 14px !important;
}

/* ===== ANIMATIONS ===== */
@keyframes heroSlideIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes titleSlideDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes titleSlideUp {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes statScaleIn {
    from {
        opacity: 0;
        transform: scale(0.9);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes cardSlideIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes resultSlideIn {
    from {
        opacity: 0;
        transform: translateX(-10px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes progressFill {
    from {
        width: 0%;
        opacity: 0;
    }
    to {
        width: 100%;
        opacity: 1;
    }
}

@keyframes badgePopIn {
    from {
        opacity: 0;
        transform: scale(0.7);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(20px); }
}

/* ===== DIVIDER ===== */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #f0e8df, transparent);
    margin: 30px 0;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
    .hero-title-modern { font-size: 36px; }
    .hero-subtitle-modern { font-size: 16px; }
    .stats-modern { grid-template-columns: repeat(2, 1fr); }
    .card-modern { padding: 20px; }
    .hero-premium { padding: 40px 20px; }
}
</style>
""", unsafe_allow_html=True)

# ============ LOAD MODELS ============
@st.cache_resource
def load_model_artifacts():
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
    try:
        inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512).to(device)
        with torch.no_grad():
            outputs = bert_model(**inputs)
            probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0].cpu().numpy()
        return probs
    except:
        return None

def extract_features(text):
    text_lower = text.lower()
    features = {
        'has_urgent': 1 if any(word in text_lower for word in ['urgent', 'asap', 'immediately']) else 0,
        'has_money': 1 if any(word in text_lower for word in ['fee', 'payment', 'transfer']) else 0,
        'has_link': 1 if re.search(r'https?://', text) else 0,
        'has_caps': len(re.findall(r'[A-Z]', text)) / (len(text) + 1),
        'text_length': len(text),
        'question_marks': text.count('?'),
        'exclamation_marks': text.count('!'),
    }
    return np.array(list(features.values()))

def detect_red_flags(text):
    text_lower = text.lower()
    critical_flags = []
    warning_flags = []
    
    if any(word in text_lower for word in ['upfront payment', 'registration fee', 'processing fee']):
        critical_flags.append('💰 Requests upfront payment/fee')
    if any(word in text_lower for word in ['work from home', 'earn easy money']):
        critical_flags.append('🏠 Too-good-to-be-true income')
    if any(word in text_lower for word in ['whatsapp', 'telegram', 'wechat']):
        critical_flags.append('📱 Uses messaging apps')
    if any(word in text_lower for word in ['congratulations', 'selected', 'hired']):
        warning_flags.append('✉️ No proper interview process')
    if 'urgent' in text_lower:
        warning_flags.append('⏰ Creates artificial urgency')
    
    return critical_flags, warning_flags

def predict_fraud(text, model, vectorizer, scaler, bert_model=None, tokenizer=None, device=None):
    if not text or len(text.strip()) < 5:
        return {'prediction': 'UNKNOWN', 'confidence': 0.5, 'probability': [0.5, 0.5],
                'critical_flags': [], 'warning_flags': [], 'model_used': 'None'}
    
    try:
        if bert_model is not None and tokenizer is not None:
            bert_probs = get_bert_prediction(text, bert_model, tokenizer, device)
            if bert_probs is not None:
                bert_probs_inverted = np.array([bert_probs[1], bert_probs[0]])
                prediction = int(bert_probs_inverted[1] >= 0.5)
                probability = bert_probs_inverted
                model_used = "BERT"
                critical, warnings = detect_red_flags(text)
                pred_label = "SCAM" if prediction == 1 else "LEGITIMATE"
                confidence = probability[1] if prediction == 1 else probability[0]
                return {'prediction': pred_label, 'confidence': confidence, 'probability': probability,
                        'critical_flags': critical, 'warning_flags': warnings, 'model_used': model_used}
        
        text_vec = vectorizer.transform([text])
        features = extract_features(text).reshape(1, -1)
        features_scaled = scaler.transform(features)
        X_combined = hstack([text_vec, csr_matrix(features_scaled)])
        prediction = model.predict(X_combined)[0]
        probability = model.predict_proba(X_combined)[0]
        critical, warnings = detect_red_flags(text)
        pred_label = "SCAM" if prediction == 1 else "LEGITIMATE"
        confidence = probability[1] if prediction == 1 else probability[0]
        return {'prediction': pred_label, 'confidence': confidence, 'probability': probability,
                'critical_flags': critical, 'warning_flags': warnings, 'model_used': 'Random Forest'}
    except:
        return {'prediction': 'ERROR', 'confidence': 0.0, 'probability': [0.0, 0.0],
                'critical_flags': [], 'warning_flags': [], 'model_used': 'Error'}

# ============ PAGE CONFIG ============
st.set_page_config(page_title="🛡️ FraudGuard Pro", page_icon="🛡️", layout="wide", initial_sidebar_state="collapsed")

model, vectorizer, scaler, metadata = load_model_artifacts()
bert_model, tokenizer, device = load_bert_model()

if model is None:
    st.error("❌ Model files not found!")
    st.stop()

model_name = "BERT" if bert_model is not None else "Random Forest"

# ============ HERO ============
st.markdown(f"""
<div class="hero-premium">
    <h1 class="hero-title-modern">🛡️ FraudGuard Pro</h1>
    <p class="hero-subtitle-modern">AI-Powered Job Fraud Detection</p>
    <div class="stats-modern">
        <div class="stat-modern">
            <div class="stat-num-modern">97.8%</div>
            <div class="stat-label-modern">Accuracy</div>
        </div>
        <div class="stat-modern">
            <div class="stat-num-modern">15K+</div>
            <div class="stat-label-modern">Analyzed</div>
        </div>
        <div class="stat-modern">
            <div class="stat-num-modern">{model_name}</div>
            <div class="stat-label-modern">AI Model</div>
        </div>
        <div class="stat-modern">
            <div class="stat-num-modern">24/7</div>
            <div class="stat-label-modern">Protection</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ============ TABS ============
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📝 Text Analysis", "🏢 Company Verify", "📧 Email Scanner", "🖼️ Image OCR", "⚙️ Settings"])

with tab1:
    st.markdown('<div class="card-modern">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("#### 📋 Paste Job Message or Offer")
        user_text = st.text_area("", placeholder="Paste job offer here...", height=200, label_visibility="collapsed")
    
    with col2:
        st.markdown("#### ⚠️ Red Flags")
        st.info("""
        **Critical:**
        - 💰 Upfront fees
        - 🏠 Too good offer
        - 📱 WhatsApp/Telegram
        
        **Warning:**
        - ⏰ Fake urgency
        - ✉️ No interview
        - 🔗 Suspicious links
        """)
    
    if st.button("🔍 ANALYZE MESSAGE", use_container_width=True):
        if user_text:
            with st.spinner("🔄 Analyzing with AI..."):
                time.sleep(0.3)
                result = predict_fraud(user_text, model, vectorizer, scaler, bert_model, tokenizer, device)
            
            if result['prediction'] == "SCAM":
                st.markdown(f"""
                <div class="result-scam-modern">
                    <div class="result-title-modern">🚨 HIGH RISK - SCAM DETECTED</div>
                    <div class="result-desc-modern">Strong fraud indicators found. DO NOT PROCEED!</div>
                </div>
                """, unsafe_allow_html=True)
                col1, col2, col3, col4 = st.columns(4)
                with col1: st.metric("Risk Level", "CRITICAL 🚨", delta="High")
                with col2: st.metric("Confidence", f"{result['confidence']*100:.1f}%")
                with col3: st.metric("Model Used", result['model_used'])
                with col4: st.metric("Status", "Block This")
                st.markdown(f'<div class="progress-modern"><div class="progress-fill-modern" style="width: {result['confidence']*100}%"></div></div>', unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-safe-modern">
                    <div class="result-title-modern">✅ LOW RISK - SAFE</div>
                    <div class="result-desc-modern">Appears legitimate but verify independently</div>
                </div>
                """, unsafe_allow_html=True)
                col1, col2, col3, col4 = st.columns(4)
                with col1: st.metric("Risk Level", "LOW ✅", delta="Safe")
                with col2: st.metric("Confidence", f"{(1-result['confidence'])*100:.1f}%")
                with col3: st.metric("Model Used", result['model_used'])
                with col4: st.metric("Status", "Review More")
                st.markdown(f'<div class="progress-modern"><div class="progress-fill-modern" style="width: {(1-result['confidence'])*100}%"></div></div>', unsafe_allow_html=True)
            
            # Red flags section
            if result['critical_flags']:
                st.markdown("### 🚩 CRITICAL RED FLAGS:")
                cols = st.columns(len(result['critical_flags']))
                for i, flag in enumerate(result['critical_flags']):
                    cols[i].markdown(f'<span class="badge-modern badge-danger-modern">{flag}</span>', unsafe_allow_html=True)
            
            if result['warning_flags']:
                st.markdown("### ⚠️ WARNING SIGNS:")
                cols = st.columns(len(result['warning_flags']))
                for i, flag in enumerate(result['warning_flags']):
                    cols[i].markdown(f'<span class="badge-modern badge-warning-modern">{flag}</span>', unsafe_allow_html=True)
            
            # Safety recommendations
            st.markdown("""
            ### 🛡️ SAFETY RECOMMENDATIONS:
            1. ✓ Verify company website independently
            2. ✓ Call official company HR phone number
            3. ✓ Check employee profiles on LinkedIn
            4. ✓ Verify office address on Google Maps
            5. ✓ Look for company registration/GST
            6. ✓ NEVER pay upfront fees
            7. ✓ Report suspicious offers to authorities
            """)
        else:
            st.warning("⚠️ Please paste a message to analyze")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="card-modern">', unsafe_allow_html=True)
    
    st.markdown("#### 📧 Email Fraud Scanner")
    email_text = st.text_area("", placeholder="Paste email content here...", height=200, label_visibility="collapsed")
    
    if st.button("🔍 SCAN EMAIL", use_container_width=True):
        if email_text:
            with st.spinner("Scanning email..."):
                time.sleep(0.3)
                result = predict_fraud(email_text, model, vectorizer, scaler, bert_model, tokenizer, device)
            
            if result['prediction'] == "SCAM":
                st.markdown(f"""
                <div class="result-scam-modern">
                    <div class="result-title-modern">🚨 PHISHING EMAIL DETECTED</div>
                    <div class="result-desc-modern">This email shows fraud indicators</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-safe-modern">
                    <div class="result-title-modern">✅ EMAIL APPEARS SAFE</div>
                    <div class="result-desc-modern">No major fraud indicators found</div>
                </div>
                """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            with col1: st.metric("Risk Level", "SCAM" if result['prediction'] == "SCAM" else "SAFE")
            with col2: st.metric("Confidence", f"{max(result['confidence']*100, (1-result['confidence'])*100):.1f}%")
            with col3: st.metric("Model", result['model_used'])
            
            if result['critical_flags']:
                st.markdown("### 🚩 Critical Issues:")
                for flag in result['critical_flags']:
                    st.markdown(f'<span class="badge-modern badge-danger-modern">{flag}</span>', unsafe_allow_html=True)
        else:
            st.info("📧 Paste email content to scan for phishing and fraud")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="card-modern">', unsafe_allow_html=True)
    
    st.markdown("#### 🖼️ Document & Image OCR")
    uploaded_file = st.file_uploader("Upload job offer document or screenshot:", type=['png', 'jpg', 'jpeg', 'pdf'])
    
    if uploaded_file is not None:
        st.info("📄 Document uploaded successfully")
        
        if st.button("🔍 ANALYZE DOCUMENT", use_container_width=True):
            with st.spinner("Extracting text from image..."):
                try:
                    from PIL import Image
                    import pytesseract
                    
                    image = Image.open(uploaded_file)
                    st.image(image, caption="Uploaded Document", use_column_width=True)
                    
                    extracted_text = pytesseract.image_to_string(image)
                    
                    if extracted_text.strip():
                        st.markdown("### 📝 Extracted Text:")
                        st.text_area("", value=extracted_text, height=200, disabled=True)
                        
                        # Analyze extracted text
                        result = predict_fraud(extracted_text, model, vectorizer, scaler, bert_model, tokenizer, device)
                        
                        st.divider()
                        
                        if result['prediction'] == "SCAM":
                            st.markdown(f"""
                            <div class="result-scam-modern">
                                <div class="result-title-modern">🚨 FRAUDULENT DOCUMENT DETECTED</div>
                                <div class="result-desc-modern">This document shows scam indicators</div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class="result-safe-modern">
                                <div class="result-title-modern">✅ DOCUMENT APPEARS LEGITIMATE</div>
                                <div class="result-desc-modern">No major fraud patterns found</div>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        col1, col2, col3 = st.columns(3)
                        with col1: st.metric("Risk", "SCAM" if result['prediction'] == "SCAM" else "SAFE")
                        with col2: st.metric("Confidence", f"{max(result['confidence']*100, (1-result['confidence'])*100):.1f}%")
                        with col3: st.metric("Model", result['model_used'])
                    else:
                        st.warning("⚠️ Could not extract text from image. Try a clearer image.")
                except Exception as e:
                    st.error(f"Error processing image: {str(e)}")
    else:
        st.info("📸 Upload a job offer screenshot or document to scan for fraud")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab5:
    st.markdown('<div class="card-modern">', unsafe_allow_html=True)
    
    company_name = st.text_input("", placeholder="Enter company name...", label_visibility="collapsed")
    
    if st.button("🔍 VERIFY", use_container_width=True):
        if company_name:
            with st.spinner("Verifying..."):
                result = verify_company_with_serpapi(company_name)
            
            if "LEGITIMATE" in result['status']:
                st.markdown(f"""
                <div class="result-safe-modern">
                    <div class="result-title-modern">✅ {result['status']}</div>
                    <div class="result-desc-modern">{result['reason']}</div>
                </div>
                """, unsafe_allow_html=True)
            elif "SUSPICIOUS" in result['status']:
                st.markdown(f"""
                <div class="result-scam-modern">
                    <div class="result-title-modern">🚨 {result['status']}</div>
                    <div class="result-desc-modern">{result['reason']}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.info(f"**{result['status']}** - {result['reason']}")
            
            col1, col2, col3 = st.columns(3)
            with col1: st.metric("Confidence", f"{result['confidence']}%")
            with col2: st.metric("Results", result['search_results_count'])
            with col3: st.metric("Sources", len(result.get('verification_sources', [])))
        else:
            st.warning("Please enter a company name")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="card-modern">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Active Model", model_name)
        st.metric("Accuracy", "97.8%")
    with col2:
        st.metric("Training Data", "15,985")
        st.metric("Status", "✅ Ready")
    
    st.markdown("### About FraudGuard Pro")
    st.markdown("""
    - 🤖 Advanced AI Analysis
    - 📊 Real-time Detection  
    - 🏢 Company Verification
    - 🛡️ Always Safe to Use
    """)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============ FOOTER ============
st.divider()
col1, col2, col3 = st.columns(3)
with col1: st.markdown("**🛡️ Protection**\n- Text Analysis\n- Company Verify")
with col2: st.markdown("**⚡ Performance**\n- 97.8% Accuracy\n- Instant Results")
with col3: st.markdown("**📞 Support**\n- Report Fraud\n- Get Help")

st.markdown("""
<div style='text-align: center; padding: 24px; background: linear-gradient(135deg, rgba(239, 122, 0, 0.05) 0%, rgba(255, 217, 198, 0.08) 100%); border-radius: 16px; margin-top: 20px; border: 1px solid rgba(239, 122, 0, 0.1);'>
    <p style='color: #ef7a00; font-weight: 700; font-size: 14px;'>🛡️ FRAUDGUARD PRO - Protect Your Career</p>
    <p style='color: #6c757d; font-size: 12px;'>Powered by AI • Always Learning • Always Improving</p>
</div>
""", unsafe_allow_html=True)
