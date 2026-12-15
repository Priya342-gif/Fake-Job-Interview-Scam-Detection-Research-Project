"""
🚨 Fraud Detection Keywords Module
3-Layer Hybrid System: Critical Flags + Suspicious Flags + Legitimate Keywords
"""

# ============================================================
# CRITICAL RED FLAGS - INSTANT FRAUD CLASSIFICATION
# ============================================================
CRITICAL_FRAUD_KEYWORDS = {
    # Payment/Money Related
    'otp': ['otp', 'one time password', 'verification code'],
    'upi': ['upi pin', 'upi code', 'upi password', 'send via upi', 'transfer to upi'],
    'bank_details': ['bank account', 'account number', 'ifsc code', 'bank password', 'net banking password'],
    'cvv': ['cvv', 'card verification', 'cvv number', 'security code'],
    'card_details': ['credit card', 'debit card', 'card details', 'card number', 'expiry date'],
    'advance_fees': ['registration fee', 'processing fee', 'upfront fee', 'deposit amount', 'advance payment', 'initial investment', 'background verification fee', 'verification fee', 'document fee', 'admin fee', 'training fee'],
    'payment_demand': ['send money', 'transfer amount', 'pay now', 'submit payment', 'wire transfer', 'pay for verification', 'pay for background check'],
    
    # Digital Payment Methods
    'digital_payment': ['google pay', 'phone pe', 'paytm', 'direct bank transfer', 'money transfer'],
    
    # Password/PIN Related
    'password': ['password', 'login credentials', 'admin password', 'system password'],
    'pin': ['pin code', 'personal identification number', 'atm pin'],
    
    # Other Critical Indicators
    'otp_phishing': ['verify otp', 'confirm otp', 'enter otp', 'send otp'],
}

# ============================================================
# SUSPICIOUS RED FLAGS - SEND TO BERT FOR ANALYSIS
# ============================================================
SUSPICIOUS_RED_FLAGS = {
    'too_good_offer': ['guaranteed job', 'guaranteed income', 'guaranteed salary', 'work from home', 'earn easy money', 'passive income'],
    'high_salary': ['₹100,000', '₹1,00,000', '₹50,000/month', 'high salary', 'unlimited income'],
    'no_experience': ['no experience needed', 'zero experience', 'fresher friendly', 'beginner friendly'],
    'no_interview': ['no interview', 'direct hiring', 'guaranteed selection', 'immediate hiring'],
    'urgent_joining': ['urgent joining', 'immediate joining', 'asap', 'hurry up', 'limited positions', 'apply now'],
    'messaging_only': ['whatsapp only', 'telegram only', 'wechat only', 'contact on whatsapp', 'whatsapp:'],
    'unrealistic_benefits': ['work 1 hour', 'work 2 hours', 'daily payment', 'instant payment'],
    'suspicious_contact': ['sms to apply', 'reply to email', 'send resume to private email', 'personal email'],
}

# ============================================================
# LEGITIMATE KEYWORDS - BOOST SAFE CLASSIFICATION
# ============================================================
LEGITIMATE_KEYWORDS = {
    # Official Job Application
    'application': ['job application', 'apply now', 'application received', 'application under review', 'shortlisted'],
    'interview': ['interview scheduled', 'hr interview', 'technical interview', 'interview round', 'interview date', 'interview time'],
    
    # Recruitment Process
    'recruitment': ['recruitment process', 'recruitment team', 'recruitment phase', 'hiring process', 'onboarding'],
    'job_details': ['job description', 'job title', 'job profile', 'eligibility criteria', 'required qualifications'],
    'vacancy': ['vacancy available', 'position available', 'opening for', 'we are hiring'],
    
    # Legitimate Assessment
    'assessment': ['online assessment', 'skill assessment', 'resume screening', 'document verification', 'background verification'],
    'official_process': ['offer letter', 'appointment letter', 'employment contract', 'official email', 'company website'],
    
    # Salary & Benefits
    'salary': ['monthly salary', 'annual package', 'ctc', 'salary structure', 'payroll', 'employee benefits', 'paid leave'],
    'employment_terms': ['probation period', 'notice period', 'employment contract', 'joining date', 'work responsibilities'],
    
    # Company Details
    'company': ['official company email', 'company address', 'hr department', 'company website', 'official job portal', 'careers page'],
    'official_contact': ['contact hr', 'hr contact', 'careers@', '.com', '.in', 'email us'],
    
    # Joining & Onboarding
    'onboarding': ['employee onboarding', 'training schedule', 'work induction', 'reporting manager', 'employee id'],
    'professional': ['company policies', 'code of conduct', 'work schedule', 'office location'],
}

# ============================================================
# HYBRID DETECTION FUNCTION
# ============================================================

def detect_fraud_keywords(text):
    """
    3-Layer Fraud Detection:
    Layer 1: Critical Red Flags → INSTANT FRAUD
    Layer 2: Suspicious Red Flags + Legitimate Keywords → BERT Analysis
    Layer 3: Return analysis for BERT prediction
    
    Important: Check for NEGATIONS (no, not, never, without) before flagging
    """
    text_lower = text.lower()
    
    detection_result = {
        'critical_flags': [],
        'suspicious_flags': [],
        'legitimate_flags': [],
        'classification': None,
        'confidence': 0.0
    }
    
    # ========== LAYER 1: CHECK CRITICAL RED FLAGS ==========
    # But exclude if preceded by negation words
    negation_words = ['no ', 'not ', 'never ', 'without ', 'no need', 'not required', 'not asking', "don't ask"]
    
    for category, keywords in CRITICAL_FRAUD_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                # Check if this keyword is negated
                is_negated = False
                for neg in negation_words:
                    if f"{neg}{keyword}" in text_lower or f"{neg} {keyword}" in text_lower:
                        is_negated = True
                        break
                
                # Also check if keyword appears after negation in same sentence
                sentences = text_lower.split('.')
                for sentence in sentences:
                    if keyword in sentence and any(neg in sentence for neg in negation_words):
                        # Check order: negation should come before or close to keyword
                        for neg in negation_words:
                            if neg in sentence:
                                neg_pos = sentence.find(neg)
                                keyword_pos = sentence.find(keyword)
                                if neg_pos < keyword_pos:  # Negation comes before keyword
                                    is_negated = True
                
                if not is_negated:
                    detection_result['critical_flags'].append(keyword)
    
    # If ANY critical flag found → INSTANT FRAUD
    if detection_result['critical_flags']:
        detection_result['classification'] = 'FRAUD'
        detection_result['confidence'] = 0.95
        return detection_result
    
    # ========== LAYER 2: CHECK SUSPICIOUS RED FLAGS ==========
    suspicious_count = 0
    for category, keywords in SUSPICIOUS_RED_FLAGS.items():
        for keyword in keywords:
            if keyword in text_lower:
                # Also check negation for suspicious keywords
                is_negated = any(f"{neg}{keyword}" in text_lower or f"{neg} {keyword}" in text_lower 
                               for neg in negation_words)
                if not is_negated:
                    detection_result['suspicious_flags'].append(keyword)
                    suspicious_count += 1
    
    # ========== LAYER 3: CHECK LEGITIMATE KEYWORDS ==========
    legitimate_count = 0
    for category, keywords in LEGITIMATE_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                detection_result['legitimate_flags'].append(keyword)
                legitimate_count += 1
    
    # If more legitimate keywords than suspicious → Likely SAFE
    if legitimate_count > suspicious_count * 2:
        detection_result['classification'] = 'SAFE'
        detection_result['confidence'] = 0.85
        return detection_result
    
    # If suspicious flags found but no clear verdict → Send to BERT
    if suspicious_count > 0:
        detection_result['classification'] = 'SUSPICIOUS'
        detection_result['confidence'] = 0.5
        return detection_result
    
    # No flags found → Send to BERT for analysis
    detection_result['classification'] = None  # Let BERT decide
    return detection_result


def get_fraud_analysis(text):
    """
    Get comprehensive fraud analysis with keyword detection + confidence
    """
    result = detect_fraud_keywords(text)
    
    analysis = {
        'keyword_verdict': result['classification'],
        'critical_flags_found': len(result['critical_flags']) > 0,
        'suspicious_flags_found': len(result['suspicious_flags']) > 0,
        'legitimate_flags_found': len(result['legitimate_flags']) > 0,
        'critical_flags': list(set(result['critical_flags'])),  # Remove duplicates
        'suspicious_flags': list(set(result['suspicious_flags'])),
        'legitimate_flags': list(set(result['legitimate_flags'])),
        'keyword_confidence': result['confidence'],
        'send_to_bert': result['classification'] is None or result['classification'] == 'SUSPICIOUS'
    }
    
    return analysis


# ============================================================
# TEST FUNCTION
# ============================================================

if __name__ == "__main__":
    test_messages = [
        ("FRAUD", "Send ₹5000 registration fee via UPI to fraudster@upi. We need your OTP for verification."),
        ("FRAUD", "Job approved! Confirm your bank account number and ATM PIN for salary deposit."),
        ("SUSPICIOUS", "Work from home, guaranteed income ₹100,000/month. No interview required. Urgent hiring."),
        ("SAFE", "Interview scheduled for next Friday 2 PM. Please bring your resume and credentials. Contact: hr@company.com"),
        ("SAFE", "Job description: Senior Developer, 5+ years experience. Apply at careers.company.com"),
    ]
    
    print("=" * 80)
    print("FRAUD KEYWORD DETECTION - TEST RESULTS")
    print("=" * 80)
    
    for expected, msg in test_messages:
        analysis = get_fraud_analysis(msg)
        verdict = analysis['keyword_verdict'] or "BERT_REQUIRED"
        
        print(f"\nExpected: {expected}, Got: {verdict}")
        print(f"Text: {msg[:70]}...")
        print(f"Critical: {analysis['critical_flags']}")
        print(f"Suspicious: {analysis['suspicious_flags']}")
        print(f"Legitimate: {analysis['legitimate_flags']}")
        print(f"Confidence: {analysis['keyword_confidence']:.2f}")
        print(f"Send to BERT: {analysis['send_to_bert']}")
    
    print("\n" + "=" * 80)
