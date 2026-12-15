"""
BERT Training - CPU Version (Overnight)
=======================================
This will take 2-3 hours. Run before sleeping!

Usage:
    python train_bert_cpu_overnight.py

The script will:
- Train BERT on your dataset
- Save progress every epoch
- Create bert_fraud_model folder
- Send notification when done
"""

import pandas as pd
import numpy as np
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import os
from datetime import datetime
import sys

print("="*60)
print("BERT Training - CPU Mode")
print("="*60)
print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Estimated time: 2-3 hours")
print("="*60)

# Check dataset
dataset_path = r"C:\Users\HP\Downloads\training_dataset.csv"
if not os.path.exists(dataset_path):
    print(f"❌ Dataset not found at {dataset_path}")
    print("Please place training_dataset.csv in Downloads folder")
    sys.exit(1)

# Load data
print(f"\n📊 Loading dataset...")
df = pd.read_csv(dataset_path)
print(f"Total samples: {len(df):,}")

# Prepare
texts = df['text'].fillna('').astype(str).tolist()
labels = df['label'].tolist()

X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.2, random_state=42, stratify=labels
)

print(f"Training samples: {len(X_train):,}")
print(f"Test samples: {len(X_test):,}")

# Load model
print("\n🤖 Loading BERT...")
model_name = 'bert-base-uncased'
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2
)

# Tokenize
print("🔤 Tokenizing...")
train_encodings = tokenizer(X_train, truncation=True, padding=True, max_length=128)
test_encodings = tokenizer(X_test, truncation=True, padding=True, max_length=128)

class FraudDataset(torch.utils.data.Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels
    
    def __getitem__(self, idx):
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item['labels'] = torch.tensor(self.labels[idx])
        return item
    
    def __len__(self):
        return len(self.labels)

train_dataset = FraudDataset(train_encodings, y_train)
test_dataset = FraudDataset(test_encodings, y_test)

# Training args - optimized for CPU
training_args = TrainingArguments(
    output_dir='./bert_fraud_model',
    num_train_epochs=3,
    per_device_train_batch_size=8,  # Smaller batch for CPU
    per_device_eval_batch_size=16,
    warmup_steps=500,
    weight_decay=0.01,
    logging_dir='./logs',
    logging_steps=50,
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="accuracy",
    fp16=False,  # No mixed precision on CPU
)

def compute_metrics(eval_pred):
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    accuracy = accuracy_score(labels, predictions)
    return {'accuracy': accuracy}

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset,
    compute_metrics=compute_metrics,
)

# Train
print("\n🚀 Starting training...")
print("⏱️  This will take 2-3 hours")
print("💤 You can leave this running and check back later\n")

start_time = datetime.now()
trainer.train()
end_time = datetime.now()

# Evaluate
print("\n📊 Evaluating...")
results = trainer.evaluate()
print(f"\n✅ Test Accuracy: {results['eval_accuracy']:.4f}")

# Save
print("\n💾 Saving model...")
model.save_pretrained('./bert_fraud_model')
tokenizer.save_pretrained('./bert_fraud_model')

# Summary
duration = end_time - start_time
print("\n" + "="*60)
print("✅ TRAINING COMPLETE!")
print("="*60)
print(f"Started: {start_time.strftime('%H:%M:%S')}")
print(f"Finished: {end_time.strftime('%H:%M:%S')}")
print(f"Duration: {duration}")
print(f"Accuracy: {results['eval_accuracy']:.2%}")
print("="*60)
print("\nModel saved to: ./bert_fraud_model/")
print("Restart your Streamlit app to use BERT predictions!")
print("="*60)

# Create done file
with open('bert_training_done.txt', 'w') as f:
    f.write(f"Training completed at {end_time}\n")
    f.write(f"Accuracy: {results['eval_accuracy']:.4f}\n")
    f.write(f"Duration: {duration}\n")
