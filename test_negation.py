#!/usr/bin/env python3
"""Test negation handling in fraud detection"""

from fraud_keywords import get_fraud_analysis

test_messages = [
    ("SHOULD_BE_LEGIT", """Congratulations! You have been selected for the Junior Data Analyst position at ABC Technologies Pvt. Ltd.

Salary: ₹50,000/month
Location: Noida
Joining: 15 January 2027

Offer letter: Available through our official HR portal.

Our HR team will contact you regarding document verification and onboarding.

No registration fees or security deposits are required.

Regards,
HR Recruitment Team"""),
    
    ("SHOULD_BE_FRAUD", """Send ₹5000 registration fee via UPI to fraudster@upi. We need your bank account number and OTP."""),
]

print("=" * 80)
print("NEGATION HANDLING TEST")
print("=" * 80)

for expected, msg in test_messages:
    analysis = get_fraud_analysis(msg)
    verdict = analysis['keyword_verdict'] or "BERT_REQUIRED"
    
    print(f"\n{expected}:")
    print(f"Verdict: {verdict}")
    print(f"Critical: {analysis['critical_flags']}")
    print(f"Suspicious: {analysis['suspicious_flags']}")
    print(f"Legitimate: {analysis['legitimate_flags']}")
    print(f"Confidence: {analysis['keyword_confidence']:.2f}")
    print(f"Text preview: {msg[:60]}...")

print("\n" + "=" * 80)
