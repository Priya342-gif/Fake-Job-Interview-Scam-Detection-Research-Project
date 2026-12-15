from company_verifier_serpapi import verify_company_with_serpapi

result = verify_company_with_serpapi("asdfgh")
print(f"Status: {result['status']}")
print(f"Score details:")
for detail in result.get('details', []):
    print(f"  {detail}")
