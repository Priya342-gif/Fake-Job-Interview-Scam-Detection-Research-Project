"""
BERT Training for Fraud Detection - Google Colab Version
========================================================
Run this in Google Colab with GPU enabled for fast training (10-15 min)

Steps:
1. Go to https://colab.research.google.com/
2. Upload this file OR copy-paste the code
3. Runtime > Change runtime type > GPU (T4)
4. Upload your training_dataset.csv when prompted
5. Download the trained model folder at the end
"""

# Install required packages
import sys
print("Installing packages...")
!pip install -q transformers torch scikit-learn pandas numpy

import pandas as pd
import numpy as np
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import os

print(f"\n{'='*60}")
print("BERT Fraud Detection Training")
print(f"{'='*60}")
print(f"Device: {'GPU ✓' if torch.cuda.is_available() else 'CPU (slow!)'}")
print(f"{'='*60}\n")

# Upload dataset
from google.colab import files
print("📁 Upload your training_dataset.csv file:")
uploaded = files.upload()
dataset_file = list(uploaded.keys())[0]

# Load data
print(f"\n📊 Loading dataset from {dataset_file}...")
df = pd.read_csv(dataset_file)
print(f"Total samples: {len(df):,}")
print(f"Fraud samples: {(df['label'] == 1).sum():,}")
print(f"Legitimate samples: {(df['label'] == 0).sum():,}")

# Prepare data
texts = df['text'].fillna('').astype(str).tolist()
labels = df['label'].tolist()

# Split
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.2, random_state=42, stratify=labels
)

print(f"\n📊 Split:")
print(f"Training: {len(X_train):,} samples")
print(f"Testing: {len(X_test):,} samples")

# Load tokenizer and model
print("\n🤖 Loading BERT model...")
model_name = 'bert-base-uncased'
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2,
    problem_type="single_label_classification"
)

# Tokenize
print("🔤 Tokenizing texts...")
train_encodings = tokenizer(X_train, truncation=True, padding=True, max_length=128)
test_encodings = tokenizer(X_test, truncation=True, padding=True, max_length=128)

# Dataset class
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

# Training arguments
training_args = TrainingArguments(
    output_dir='./bert_fraud_model',
    num_train_epochs=3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=32,
    warmup_steps=500,
    weight_decay=0.01,
    logging_dir='./logs',
    logging_steps=100,
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="accuracy",
    fp16=torch.cuda.is_available(),  # Use mixed precision on GPU
)

# Metrics
def compute_metrics(eval_pred):
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    accuracy = accuracy_score(labels, predictions)
    return {'accuracy': accuracy}

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=test_dataset,
    compute_metrics=compute_metrics,
)

# Train
print("\n🚀 Starting training...")
print("⏱️  This will take 10-15 minutes on GPU\n")
trainer.train()

# Evaluate
print("\n📊 Evaluating model...")
results = trainer.evaluate()
print(f"\n✅ Test Accuracy: {results['eval_accuracy']:.4f}")

# Predictions
print("\n🔮 Testing predictions...")
predictions = trainer.predict(test_dataset)
preds = np.argmax(predictions.predictions, axis=1)

print("\n" + "="*60)
print("Classification Report:")
print("="*60)
print(classification_report(y_test, preds, target_names=['Legitimate', 'Fraud']))

# Save model
print("\n💾 Saving model...")
model.save_pretrained('./bert_fraud_model')
tokenizer.save_pretrained('./bert_fraud_model')

print("\n✅ Training complete!")
print("="*60)

# Download model
print("\n📦 Downloading model folder...")
print("This will create a zip file you can download")

!zip -r bert_fraud_model.zip bert_fraud_model/

from google.colab import files
files.download('bert_fraud_model.zip')

print("\n" + "="*60)
print("NEXT STEPS:")
print("="*60)
print("1. Download the bert_fraud_model.zip file")
print("2. Extract it to your project folder:")
print("   c:\\Users\\HP\\OneDrive\\Pictures\\Documents\\fraudDetction\\")
print("3. The app will automatically use BERT for predictions!")
print("="*60)
