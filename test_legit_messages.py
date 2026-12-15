#!/usr/bin/env python3
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import numpy as np

model_path = 'bert_fraud_model_trained/bert_fraud_model_trained'
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)
device = torch.device('cpu')
model = model.to(device)
model.eval()

# Test the two legitimate messages
messages = [
    ("LEGIT-1", "Subject: Python Developer - Remote. About the Role: We are looking for experienced Python developers to work on our cloud infrastructure projects. Requirements: 3-5 years of Python development experience, Experience with Django or FastAPI, Understanding of SQL databases. What We Offer: Competitive salary: ₹60,000 - ₹90,000 per month, Health insurance, Annual performance bonus, Flexible working hours. How to Apply: Visit https://careers.ourcompany.com/jobs/python-dev or email your resume to careers@ourcompany.com. Phone: +91-22-XXXX-XXXX for inquiries."),
    ("LEGIT-2", "Hi Priya, I came across your profile and was impressed by your background in digital marketing. We're currently hiring for a Senior Marketing Manager role at TechVentures India. Role Details: Senior Marketing Manager, Remote (Flexible), 8+ years marketing experience needed, Salary: ₹1,20,000 - ₹1,80,000/month. Next Steps: 1. Let me know if you're interested, 2. We'll schedule a quick call to understand your goals, 3. If mutual fit, we'll proceed with formal interviews. Feel free to reach out with any questions. Email: rahul@techventures.in. Phone: +91-98765-43210."),
]

print("=" * 80)
for label, msg in messages:
    inputs = tokenizer(msg, return_tensors="pt", truncation=True, padding=True, max_length=512).to(device)
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0].cpu().numpy()
    
    legit_prob = probs[0]
    fraud_prob = probs[1]
    pred = "FRAUD" if fraud_prob > 0.5 else "LEGIT"
    
    print(f"\n{label}:")
    print(f"  Legit: {legit_prob:.4f}, Fraud: {fraud_prob:.4f}")
    print(f"  Prediction: {pred}")
    print(f"  Text preview: {msg[:80]}...")

print("\n" + "=" * 80)
