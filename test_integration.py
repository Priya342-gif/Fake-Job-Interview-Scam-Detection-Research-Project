#!/usr/bin/env python3
"""
Integration test for fraud detection app components
"""

import os
import sys

print("=" * 60)
print("FRAUD DETECTION APP - INTEGRATION TEST")
print("=" * 60)

# Test 1: BERT Model
print("\n[1/5] Testing BERT Model...")
try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    if os.path.exists('bert_fraud_model'):
        tokenizer = AutoTokenizer.from_pretrained('bert_fraud_model')
        model = AutoModelForSequenceClassification.from_pretrained('bert_fraud_model')
        print("✅ BERT Model: LOADED")
    else:
        print("⚠️  BERT Model: NOT FOUND (using pre-trained)")
except Exception as e:
    print(f"❌ BERT Model: ERROR - {str(e)[:50]}")

# Test 2: Tesseract OCR
print("\n[2/5] Testing Tesseract OCR...")
try:
    import pytesseract
    from PIL import Image
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
    version = pytesseract.get_tesseract_version()
    print(f"✅ Tesseract OCR: READY (v{version})")
except Exception as e:
    print(f"❌ Tesseract OCR: ERROR - {str(e)[:50]}")

# Test 3: Company Verifier
print("\n[3/5] Testing SerpAPI Company Verification...")
try:
    from company_verifier_serpapi import verify_company_with_serpapi
    # Quick test with a known company
    result = verify_company_with_serpapi('Google')
    if result:
        print(f"✅ SerpAPI Company Verification: WORKING")
        print(f"   Status: {result.get('status')}")
    else:
        print("❌ SerpAPI Company Verification: NO RESPONSE")
except Exception as e:
    print(f"❌ SerpAPI Company Verification: ERROR - {str(e)[:50]}")

# Test 4: Email Configuration
print("\n[4/5] Testing Email Configuration...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    email = os.getenv('EMAIL_ADDRESS')
    if email:
        print(f"✅ Email Configured: {email}")
    else:
        print("⚠️  Email Configuration: NO EMAIL SET")
except Exception as e:
    print(f"❌ Email Configuration: ERROR - {str(e)[:50]}")

# Test 5: Translations
print("\n[5/5] Testing Multilingual Support...")
try:
    from translations import get_all_languages, get_translation
    langs = get_all_languages()
    print(f"✅ Languages Supported: {', '.join(langs.keys())}")
    
    # Test a translation
    test_hi = get_translation('app_title', 'hi')
    test_hinglish = get_translation('paste_text', 'hinglish')
    
    if test_hi and test_hinglish:
        print("✅ Translation Strings: LOADED")
    else:
        print("⚠️  Translation Strings: INCOMPLETE")
except Exception as e:
    print(f"❌ Multilingual Support: ERROR - {str(e)[:50]}")

print("\n" + "=" * 60)
print("INTEGRATION TEST COMPLETE")
print("=" * 60)
