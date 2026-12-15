"""
Test Company Verification - Including Gibberish
"""
from company_verifier_serpapi import verify_company_with_serpapi

# Test real and fake companies
test_companies = [
    "TCS",
    "Infosys", 
    "xvxvxd",  # Gibberish with repeating pattern
    "asdfgh",  # Random keyboard mash
    "zzzzxx",  # Repeating consonants
    "FakeCompanyXYZ123",
    "Google"
]

print("="*60)
print("Testing Company Verification - Gibberish Detection")
print("="*60)

for company in test_companies:
    print(f"\n🔍 Testing: {company}")
    result = verify_company_with_serpapi(company)
    print(f"Status: {result['status']}")
    print(f"Confidence: {result['confidence']}%")
    print(f"Reason: {result['reason']}")
    print("-"*40)
