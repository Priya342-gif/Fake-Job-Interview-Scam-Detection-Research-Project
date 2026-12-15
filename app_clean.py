"""
Fraud Detection Web Application - CLEAN VERSION
===============================================
Complete fraud detection with rule-based analysis
"""

import streamlit as st
import re
import os
from dotenv import load_dotenv

load_dotenv()

# Page config
st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="🔍",
    layout="wide"
)

# CSS
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    font-weight: bold;
    text-align: center;
    color: #1f77b4;
    margin-bottom: 1rem;
}
.company-box {
    padding: 2rem;
    border-radius: 10px;
    margin: 1rem 0;
}
.legit-company {
    background-color: #e8f5e9;
    border-left: 5px solid #4caf50;
}
.fake-company {
    background-color: #ffebee;
    border-left: 5px solid #f44336;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="main-header">🔍 Job/Interview Fraud Detection System</p>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">Protect yourself from job scams with AI-powered analysis</p>', unsafe_allow_html=True)

def detect_red_flags(text):
    """Detect fraud indicators"""
    text_lower = text.lower()
    critical_flags = []
    warning_flags = []
    
    # Money Request
    money_patterns = [
        r'pay.*₹\s*\d+', r'pay.*rs\s*\d+', r'pay.*\$\s*\d+', r'pay\s+\d+',
        r'send.*₹\s*\d+', r'send.*rs\s*\d+',
        'registration fee', 'training fee', 'processing fee',
        'pay now', 'send money', 'payment required'
    ]
    
    if any(re.search(pattern, text_lower) for pattern in money_patterns):
        critical_flags.append("💰 Money Request Before Job")
    
    # Sensitive Info
    if any(word in text_lower for word in ['send otp', 'share password', 'cvv', 'bank password']):
        critical_flags.append("🔐 Sensitive Info Request")
    
    # No Interview
    if any(phrase in text_lower for phrase in ['selected without interview', 'no interview required']):
        critical_flags.append("⚠️ No Interview Selection")
    
    # WhatsApp Only
    if any(pattern in text_lower for pattern in ['whatsapp only', 'contact on whatsapp']):
        critical_flags.append("📱 WhatsApp Only Communication")
    
    # Warnings
    if text.count('!') > 5:
        warning_flags.append("❗ Excessive Exclamations")
    
    if any(word in text_lower for word in ['urgent', 'immediate', 'act fast', 'hurry']):
        warning_flags.append("⏰ Urgency Pressure")
    
    if re.search(r'\b(ur|pls|plz|gud)\b', text_lower):
        warning_flags.append("📝 Poor Grammar")
    
    return critical_flags, warning_flags

def predict_fraud(text):
    """Fraud prediction with rule-based logic"""
    
    if not text or len(text.strip()) < 5:
        return {
            'prediction': 'UNKNOWN',
            'confidence': 0.5,
            'critical_flags': [],
            'warning_flags': []
        }
    
    critical, warnings = detect_red_flags(text)
    text_lower = text.lower()
    
    # Calculate scam score
    scam_score = 0.0
    
    # Money request = instant high score
    money_patterns = [
        r'pay.*₹\s*\d+', r'pay.*rs\s*\d+', r'pay\s+\d+',
        'registration fee', 'training fee', 'pay now'
    ]
    if any(re.search(pattern, text_lower) for pattern in money_patterns):
        scam_score = 0.95
    
    # Critical flags
    if len(critical) >= 1:
        scam_score = max(scam_score, 0.9)
    
    # Scam keywords
    scam_keywords = ['selected without interview', 'whatsapp only', 'urgent', 
                     'congratulations selected', 'otp', 'password']
    scam_count = sum(1 for keyword in scam_keywords if keyword in text_lower)
    scam_score += min(scam_count * 0.15, 0.4)
    
    # Legit keywords (reduce score)
    legit_keywords = ['thank you for applying', 'interview scheduled', 
                      'we will contact', 'under consideration']
    legit_count = sum(1 for keyword in legit_keywords if keyword in text_lower)
    scam_score -= min(legit_count * 0.2, 0.4)
    
    # Warnings
    if len(warnings) >= 3:
        scam_score += 0.2
    
    # Clip
    scam_score = max(0.0, min(1.0, scam_score))
    
    # Decision
    if scam_score >= 0.6:
        prediction = "SCAM"
        confidence = scam_score
    elif scam_score <= 0.3:
        prediction = "LEGITIMATE"
        confidence = 1 - scam_score
    else:
        prediction = "SCAM" if scam_score > 0.45 else "LEGITIMATE"
        confidence = scam_score if prediction == "SCAM" else (1 - scam_score)
    
    confidence = max(confidence, 0.65)
    
    return {
        'prediction': prediction,
        'confidence': confidence,
        'critical_flags': critical,
        'warning_flags': warnings
    }

# Main Interface
st.header("📝 Analyze Job/Interview Message")

text_input = st.text_area(
    "Paste the job posting or interview message here:",
    height=200,
    placeholder="Example: Congratulations! You are selected. Send ₹5000 for training..."
)

if st.button("🔍 Analyze Text", type="primary"):
    if text_input.strip():
        with st.spinner("Analyzing..."):
            result = predict_fraud(text_input)
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                if result['prediction'] == 'SCAM':
                    st.markdown(f"""
                    <div class="company-box fake-company">
                        <h2 style="color: #f44336;">🚨 SCAM DETECTED</h2>
                        <p style="font-size: 1.5rem;">Confidence: {result['confidence']:.1%}</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="company-box legit-company">
                        <h2 style="color: #4caf50;">✅ APPEARS LEGITIMATE</h2>
                        <p style="font-size: 1.5rem;">Confidence: {result['confidence']:.1%}</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            with col2:
                st.metric("Scam Probability", f"{result['confidence']:.1%}")
                st.caption("Rule-Based Detection")
            
            if result['critical_flags']:
                st.error("**🚨 Critical Red Flags:**")
                for flag in result['critical_flags']:
                    st.write(f"- {flag}")
            
            if result['warning_flags']:
                st.warning("**⚠️ Warning Signs:**")
                for flag in result['warning_flags']:
                    st.write(f"- {flag}")
    else:
        st.warning("Please enter some text to analyze.")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #666;'>🔒 Stay safe | Never pay fees for job opportunities</p>",
    unsafe_allow_html=True
)
