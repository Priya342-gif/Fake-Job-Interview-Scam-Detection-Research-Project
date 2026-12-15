"""
Test Company Verification
"""
from company_verifier_serpapi import verify_company_with_serpapi

# Test real companies
test_companies = [
    "TCS",
    "Infosys",
    "Google",
    "Microsoft",
    "Wipro",
    "FakeCompanyXYZ123"
]

print("="*60)
print("Testing Company Verification")
print("="*60)

for company in test_companies:
    print(f"\n🔍 Testing: {company}")
    result = verify_company_with_serpapi(company)
    print(f"Status: {result['status']}")
    print(f"Confidence: {result['confidence']}%")
    print(f"Reason: {result['reason']}")
    print("-"*40)
