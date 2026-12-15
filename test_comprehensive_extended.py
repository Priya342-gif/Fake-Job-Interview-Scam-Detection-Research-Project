#!/usr/bin/env python
"""Extended test for comprehensive fraud detection v3"""

from comprehensive_fraud_detection_v3 import analyze_message_comprehensively

test_cases = [
    ("FRAUD", "Send ₹5000 registration fee via UPI. We need your OTP and bank account number."),
    ("FRAUD", "Pay ₹10000 processing fee now to get started. Send via PhonePe to 9876543210"),
    ("FRAUD", "Need your net banking password and CVV for verification"),
    ("LEGITIMATE", "Interview scheduled for 15 Dec 2024. Contact: careers@microsoft.com"),
    ("LEGITIMATE", "Your salary structure: ₹60,000/month + ₹75,000 annual bonus + Health insurance"),
    ("LEGITIMATE", "No registration fees required. All costs covered by company. Appointment letter attached."),
    ("SAFE", "No registration fees required. We cover all costs."),
    ("SAFE", "Interview process: Phone screen → Technical round → HR round → Offer"),
]

print("\n" + "="*100)
print("COMPREHENSIVE FRAUD DETECTION V3 - EXTENDED TEST")
print("="*100)

correct = 0
total = 0

for expected, message in test_cases:
    result = analyze_message_comprehensively(message)
    is_correct = (expected == "FRAUD" and result['prediction'] == "FRAUD") or \
                 (expected in ["LEGITIMATE", "SAFE"] and result['prediction'] in ["LEGITIMATE", "UNKNOWN"])
    
    correct += 1 if is_correct else 0
    total += 1
    
    status = "✅ PASS" if is_correct else "❌ FAIL"
    print(f"\n{status} | Expected: {expected:12} | Got: {result['prediction']:12} | Confidence: {result['confidence']:.1%}")
    print(f"   Message: {message[:70]}...")
    
    if result['critical_fraud_flags']:
        print(f"   Fraud Flags: {len(result['critical_fraud_flags'])}")
        for flag in result['critical_fraud_flags'][:2]:
            print(f"     - {flag['keyword']}")
    
    if result['legitimate_flags']:
        print(f"   Legit Flags: {len(result['legitimate_flags'])}")
        for flag in result['legitimate_flags'][:2]:
            print(f"     + {flag['keyword']}")

print("\n" + "="*100)
print(f"RESULTS: {correct}/{total} tests passed ({correct/total*100:.0f}%)")
print("="*100)
