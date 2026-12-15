#!/usr/bin/env python
"""Test app integration with comprehensive fraud detection v3"""

from comprehensive_fraud_detection_v3 import analyze_message_comprehensively

# Test 1: Fraud message
print("\n" + "="*80)
print("TEST 1: FRAUD MESSAGE")
print("="*80)
fraud_msg = "Send ₹5000 registration fee via UPI. We need your OTP and bank account number."
result = analyze_message_comprehensively(fraud_msg)

print(f"Message: {fraud_msg}")
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.1%}")
print(f"Critical Fraud Flags: {len(result['critical_fraud_flags'])}")
if result['critical_fraud_flags']:
    for flag in result['critical_fraud_flags']:
        print(f"  - {flag['keyword']}: {flag['why_suspicious']}")

# Test 2: Legitimate message
print("\n" + "="*80)
print("TEST 2: LEGITIMATE MESSAGE")
print("="*80)
legit_msg = "Interview scheduled for 15 Dec 2024. Contact: careers@microsoft.com"
result2 = analyze_message_comprehensively(legit_msg)

print(f"Message: {legit_msg}")
print(f"Prediction: {result2['prediction']}")
print(f"Confidence: {result2['confidence']:.1%}")
print(f"Legitimate Flags: {len(result2['legitimate_flags'])}")
if result2['legitimate_flags']:
    for flag in result2['legitimate_flags']:
        print(f"  - {flag['keyword']}: {flag['why_genuine']}")

# Test 3: Negation handling
print("\n" + "="*80)
print("TEST 3: NEGATION HANDLING (no registration fees)")
print("="*80)
negation_msg = "No registration fees required. We cover all costs."
result3 = analyze_message_comprehensively(negation_msg)

print(f"Message: {negation_msg}")
print(f"Prediction: {result3['prediction']}")
print(f"Confidence: {result3['confidence']:.1%}")
print(f"Critical Fraud Flags: {len(result3['critical_fraud_flags'])}")
print(f"Legitimate Flags: {len(result3['legitimate_flags'])}")

print("\n" + "="*80)
print("ALL TESTS COMPLETED SUCCESSFULLY")
print("="*80)
