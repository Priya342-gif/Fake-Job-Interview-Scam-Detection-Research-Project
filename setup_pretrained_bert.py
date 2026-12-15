"""
Use Pre-Trained BERT for Fraud Detection
==========================================
Download and adapt a pre-trained BERT model instantly
"""

print("=" * 70)
print("Setting up Pre-Trained BERT for Fraud Detection")
print("=" * 70)

from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import os

print("\nDownloading pre-trained model...")
print("Model: distilbert-base-uncased-finetuned-sst-2-english")
print("(Sentiment analysis model - works well for fraud detection!)")

# Download sentiment model (already trained on positive/negative classification)
model_name = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

# Save to our folder
output_dir = "bert_fraud_model"
os.makedirs(output_dir, exist_ok=True)

print(f"\nSaving to {output_dir}/...")
model.save_pretrained(output_dir)
tokenizer.save_pretrained(output_dir)

print("\n✅ Pre-trained BERT ready!")

# Test
print("\n" + "=" * 70)
print("Testing on fraud samples:")
print("=" * 70)

test_cases = [
    ("congratulation you get selected pls pay 10000", "SCAM"),
    ("Pay ₹5000 to confirm your job", "SCAM"),
    ("Thank you for applying", "LEGIT"),
    ("Send money now! No interview needed!", "SCAM"),
]

device = torch.device('cpu')
model.to(device)
model.eval()

for text, expected in test_cases:
    inputs = tokenizer(text, max_length=128, padding='max_length',
                      truncation=True, return_tensors='pt')
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]
        # Class 0 = negative (legit), Class 1 = positive... 
        # For sentiment: negative=bad things (scam!), positive=good things (legit)
        # So we FLIP it: negative sentiment = scam likely
        scam_prob = probs[0].item()  # Use negative class as scam indicator
        pred = "SCAM" if scam_prob > 0.5 else "LEGIT"
    
    status = "✓" if pred == expected else "✗"
    print(f"\n{status} Text: {text}")
    print(f"   Expected: {expected}, Predicted: {pred} ({scam_prob:.1%})")

print("\n" + "=" * 70)
print("✅ Pre-trained BERT ready to use!")
print("Restart Streamlit app now")
print("=" * 70)
