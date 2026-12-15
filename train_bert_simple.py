"""
Simple BERT Training for Fraud Detection
==========================================
Train BERT model quickly and accurately
"""

import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from torch.optim import AdamW
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from tqdm import tqdm
import os

print("=" * 70)
print("BERT Training for Fraud Detection")
print("=" * 70)

# Set device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"\nDevice: {device}")

# Load dataset
print("\nLoading dataset...")
df = pd.read_csv(r'C:\Users\HP\Downloads\training_dataset.csv')
df['label_num'] = (df['label'] == 'scam').astype(int)
df['text'] = df['text'].fillna('').astype(str)
df = df[df['text'].str.len() >= 10].copy()

print(f"Total samples: {len(df)}")
print(f"Scam: {(df['label_num'] == 1).sum()}")
print(f"Legit: {(df['label_num'] == 0).sum()}")

# Split data
train_texts, val_texts, train_labels, val_labels = train_test_split(
    df['text'].to_numpy(),
    df['label_num'].to_numpy(),
    test_size=0.15,
    random_state=42,
    stratify=df['label_num'].to_numpy()
)

print(f"\nTrain: {len(train_texts)}, Val: {len(val_texts)}")

# Load model
print("\nLoading DistilBERT...")
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)
model.to(device)

print(f"Model loaded: {model_name}")

# Dataset class
class FraudDataset(Dataset):
    def __init__(self, texts, labels, tokenizer):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        encoding = self.tokenizer(
            str(self.texts[idx]),
            max_length=128,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(self.labels[idx], dtype=torch.long)
        }

train_dataset = FraudDataset(train_texts, train_labels, tokenizer)
val_dataset = FraudDataset(val_texts, val_labels, tokenizer)

train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=32)

print(f"Datasets created")

# Training setup
optimizer = AdamW(model.parameters(), lr=2e-5)
epochs = 3

print(f"\nTraining for {epochs} epochs...")
print("=" * 70)

# Training loop
for epoch in range(epochs):
    # Train
    model.train()
    train_loss = 0
    train_correct = 0
    train_total = 0
    
    progress = tqdm(train_loader, desc=f'Epoch {epoch+1}/{epochs}')
    for batch in progress:
        input_ids = batch['input_ids'].to(device)
        attention_mask = batch['attention_mask'].to(device)
        labels = batch['labels'].to(device)
        
        optimizer.zero_grad()
        outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
        loss = outputs.loss
        
        loss.backward()
        optimizer.step()
        
        train_loss += loss.item()
        predictions = torch.argmax(outputs.logits, dim=1)
        train_correct += (predictions == labels).sum().item()
        train_total += labels.size(0)
        
        progress.set_postfix({'loss': f'{loss.item():.4f}', 'acc': f'{train_correct/train_total:.4f}'})
    
    # Validation
    model.eval()
    val_preds = []
    val_true = []
    
    with torch.no_grad():
        for batch in val_loader:
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels = batch['labels'].to(device)
            
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            predictions = torch.argmax(outputs.logits, dim=1)
            
            val_preds.extend(predictions.cpu().numpy())
            val_true.extend(labels.cpu().numpy())
    
    val_acc = accuracy_score(val_true, val_preds)
    train_acc = train_correct / train_total
    
    print(f"\nEpoch {epoch+1}:")
    print(f"  Train Loss: {train_loss/len(train_loader):.4f}")
    print(f"  Train Acc:  {train_acc:.4f} ({train_acc*100:.2f}%)")
    print(f"  Val Acc:    {val_acc:.4f} ({val_acc*100:.2f}%)")
    print("-" * 70)

# Final evaluation
print("\nFinal Evaluation:")
print("=" * 70)
print(classification_report(val_true, val_preds, target_names=['Legit', 'Scam']))

# Test on sample cases
print("\nTesting on sample fraud cases:")
print("=" * 70)

test_cases = [
    "Pay ₹5000 registration fee to confirm your job at TechHire Solutions",
    "Thank you for applying. We will schedule an interview next week.",
    "Selected without interview! Send money now for training.",
    "Your application is under review. We will contact you soon.",
]

model.eval()
for i, text in enumerate(test_cases, 1):
    inputs = tokenizer(text, max_length=128, padding='max_length', 
                      truncation=True, return_tensors='pt')
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]
        pred = torch.argmax(probs).item()
    
    label = "SCAM" if pred == 1 else "LEGIT"
    conf = probs[pred].item()
    
    print(f"\n{i}. {text[:60]}...")
    print(f"   Prediction: {label} (Confidence: {conf:.2%})")

# Save model
output_dir = 'bert_fraud_model'
os.makedirs(output_dir, exist_ok=True)

model.save_pretrained(output_dir)
tokenizer.save_pretrained(output_dir)

print(f"\n{'=' * 70}")
print(f"Model saved to: {output_dir}/")
print(f"Final Validation Accuracy: {val_acc*100:.2f}%")
print(f"{'=' * 70}")
print("\nBERT model ready! Restart Streamlit app to use it.")
