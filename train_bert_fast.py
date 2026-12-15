"""
Fast BERT Training - Fraud Detection
=====================================
Train BERT on your fraud dataset for accurate predictions
"""

import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from torch.optim import AdamW
from sklearn.model_selection import train_test_split
from tqdm import tqdm
import os

print("=" * 70)
print("Training BERT on Fraud Dataset")
print("=" * 70)

# Device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"\nDevice: {device}")

# Load data
print("\nLoading dataset...")
df = pd.read_csv(r'C:\Users\HP\Downloads\training_dataset.csv')
df['label_num'] = (df['label'] == 'scam').astype(int)
df['text'] = df['text'].fillna('').astype(str)
df = df[df['text'].str.len() >= 10].copy()

print(f"Total: {len(df)}")
print(f"Scam: {(df['label_num'] == 1).sum()}")
print(f"Legit: {(df['label_num'] == 0).sum()}")

# Split
X_train, X_val, y_train, y_val = train_test_split(
    df['text'].to_numpy(),
    df['label_num'].to_numpy(),
    test_size=0.15,
    random_state=42,
    stratify=df['label_num'].to_numpy()
)

print(f"Train: {len(X_train)}, Val: {len(X_val)}")

# Model
model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=2)
model.to(device)

# Dataset
class FraudDataset(Dataset):
    def __init__(self, texts, labels):
        self.texts = texts
        self.labels = labels
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        encoding = tokenizer(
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

train_dataset = FraudDataset(X_train, y_train)
val_dataset = FraudDataset(X_val, y_val)

train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=64)

# Training
optimizer = AdamW(model.parameters(), lr=2e-5)
epochs = 3

print(f"\nTraining {epochs} epochs...")
print("=" * 70)

best_acc = 0
for epoch in range(epochs):
    # Train
    model.train()
    train_loss = 0
    correct = 0
    total = 0
    
    for batch in tqdm(train_loader, desc=f'Epoch {epoch+1}/{epochs}'):
        input_ids = batch['input_ids'].to(device)
        attention_mask = batch['attention_mask'].to(device)
        labels = batch['labels'].to(device)
        
        optimizer.zero_grad()
        outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
        loss = outputs.loss
        loss.backward()
        optimizer.step()
        
        train_loss += loss.item()
        preds = torch.argmax(outputs.logits, dim=1)
        correct += (preds == labels).sum().item()
        total += labels.size(0)
    
    train_acc = correct / total
    
    # Validation
    model.eval()
    val_correct = 0
    val_total = 0
    
    with torch.no_grad():
        for batch in val_loader:
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels = batch['labels'].to(device)
            
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            preds = torch.argmax(outputs.logits, dim=1)
            val_correct += (preds == labels).sum().item()
            val_total += labels.size(0)
    
    val_acc = val_correct / val_total
    
    print(f"\nEpoch {epoch+1}:")
    print(f"  Train Acc: {train_acc:.4f} ({train_acc*100:.2f}%)")
    print(f"  Val Acc:   {val_acc:.4f} ({val_acc*100:.2f}%)")
    
    if val_acc > best_acc:
        best_acc = val_acc
        # Save best model
        output_dir = 'bert_fraud_model'
        os.makedirs(output_dir, exist_ok=True)
        model.save_pretrained(output_dir)
        tokenizer.save_pretrained(output_dir)
        print(f"  ✓ Best model saved!")

# Test samples
print("\n" + "=" * 70)
print("Testing on sample cases:")
print("=" * 70)

test_cases = [
    ("congratulation you get selected pls pay 10000", "SCAM"),
    ("Pay ₹5000 registration fee to confirm your job", "SCAM"),
    ("Thank you for applying. We will schedule interview next week.", "LEGIT"),
    ("Send money now! Selected without interview!", "SCAM"),
    ("Your application is under review. We will contact you.", "LEGIT"),
]

model.eval()
for text, expected in test_cases:
    inputs = tokenizer(text, max_length=128, padding='max_length', 
                      truncation=True, return_tensors='pt')
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]
        pred = torch.argmax(probs).item()
    
    label = "SCAM" if pred == 1 else "LEGIT"
    conf = probs[pred].item()
    
    status = "✓" if label == expected else "✗"
    print(f"\n{status} Text: {text}")
    print(f"  Expected: {expected}, Predicted: {label} ({conf:.1%})")

print("\n" + "=" * 70)
print("BERT Training Complete!")
print(f"Best Validation Accuracy: {best_acc*100:.2f}%")
print(f"Model saved to: bert_fraud_model/")
print("=" * 70)
print("\nRestart your Streamlit app to use the trained BERT model!")
