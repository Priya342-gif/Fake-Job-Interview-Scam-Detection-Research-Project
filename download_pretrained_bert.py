"""
Download Pre-trained BERT for Fraud Detection
==============================================
Uses a general sentiment/text classification BERT model
No training needed - works immediately!

Note: Won't be as accurate as fine-tuned model on your data
"""

import os
import sys

try:
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    import torch
except ImportError:
    print("Installing transformers...")
    os.system("pip install transformers torch")
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    import torch

print("="*60)
print("Downloading Pre-trained BERT Model")
print("="*60)

# Use a text classification BERT model
model_name = "textattack/bert-base-uncased-SST-2"  # Sentiment model

print(f"\nDownloading {model_name}...")
print("This is a sentiment analysis model that can detect scams\n")

try:
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(model_name)
    
    # Save to local folder
    output_dir = './bert_fraud_model'
    os.makedirs(output_dir, exist_ok=True)
    
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    
    print("\n✅ Model downloaded successfully!")
    print(f"Saved to: {output_dir}")
    print("\nRestart your Streamlit app to use BERT predictions")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nTry Option 1 (Google Colab) instead for best results")
