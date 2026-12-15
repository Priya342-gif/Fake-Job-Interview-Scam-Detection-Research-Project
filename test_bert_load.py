"""
Test if BERT model loads correctly
"""
import os
import sys

print("="*60)
print("Testing BERT Model Loading")
print("="*60)

# Check if folder exists
if not os.path.exists('bert_fraud_model'):
    print("❌ bert_fraud_model folder not found!")
    sys.exit(1)

print("✅ bert_fraud_model folder exists")

# List files
files = os.listdir('bert_fraud_model')
print(f"\nFiles in folder: {files}")

# Try loading
try:
    import torch
    print("\n✅ PyTorch imported")
    print(f"Device: {'GPU' if torch.cuda.is_available() else 'CPU'}")
    
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    print("✅ Transformers imported")
    
    print("\n📥 Loading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained('bert_fraud_model')
    print("✅ Tokenizer loaded")
    
    print("\n📥 Loading model...")
    model = AutoModelForSequenceClassification.from_pretrained('bert_fraud_model')
    print("✅ Model loaded")
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = model.to(device)
    model.eval()
    print(f"✅ Model moved to {device}")
    
    # Test prediction
    print("\n🧪 Testing prediction...")
    test_text = "Congratulations! You won $1000. Send your bank details now!"
    
    encoding = tokenizer(
        test_text,
        add_special_tokens=True,
        max_length=128,
        padding='max_length',
        truncation=True,
        return_tensors='pt'
    )
    
    with torch.no_grad():
        outputs = model(
            input_ids=encoding['input_ids'].to(device),
            attention_mask=encoding['attention_mask'].to(device)
        )
        probs = torch.softmax(outputs.logits, dim=1)[0]
    
    print(f"✅ Prediction successful!")
    print(f"Probabilities: [Legit: {probs[0]:.3f}, Scam: {probs[1]:.3f}]")
    
    print("\n" + "="*60)
    print("✅ BERT MODEL WORKING PERFECTLY!")
    print("="*60)
    
except ImportError as e:
    print(f"\n❌ Import error: {e}")
    print("Run: pip install torch transformers")
    
except Exception as e:
    print(f"\n❌ Error loading model: {e}")
    import traceback
    traceback.print_exc()
