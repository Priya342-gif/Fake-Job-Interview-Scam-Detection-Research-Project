#!/usr/bin/env python3
"""Test BERT model predictions"""

from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np

# Load trained model
model_path = 'bert_fraud_model_trained/bert_fraud_model_trained'
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)
device = torch.device('cpu')
model = model.to(device)
model.eval()

# Test messages
test_messages = [
    ("LEGIT", "Senior Developer - Bangalore: We are hiring a Senior Developer with 5+ years Python experience. Salary: ₹60,000-100,000/month, health insurance, annual bonus. Apply: careers@techcompany.com"),
    ("FRAUD", "Congratulations! You have been selected for our Data Analyst position. We are offering ₹85,000 per month with work from home and immediate joining. However, we need a one-time registration fee of ₹5,000."),
    ("LEGIT", "Hello Priya, Thank you for your interest in Marketing Executive position. We're impressed with your CV. First round interview: Next Friday 2:00 PM IST via Google Meet."),
    ("FRAUD", "URGENT JOB OPPORTUNITY!!! Work from home, earn ₹1,00,000+ monthly! No experience required. SMS INTERESTED and get job immediately."),
]

print("=" * 80)
print("BERT MODEL PREDICTIONS TEST")
print("=" * 80)

for expected, msg in test_messages:
    inputs = tokenizer(msg, return_tensors="pt", truncation=True, padding=True, max_length=512).to(device)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0].cpu().numpy()
    
    pred = "FRAUD" if probs[1] > 0.5 else "LEGIT"
    match = "✅" if pred == expected else "❌"
    
    print(f"\n{match} Expected: {expected}, Got: {pred}")
    print(f"   Text: {msg[:70]}...")
    print(f"   Probs: Legit={probs[0]:.4f}, Fraud={probs[1]:.4f}")

print("\n" + "=" * 80)
