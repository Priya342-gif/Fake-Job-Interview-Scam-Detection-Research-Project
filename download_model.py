#!/usr/bin/env python
"""Download BERT model on Render startup"""

import os
import sys
from transformers import AutoTokenizer, AutoModelForSequenceClassification

def download_model():
    """Download model from Hugging Face"""
    try:
        model_path = 'bert_fraud_model_trained/bert_fraud_model_trained'
        os.makedirs(model_path, exist_ok=True)
        
        print("📥 Downloading BERT model from Hugging Face...")
        
        # Download tokenizer
        print("  - Downloading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
        tokenizer.save_pretrained(model_path)
        
        # Download model
        print("  - Downloading model...")
        model = AutoModelForSequenceClassification.from_pretrained('bert-base-uncased')
        model.save_pretrained(model_path)
        
        print("✅ Model downloaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Error downloading model: {str(e)}")
        return False

if __name__ == "__main__":
    success = download_model()
    sys.exit(0 if success else 1)
