"""
🛡️ COMPREHENSIVE JOB FRAUD DETECTION SYSTEM
Based on research from Norton, FTC, McAfee, Bitdefender, Indeed, LinkedIn
Version 3.0 - With Detailed Explanations for Every Flag

Each keyword/phrase includes:
- Why it's suspicious (fraud) or genuine (legitimate)
- Real-world context
- How scammers use it
"""

import re
from typing import Dict, List, Tuple

# ============================================================
# LAYER 1: CRITICAL FRAUD INDICATORS (INSTANT SCAM)
# ============================================================
# These indicate 95%+ probability of fraud
CRITICAL_FRAUD_PATTERNS = {
    'payment_requests': {
        'keywords': [
            'send money', 'transfer funds', 'wire transfer', 'bank transfer',
            'payment needed', 'deposit required', 'pay upfront', 'submit payment',
            'send via upi', 'google pay', 'phonpe', 'paytm', 'mobile payment',
        ],
        'weight': 0.95,
        'why_suspicious': 'Legitimate employers NEVER ask candidates to pay money. All hiring costs are covered by the company. This is the #1 indicator of job scams.',
        'real_world_example': 'Scammers ask for "processing fee" or "registration fee" before employment starts, keeping the money.',
        'description': 'Direct payment requests (Legitimate jobs never ask for payment)'
    },
    
    'fee_requests': {
        'keywords': [
            'registration fee', 'processing fee', 'training fee', 'admin fee',
            'verification fee', 'background check fee', 'document fee',
            'security deposit', 'refundable deposit', 'application fee',
        ],
        'weight': 0.95,
        'why_suspicious': 'Scammers disguise payment requests as "fees". Background checks and training are ALWAYS paid by the employer, never by the employee.',
        'real_world_example': 'FTC data shows 80% of job scam victims paid some type of "fee" before realizing it was a scam.',
        'description': 'Various types of upfront fees'
    },
    
    'payment_methods': {
        'keywords': [
            'upi:', 'google pay:', 'phonpe:', 'paytm:', 'personal account',
            'private account', 'personal mobile', 'transfer to my account',
            'send to this mobile', 'whatsapp payment',
        ],
        'weight': 0.90,
        'why_suspicious': 'Legitimate companies use official business accounts and banking channels. Personal payment methods = scammer trying to hide their identity.',
        'real_world_example': 'Scammers ask you to send money via personal UPI IDs or mobile wallets to avoid tracing.',
        'description': 'Personal payment methods instead of company accounts'
    },
    
    'sensitive_information': {
        'keywords': [
            'otp', 'one time password', 'verification code', 'password required',
            'bank account number', 'account details', 'ifsc code', 'routing number',
            'cvv', 'card verification', 'security code', 'pin number', 'atm pin',
            'net banking password', 'credentials', 'login details', 'access code',
        ],
        'weight': 0.95,
        'why_suspicious': 'No legitimate employer needs your OTP, CVV, or passwords. This is classic identity theft. Banks, companies, and government never ask this.',
        'real_world_example': 'Scammers use stolen sensitive info to access bank accounts and commit fraud in your name.',
        'description': 'Requests for sensitive financial/personal information'
    },
    
    'identity_theft': {
        'keywords': [
            'social security number', 'ssn', 'tax id', 'passport number',
            'driver license', 'aadhaar number', 'pan card', 'voter id',
            'bank account', 'credit card number', 'full banking details',
        ],
        'weight': 0.95,
        'why_suspicious': 'Scammers ask for identity documents BEFORE employment to commit identity theft. Legitimate jobs verify these only AFTER hiring.',
        'real_world_example': 'Stolen Aadhaar/PAN numbers are used for loans and illegal activities in victims\' names.',
        'description': 'Identity/document information requests'
    },
    
    'suspicious_contact': {
        'keywords': [
            'whatsapp only', 'telegram only', 'contact on whatsapp', 'text me',
            'dm on facebook', 'skype only', 'personal email:', '@gmail.com',
            '@yahoo.com', '@hotmail.com', 'personal contact', 'my number',
        ],
        'weight': 0.85,
        'why_suspicious': 'Real companies use official email addresses (company.com) and phone numbers. Personal/messaging apps = scammer avoiding accountability.',
        'real_world_example': 'Scammers use burner numbers and free email to avoid being traced or shut down.',
        'description': 'Communication via personal/informal channels only'
    },
}

# ============================================================
# LAYER 2: HIGH-RISK RED FLAGS (LIKELY FRAUD)
# ============================================================
# Combined with context, indicates 60-80% fraud probability
HIGH_RISK_FLAGS = {
    'too_good_offer': {
        'keywords': [
            'guaranteed job', 'guaranteed income', 'guaranteed salary', 'guaranteed hiring',
            'unlimited income', 'passive income', 'earn easy money', 'work 1 hour',
            'work 2 hours', 'daily income', 'instant payment', 'quick money',
            'high salary', 'salary ₹100000', '₹1,00,000+', '₹2,00,000+',
        ],
        'weight': 0.70,
        'why_suspicious': 'Realistic jobs have market-based salaries. Promising ₹100K/month for 1 hour work is impossible - no business model works like this.',
        'real_world_example': 'Task scams increased from 5.6% to 40% of job scams in 2024 by promising unrealistic income.',
        'description': 'Unrealistically good offers compared to market rates'
    },
    
    'no_interview': {
        'keywords': [
            'no interview', 'no interview needed', 'no interview required',
            'skip interview', 'direct hiring', 'guaranteed selection', 'immediate hiring',
            'instant selection', 'hire immediately', 'instant job', 'direct offer',
        ],
        'weight': 0.75,
        'why_suspicious': 'Every legitimate job has an interview to assess qualifications. Skipping this means no real vetting happened - classic scam tactic.',
        'real_world_example': 'Scammers offer "instant jobs" to low-effort victims who won\'t verify the company.',
        'description': 'Skipping standard interview process'
    },
    
    'urgency_pressure': {
        'keywords': [
            'urgent', 'asap', 'hurry', 'act now', 'apply now', 'limited positions',
            'filling fast', 'expires today', 'deadline today', '24 hours', '48 hours',
            'must apply today', 'last day', 'final call', 'opportunity closing',
        ],
        'weight': 0.65,
        'why_suspicious': 'Scammers use artificial urgency to prevent you from thinking/researching. Real jobs don\'t pressure you with time limits.',
        'real_world_example': '28% of young adults report scams that start with casual contact and pressure to act fast.',
        'description': 'Artificial urgency and pressure tactics'
    },
    
    'unsolicited_contact': {
        'keywords': [
            'contacted you randomly', 'saw your profile', 'found your resume',
            'selected you', 'perfect match', 'your profile caught', 'impressed by you',
            'without application', 'without applying', 'no application needed',
        ],
        'weight': 0.70,
        'why_suspicious': '80% of job scam victims reported that the SCAMMER initiated contact. Real recruiters contact people who applied or are referred.',
        'real_world_example': 'Scammers use LinkedIn/job sites to randomly message people with fake job offers.',
        'description': 'Unexpected contact without application or formal process'
    },
    
    'vague_details': {
        'keywords': [
            'job title: job', 'position: work', 'company: company',
            'flexible schedule', 'work whenever', 'work from anywhere',
            'any location', 'no specific role', 'duties to be decided',
        ],
        'weight': 0.60,
        'why_suspicious': 'Real jobs have specific titles, locations, and responsibilities. Vague postings = scammer trying to appeal to everyone.',
        'real_world_example': '18-22% of jobs posted on job boards are "ghost jobs" - fake postings with intentionally vague details.',
        'description': 'Vague or inconsistent job details'
    },
}

# ============================================================
# LAYER 3: LEGITIMATE INDICATORS (SAFE)
# ============================================================
# Strong indicators of genuine job offers
LEGITIMATE_INDICATORS = {
    'official_process': {
        'keywords': [
            'application received', 'application under review', 'shortlisted for interview',
            'interview scheduled', 'technical interview', 'hr interview', 'interview round',
            'skill assessment', 'resume screening', 'document verification',
            'background verification', 'offer letter', 'appointment letter',
            'recruitment process', 'hiring process', 'onboarding',
        ],
        'weight': 0.95,
        'why_genuine': 'Legitimate companies follow standard recruitment steps. These are industry-standard practices used by all real employers.',
        'real_world_example': 'Real companies: Application → Screening → Interview → Assessment → Offer → Verification → Joining',
        'description': 'Formal recruitment process followed'
    },
    
    'professional_communication': {
        'keywords': [
            'official company email', 'company email:', '@company', 'careers@',
            'hr@', 'recruit@', 'talent@', 'official website', 'company website',
            'careers page', '.com', '.in', '.co.uk', '.org', 'phone number',
            'office address', 'company address',
        ],
        'weight': 0.90,
        'why_genuine': 'Official email addresses prove the company exists and is identifiable. Personal emails can be verified by calling the company directly.',
        'real_world_example': 'Real companies: careers@company.com, +91-XX-XXXX-XXXX, registered office address',
        'description': 'Official company communication channels'
    },
    
    'salary_benefits': {
        'keywords': [
            'monthly salary', 'annual salary', 'annual package', 'ctc', 'salary structure',
            'salary breakdown', 'payroll', 'payment schedule', 'employee benefits',
            'health insurance', 'paid leave', 'bonus', 'annual bonus',
            'performance bonus', 'work benefits', 'vacation days',
        ],
        'weight': 0.85,
        'why_genuine': 'Real companies clearly state compensation because it\'s a legal employment contract. Transparency shows legitimacy.',
        'real_world_example': 'Offer letter specifies: Monthly ₹60,000 + Annual Bonus ₹75,000 + Benefits + Leave policy',
        'description': 'Detailed salary and benefits mentioned'
    },
    
    'contract_terms': {
        'keywords': [
            'employment contract', 'contract terms', 'probation period', 'notice period',
            'terms and conditions', 'joining date', 'start date', 'employment type',
            'job title', 'reporting manager', 'reporting to', 'position details',
            'role responsibilities', 'job description', 'eligibility criteria',
        ],
        'weight': 0.90,
        'why_genuine': 'Legal employment contracts protect both employer and employee. These detailed terms prove it\'s a formal, legitimate offer.',
        'real_world_example': 'Legal contract specifies: Probation 6 months, Notice 30 days, Reporting to Manager XYZ, Start date Jan 1',
        'description': 'Clear employment terms and conditions'
    },
    
    'no_payment_requests': {
        'keywords': [
            'no registration fee', 'no payment needed', 'no upfront cost',
            'no deposit required', 'no fee', 'free application', 'at no cost',
            'company covers', 'we provide', 'we arrange', 'complimentary',
        ],
        'weight': 0.95,
        'why_genuine': 'Real companies explicitly state no fees because they know scammers ask for money. This reassurance is a sign of legitimacy.',
        'real_world_example': 'Real companies: "No registration fees or security deposits required. All costs covered by the company."',
        'description': 'Explicitly stating no payment required'
    },
    
    'transparency': {
        'keywords': [
            'transparent process', 'clear requirements', 'full details',
            'all information', 'complete job description', 'full responsibility',
            'required qualifications', 'required skills', 'required experience',
            'work schedule', 'work hours', 'location details',
        ],
        'weight': 0.80,
        'why_genuine': 'Transparency builds trust and attracts qualified candidates. Real companies openly share everything needed to make an informed decision.',
        'real_world_example': 'Real posting: Requires 5+ years Python, Monday-Friday 9-6 IST, Bangalore office',
        'description': 'Transparent and detailed information'
    },
}

# ============================================================
# PHRASE-LEVEL PATTERNS (Context Analysis)
# ============================================================

FRAUD_PHRASES = [
    r'send.*registration.*fee.*\d+',
    r'pay.*before.*joining',
    r'deposit.*money.*first',
    r'transfer.*to.*account',
    r'send.*otp.*verify',
    r'confirm.*bank.*details',
    r'provide.*password',
    r'earn.*₹\d+.*per.*hour',
    r'work.*hour.*₹\d+',
    r'guaranteed.*₹\d+',
    r'no.*interview.*needed',
    r'direct.*hire',
    r'hurry.*apply',
    r'limited.*positions.*left',
    r'expires?.*today',
    r'must.*apply.*now',
]

LEGITIMATE_PHRASES = [
    r'interview\s+scheduled\s+for',
    r'technical\s+round.*on',
    r'documents.*verification',
    r'offer\s+letter\s+attached',
    r'joining\s+date.*\d+',
    r'salary.*₹\d+.*month',
    r'annual\s+package.*₹\d+',
    r'benefits.*health.*insurance',
    r'probation\s+period.*months',
    r'contact.*hr@',
    r'careers@.*company',
    r'official.*company.*email',
    r'apply.*through.*careers',
    r'visit.*company.*website',
    r'phone.*\+\d+.*-?\d+',
]

# ============================================================
# COMPREHENSIVE DETECTION FUNCTION WITH DETAILED REASONS
# ============================================================

def analyze_message_comprehensively(text: str) -> Dict:
    """
    Comprehensive fraud detection with detailed explanations
    """
    
    text_lower = text.lower()
    result = {
        'critical_flags': [],  # [{keyword, category, why_suspicious, real_example}]
        'red_flags': [],       # Same structure
        'legitimate_flags': [],  # [{keyword, category, why_genuine, real_example}]
        'fraud_score': 0.0,
        'legitimate_score': 0.0,
        'prediction': None,
        'confidence': 0.0,
        'detailed_analysis': [],
        'send_to_bert': False,
    }
    
    # ========== STEP 1: Advanced Negation Detection ==========
    negation_patterns = [
        r'no\s+registration\s+fee',
        r'no\s+payment\s+needed',
        r'no\s+fee\s+required',
        r'no\s+upfront\s+cost',
        r'not\s+asking\s+for\s+money',
        r'never\s+ask\s+for\s+payment',
        r'without\s+payment',
    ]
    
    # ========== STEP 2: Scan CRITICAL FRAUD PATTERNS ==========
    for category, pattern_data in CRITICAL_FRAUD_PATTERNS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                # Smart negation check
                is_negated = False
                for neg in ['no ', 'not ', 'never ', 'without ']:
                    if f"{neg}{keyword}" in text_lower:
                        is_negated = True
                        break
                
                if not is_negated:
                    sentences = text_lower.split('.')
                    for sent in sentences:
                        if keyword in sent:
                            if any(neg in sent for neg in ['no ', 'not ', 'never ', 'without ']):
                                neg_pos = max([sent.find(n) for n in ['no ', 'not ', 'never ', 'without '] if n in sent])
                                keyword_pos = sent.find(keyword)
                                if 0 <= neg_pos < keyword_pos:
                                    is_negated = True
                                    break
                
                if not is_negated:
                    result['critical_flags'].append({
                        'keyword': keyword,
                        'category': category,
                        'weight': pattern_data['weight'],
                        'why_suspicious': pattern_data['why_suspicious'],
                        'real_world_example': pattern_data['real_world_example'],
                        'description': pattern_data['description']
                    })
                    result['fraud_score'] += pattern_data['weight']
                    result['detailed_analysis'].append({
                        'type': 'CRITICAL',
                        'text': f"🚨 {keyword}",
                        'reason': pattern_data['why_suspicious'],
                        'example': pattern_data['real_world_example']
                    })
    
    # If critical flags found → INSTANT FRAUD
    if result['critical_flags']:
        result['prediction'] = 'FRAUD'
        result['confidence'] = min(0.99, result['fraud_score'])
        return result
    
    # ========== STEP 3: Scan HIGH-RISK FLAGS ==========
    for category, pattern_data in HIGH_RISK_FLAGS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                is_negated = False
                for neg in ['no ', 'not ', 'never ', 'without ']:
                    if f"{neg}{keyword}" in text_lower:
                        is_negated = True
                        break
                
                if not is_negated:
                    result['red_flags'].append({
                        'keyword': keyword,
                        'category': category,
                        'weight': pattern_data['weight'],
                        'why_suspicious': pattern_data['why_suspicious'],
                        'real_world_example': pattern_data['real_world_example'],
                        'description': pattern_data['description']
                    })
                    result['fraud_score'] += pattern_data['weight']
                    result['detailed_analysis'].append({
                        'type': 'RED_FLAG',
                        'text': f"⚠️ {keyword}",
                        'reason': pattern_data['why_suspicious'],
                        'example': pattern_data['real_world_example']
                    })
    
    # ========== STEP 4: Scan LEGITIMATE INDICATORS ==========
    for category, pattern_data in LEGITIMATE_INDICATORS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                result['legitimate_flags'].append({
                    'keyword': keyword,
                    'category': category,
                    'weight': pattern_data['weight'],
                    'why_genuine': pattern_data['why_genuine'],
                    'real_world_example': pattern_data['real_world_example'],
                    'description': pattern_data['description']
                })
                result['legitimate_score'] += pattern_data['weight']
                result['detailed_analysis'].append({
                    'type': 'LEGITIMATE',
                    'text': f"✅ {keyword}",
                    'reason': pattern_data['why_genuine'],
                    'example': pattern_data['real_world_example']
                })
    
    # ========== STEP 5: Advanced Phrase Analysis ==========
    for pattern in FRAUD_PHRASES:
        if re.search(pattern, text_lower, re.IGNORECASE):
            result['fraud_score'] += 0.15
            result['detailed_analysis'].append({
                'type': 'CRITICAL',
                'text': f"🚨 Fraud pattern detected",
                'reason': f"Matches suspicious pattern: {pattern[:30]}...",
                'example': "This phrase combination is commonly used in job scams"
            })
    
    for pattern in LEGITIMATE_PHRASES:
        if re.search(pattern, text_lower, re.IGNORECASE):
            result['legitimate_score'] += 0.20
            result['detailed_analysis'].append({
                'type': 'LEGITIMATE',
                'text': f"✅ Professional pattern detected",
                'reason': f"Matches legitimate job process pattern",
                'example': "Real jobs use these professional communication patterns"
            })
    
    # ========== STEP 6: Context-Based Decision ==========
    total_score = result['fraud_score'] + result['legitimate_score']
    
    if total_score > 0:
        fraud_percentage = result['fraud_score'] / total_score
        legit_percentage = result['legitimate_score'] / total_score
    else:
        fraud_percentage = 0.5
        legit_percentage = 0.5
    
    # Decision logic
    if result['fraud_score'] >= 0.95:
        result['prediction'] = 'FRAUD'
        result['confidence'] = min(0.99, fraud_percentage)
    elif result['legitimate_score'] >= 0.95:
        result['prediction'] = 'LEGITIMATE'
        result['confidence'] = min(0.99, legit_percentage)
    elif fraud_percentage > 0.65:
        result['prediction'] = 'FRAUD'
        result['confidence'] = fraud_percentage
    elif legit_percentage > 0.65:
        result['prediction'] = 'LEGITIMATE'
        result['confidence'] = legit_percentage
    elif result['red_flags'] and result['legitimate_flags']:
        result['prediction'] = 'SUSPICIOUS'
        result['confidence'] = 0.5
        result['send_to_bert'] = True
    else:
        result['prediction'] = 'UNKNOWN'
        result['confidence'] = 0.5
        result['send_to_bert'] = True
    
    return result
    
    'fee_requests': {
        'keywords': [
            'registration fee', 'processing fee', 'training fee', 'admin fee',
            'verification fee', 'background check fee', 'document fee',
            'security deposit', 'refundable deposit', 'application fee',
        ],
        'weight': 0.95,
        'description': 'Various types of upfront fees'
    },
    
    'payment_methods': {
        'keywords': [
            'upi:', 'google pay:', 'phonpe:', 'paytm:', 'personal account',
            'private account', 'personal mobile', 'transfer to my account',
            'send to this mobile', 'whatsapp payment',
        ],
        'weight': 0.90,
        'description': 'Personal payment methods instead of company accounts'
    },
    
    'sensitive_information': {
        'keywords': [
            'otp', 'one time password', 'verification code', 'password required',
            'bank account number', 'account details', 'ifsc code', 'routing number',
            'cvv', 'card verification', 'security code', 'pin number', 'atm pin',
            'net banking password', 'credentials', 'login details', 'access code',
        ],
        'weight': 0.95,
        'description': 'Requests for sensitive financial/personal information'
    },
    
    'identity_theft': {
        'keywords': [
            'social security number', 'ssn', 'tax id', 'passport number',
            'driver license', 'aadhaar number', 'pan card', 'voter id',
            'bank account', 'credit card number', 'full banking details',
        ],
        'weight': 0.95,
        'description': 'Identity/document information requests'
    },
    
    'suspicious_contact': {
        'keywords': [
            'whatsapp only', 'telegram only', 'contact on whatsapp', 'text me',
            'dm on facebook', 'skype only', 'personal email:', '@gmail.com',
            '@yahoo.com', '@hotmail.com', 'personal contact', 'my number',
        ],
        'weight': 0.85,
        'description': 'Communication via personal/informal channels only'
    },
}

# ============================================================
# LAYER 2: HIGH-RISK RED FLAGS (LIKELY FRAUD)
# ============================================================
# Combined with context, indicates 60-80% fraud probability
HIGH_RISK_FLAGS = {
    'too_good_offer': {
        'keywords': [
            'guaranteed job', 'guaranteed income', 'guaranteed salary', 'guaranteed hiring',
            'unlimited income', 'passive income', 'earn easy money', 'work 1 hour',
            'work 2 hours', 'daily income', 'instant payment', 'quick money',
            'high salary', 'salary ₹100000', '₹1,00,000+', '₹2,00,000+',
        ],
        'weight': 0.70,
        'description': 'Unrealistically good offers compared to market rates'
    },
    
    'no_interview': {
        'keywords': [
            'no interview', 'no interview needed', 'no interview required',
            'skip interview', 'direct hiring', 'guaranteed selection', 'immediate hiring',
            'instant selection', 'hire immediately', 'instant job', 'direct offer',
        ],
        'weight': 0.75,
        'description': 'Skipping standard interview process'
    },
    
    'urgency_pressure': {
        'keywords': [
            'urgent', 'asap', 'hurry', 'act now', 'apply now', 'limited positions',
            'filling fast', 'expires today', 'deadline today', '24 hours', '48 hours',
            'must apply today', 'last day', 'final call', 'opportunity closing',
        ],
        'weight': 0.65,
        'description': 'Artificial urgency and pressure tactics'
    },
    
    'unsolicited_contact': {
        'keywords': [
            'contacted you randomly', 'saw your profile', 'found your resume',
            'selected you', 'perfect match', 'your profile caught', 'impressed by you',
            'without application', 'without applying', 'no application needed',
        ],
        'weight': 0.70,
        'description': 'Unexpected contact without application or formal process'
    },
    
    'vague_details': {
        'keywords': [
            'job title: job', 'position: work', 'company: company',
            'flexible schedule', 'work whenever', 'work from anywhere',
            'any location', 'no specific role', 'duties to be decided',
        ],
        'weight': 0.60,
        'description': 'Vague or inconsistent job details'
    },
    
    'low_quality': {
        'keywords': [
            'grammatical error', 'spelling mistake', 'poor english',
            'copy paste', 'seems rushed', 'unprofessional format',
        ],
        'weight': 0.55,
        'description': 'Poor quality communication (not always fraud but suspicious)'
    },
}

# ============================================================
# LAYER 3: LEGITIMATE INDICATORS (SAFE)
# ============================================================
# Strong indicators of genuine job offers
LEGITIMATE_INDICATORS = {
    'official_process': {
        'keywords': [
            'application received', 'application under review', 'shortlisted for interview',
            'interview scheduled', 'technical interview', 'hr interview', 'interview round',
            'skill assessment', 'resume screening', 'document verification',
            'background verification', 'offer letter', 'appointment letter',
            'recruitment process', 'hiring process', 'onboarding',
        ],
        'weight': 0.95,
        'description': 'Formal recruitment process followed'
    },
    
    'professional_communication': {
        'keywords': [
            'official company email', 'company email:', '@company', 'careers@',
            'hr@', 'recruit@', 'talent@', 'official website', 'company website',
            'careers page', '.com', '.in', '.co.uk', '.org', 'phone number',
            'office address', 'company address',
        ],
        'weight': 0.90,
        'description': 'Official company communication channels'
    },
    
    'salary_benefits': {
        'keywords': [
            'monthly salary', 'annual salary', 'annual package', 'ctc', 'salary structure',
            'salary breakdown', 'payroll', 'payment schedule', 'employee benefits',
            'health insurance', 'paid leave', 'bonus', 'annual bonus',
            'performance bonus', 'work benefits', 'vacation days',
        ],
        'weight': 0.85,
        'description': 'Detailed salary and benefits mentioned'
    },
    
    'contract_terms': {
        'keywords': [
            'employment contract', 'contract terms', 'probation period', 'notice period',
            'terms and conditions', 'joining date', 'start date', 'employment type',
            'job title', 'reporting manager', 'reporting to', 'position details',
            'role responsibilities', 'job description', 'eligibility criteria',
        ],
        'weight': 0.90,
        'description': 'Clear employment terms and conditions'
    },
    
    'company_verification': {
        'keywords': [
            'official company', 'registered company', 'ceo', 'founder',
            'company size', 'employees', 'years in business', 'established',
            'linkedin profile', 'glassdoor', 'company reviews', 'accreditation',
        ],
        'weight': 0.85,
        'description': 'Company credentials and verifiable information'
    },
    
    'no_payment_requests': {
        'keywords': [
            'no registration fee', 'no payment needed', 'no upfront cost',
            'no deposit required', 'no fee', 'free application', 'at no cost',
            'company covers', 'we provide', 'we arrange', 'complimentary',
        ],
        'weight': 0.95,
        'description': 'Explicitly stating no payment required'
    },
    
    'transparency': {
        'keywords': [
            'transparent process', 'clear requirements', 'full details',
            'all information', 'complete job description', 'full responsibility',
            'required qualifications', 'required skills', 'required experience',
            'work schedule', 'work hours', 'location details',
        ],
        'weight': 0.80,
        'description': 'Transparent and detailed information'
    },
}

# ============================================================
# PHRASE-LEVEL PATTERNS (Context Analysis)
# ============================================================
# Patterns that need phrase analysis, not just keywords

FRAUD_PHRASES = [
    r'send.*registration.*fee.*\d+',
    r'pay.*before.*joining',
    r'deposit.*money.*first',
    r'transfer.*to.*account',
    r'send.*otp.*verify',
    r'confirm.*bank.*details',
    r'provide.*password',
    r'earn.*₹\d+.*per.*hour',
    r'work.*hour.*₹\d+',
    r'guaranteed.*₹\d+',
    r'no.*interview.*needed',
    r'direct.*hire',
    r'hurry.*apply',
    r'limited.*positions.*left',
    r'expires?.*today',
    r'must.*apply.*now',
    r'fake company.*name.*slightly.*misspelled',
]

LEGITIMATE_PHRASES = [
    r'interview\s+scheduled\s+for',
    r'technical\s+round.*on',
    r'documents.*verification',
    r'offer\s+letter\s+attached',
    r'joining\s+date.*\d+',
    r'salary.*₹\d+.*month',
    r'annual\s+package.*₹\d+',
    r'benefits.*health.*insurance',
    r'probation\s+period.*months',
    r'contact.*hr@',
    r'careers@.*company',
    r'official.*company.*email',
    r'apply.*through.*careers',
    r'visit.*company.*website',
    r'phone.*\+\d+.*-?\d+',
]

# ============================================================
# COMPREHENSIVE DETECTION FUNCTION
# ============================================================

def analyze_message_comprehensively(text: str) -> Dict:
    """
    Comprehensive fraud detection with context analysis
    
    Returns:
        Dict with:
        - prediction: 'FRAUD', 'LEGITIMATE', 'SUSPICIOUS'
        - confidence: 0-1
        - critical_flags: Critical fraud indicators found
        - red_flags: High-risk indicators found
        - legitimate_flags: Legitimate indicators found
        - fraud_score: Calculated fraud probability (0-1)
        - analysis: Detailed explanation
    """
    
    text_lower = text.lower()
    result = {
        'critical_flags': [],
        'red_flags': [],
        'legitimate_flags': [],
        'fraud_score': 0.0,
        'legitimate_score': 0.0,
        'prediction': None,
        'confidence': 0.0,
        'analysis': [],
        'send_to_bert': False,
    }
    
    # ========== STEP 1: Advanced Negation Detection ==========
    negation_patterns = [
        r'no\s+registration\s+fee',
        r'no\s+payment\s+needed',
        r'no\s+fee\s+required',
        r'no\s+upfront\s+cost',
        r'not\s+asking\s+for\s+money',
        r'never\s+ask\s+for\s+payment',
        r'without\s+payment',
    ]
    
    negated_phrases = set()
    for pattern in negation_patterns:
        matches = re.finditer(pattern, text_lower)
        for match in matches:
            negated_phrases.add('payment')
            negated_phrases.add('fee')
    
    # ========== STEP 2: Scan CRITICAL FRAUD PATTERNS ==========
    for category, pattern_data in CRITICAL_FRAUD_PATTERNS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                # Smart negation check
                is_negated = False
                
                # Check if keyword is part of negation
                for neg in ['no ', 'not ', 'never ', 'without ']:
                    if f"{neg}{keyword}" in text_lower:
                        is_negated = True
                        break
                
                # Check sentence-level negation
                if not is_negated:
                    sentences = text_lower.split('.')
                    for sent in sentences:
                        if keyword in sent:
                            if any(neg in sent for neg in ['no ', 'not ', 'never ', 'without ']):
                                neg_pos = max([sent.find(n) for n in ['no ', 'not ', 'never ', 'without '] if n in sent])
                                keyword_pos = sent.find(keyword)
                                if 0 <= neg_pos < keyword_pos:  # Negation before keyword
                                    is_negated = True
                                    break
                
                if not is_negated:
                    result['critical_flags'].append({
                        'keyword': keyword,
                        'category': category,
                        'weight': pattern_data['weight']
                    })
                    result['fraud_score'] += pattern_data['weight']
                    result['analysis'].append(f"🚨 Critical: {pattern_data['description']}")
    
    # If critical flags found → INSTANT FRAUD
    if result['critical_flags']:
        result['prediction'] = 'FRAUD'
        result['confidence'] = min(0.99, result['fraud_score'])
        return result
    
    # ========== STEP 3: Scan HIGH-RISK FLAGS ==========
    for category, pattern_data in HIGH_RISK_FLAGS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                is_negated = False
                for neg in ['no ', 'not ', 'never ', 'without ']:
                    if f"{neg}{keyword}" in text_lower:
                        is_negated = True
                        break
                
                if not is_negated:
                    result['red_flags'].append({
                        'keyword': keyword,
                        'category': category,
                        'weight': pattern_data['weight']
                    })
                    result['fraud_score'] += pattern_data['weight']
                    result['analysis'].append(f"⚠️ Red Flag: {pattern_data['description']}")
    
    # ========== STEP 4: Scan LEGITIMATE INDICATORS ==========
    for category, pattern_data in LEGITIMATE_INDICATORS.items():
        for keyword in pattern_data['keywords']:
            if keyword in text_lower:
                result['legitimate_flags'].append({
                    'keyword': keyword,
                    'category': category,
                    'weight': pattern_data['weight']
                })
                result['legitimate_score'] += pattern_data['weight']
                result['analysis'].append(f"✅ Legitimate: {pattern_data['description']}")
    
    # ========== STEP 5: Advanced Phrase Analysis ==========
    # Check fraud phrases
    for pattern in FRAUD_PHRASES:
        if re.search(pattern, text_lower, re.IGNORECASE):
            result['fraud_score'] += 0.15
            result['analysis'].append(f"🚨 Fraud pattern detected")
    
    # Check legitimate phrases
    for pattern in LEGITIMATE_PHRASES:
        if re.search(pattern, text_lower, re.IGNORECASE):
            result['legitimate_score'] += 0.20
            result['analysis'].append(f"✅ Legitimate pattern detected")
    
    # ========== STEP 6: Context-Based Decision ==========
    # Normalize scores
    total_score = result['fraud_score'] + result['legitimate_score']
    
    if total_score > 0:
        fraud_percentage = result['fraud_score'] / total_score
        legit_percentage = result['legitimate_score'] / total_score
    else:
        fraud_percentage = 0.5
        legit_percentage = 0.5
    
    # Decision logic
    if result['fraud_score'] >= 0.95:
        result['prediction'] = 'FRAUD'
        result['confidence'] = min(0.99, fraud_percentage)
    elif result['legitimate_score'] >= 0.95:
        result['prediction'] = 'LEGITIMATE'
        result['confidence'] = min(0.99, legit_percentage)
    elif fraud_percentage > 0.65:
        result['prediction'] = 'FRAUD'
        result['confidence'] = fraud_percentage
    elif legit_percentage > 0.65:
        result['prediction'] = 'LEGITIMATE'
        result['confidence'] = legit_percentage
    elif result['red_flags'] and result['legitimate_flags']:
        result['prediction'] = 'SUSPICIOUS'
        result['confidence'] = 0.5
        result['send_to_bert'] = True
    else:
        result['prediction'] = 'UNKNOWN'
        result['confidence'] = 0.5
        result['send_to_bert'] = True
    
    # Add summary
    result['analysis'].append(f"\n📊 Final Score - Fraud: {fraud_percentage:.1%}, Legitimate: {legit_percentage:.1%}")
    
    return result


# ============================================================
# TEST & EXPORT
# ============================================================

if __name__ == "__main__":
    test_cases = [
        ("FRAUD", "Send ₹5000 registration fee via UPI. We need your OTP and bank account number."),
        ("LEGIT", "Interview scheduled for 15 Dec 2024, 2 PM. Contact: careers@company.in"),
        ("LEGIT", "No registration fees or security deposits required. Offer letter attached."),
        ("FRAUD", "Guaranteed ₹100K/month. No interview needed. Apply now!"),
    ]
    
    print("=" * 80)
    print("COMPREHENSIVE FRAUD DETECTION TEST")
    print("=" * 80)
    
    for expected, msg in test_cases:
        result = analyze_message_comprehensively(msg)
        print(f"\nExpected: {expected}, Got: {result['prediction']}")
        print(f"Confidence: {result['confidence']:.1%}")
        print(f"Text: {msg[:60]}...")
        print(f"Critical: {len(result['critical_flags'])}, Red: {len(result['red_flags'])}, Legit: {len(result['legitimate_flags'])}")
    
    print("\n" + "=" * 80)
