#!/usr/bin/env python
"""Test analysis for user's message"""

from comprehensive_fraud_detection_v3 import analyze_message_comprehensively

message = """Congratulations! You have been selected for the Junior Data Analyst position at ABC Technologies Pvt. Ltd.

Salary: ₹50,000/month

Location: Noida

Joining: 15 January 2027

Offer letter: Available through our official HR portal.

Our HR team will contact you regarding document verification and onboarding.

No registration fees or security deposits are required.

Regards,

HR Recruitment Team glt bta rh h"""

result = analyze_message_comprehensively(message)

print("="*100)
print("FRAUD DETECTION ANALYSIS")
print("="*100)
print(f"\n📌 PREDICTION: {result['prediction']}")
print(f"📊 CONFIDENCE: {result['confidence']:.1%}")
print(f"\n{'='*100}")

if result['critical_fraud_flags']:
    print(f"\n🔴 CRITICAL FRAUD FLAGS DETECTED ({len(result['critical_fraud_flags'])}):")
    for flag in result['critical_fraud_flags']:
        print(f"\n   🚨 {flag['keyword'].upper()}")
        print(f"      Why: {flag['why_suspicious']}")
        print(f"      Example: {flag['real_world_example']}")

if result['legitimate_flags']:
    print(f"\n🟢 LEGITIMATE INDICATORS FOUND ({len(result['legitimate_flags'])}):")
    for flag in result['legitimate_flags']:
        print(f"\n   ✅ {flag['keyword'].upper()}")
        print(f"      Why: {flag['why_genuine']}")
        print(f"      Example: {flag['real_world_example']}")

print(f"\n{'='*100}")
print("ANALYSIS SUMMARY:")
print("="*100)

if result['prediction'] == 'LEGITIMATE':
    print("""
✅ THIS MESSAGE APPEARS LEGITIMATE

This offer contains multiple legitimate indicators:
- Specific salary amount (₹50,000/month) - real jobs state compensation clearly
- Clear location (Noida) and joining date (15 January 2027)
- Official HR portal for offer letter - indicates formal process
- No fee requests - explicitly states "No registration fees"
- Document verification mentioned - standard HR procedure

⚠️ HOWEVER - VERIFY INDEPENDENTLY:
1. Check if "ABC Technologies Pvt. Ltd." is a real company
2. Call the company's official HR phone number directly
3. Verify the HR email domain (@companyname.com, not Gmail/Yahoo)
4. Cross-check on LinkedIn, Glassdoor, company website
5. Never share OTP, passwords, or bank details during verification
    """)
elif result['prediction'] == 'FRAUD':
    print("""
❌ THIS MESSAGE CONTAINS FRAUD INDICATORS

Critical warning signs detected. Do not proceed.
Report this to authorities immediately.
    """)
else:
    print("""
❓ INSUFFICIENT INDICATORS FOR CLASSIFICATION

This message doesn't have enough fraud or legitimate markers.
Follow the safety checklist to verify independently.
    """)

print(f"\n{'='*100}")
print("SAFETY CHECKLIST:")
print("="*100)
print("""
[ ] Verify company exists (Google, LinkedIn, company website)
[ ] Call official HR phone number from company website
[ ] Check if email domain is official (@companyname.com)
[ ] Verify employees exist on LinkedIn
[ ] Check office address on Google Maps
[ ] Look for company registration/GST number
[ ] Never pay fees upfront
[ ] Never share OTP, passwords, or bank details
[ ] Check if offer letter is on official letterhead
[ ] Verify through multiple official channels
""")
