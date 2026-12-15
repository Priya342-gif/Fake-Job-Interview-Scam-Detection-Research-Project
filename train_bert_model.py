"""
BERT Fine-Tuning for Job/Interview Fraud Detection
===================================================
Train BERT model on fraud detection dataset for better accuracy
"""

import pandas as pd
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    EarlyStoppingCallback
)
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score, classification_report
import os
from datetime import datetime

print("="*70)
print("BERT Fine-Tuning for Fraud Detection")
print("="*70)

# ==========================================
# 1. Load Dataset
# ==========================================
print("\n📂 Loading dataset...")
df = pd.read_csv(r'C:\Users\HP\Downloads\training_dataset.csv')

print(f"✅ Loaded {len(df)} samples")
print(f"   - Scam samples: {(df['label'] == 'scam').sum()}")
print(f"   - Legit samples: {(df['label'] == 'legit').sum()}")

# Prepare data
df['label_num'] = (df['label'] == 'scam').astype(int)
df['text'] = df['text'].fillna('').astype(str)

# Remove very short texts
df = df[df['text'].str.len() >= 10].copy()
print(f"✅ After filtering: {len(df)} samples")

# Convert to numpy arrays to avoid pandas indexing issues
texts_array = df['text'].to_numpy()
labels_array = df['label_num'].to_numpy()

# ==========================================
# 2. Train-Test Split
# ==========================================
print("\n📊 Splitting data...")
train_texts, val_texts, train_labels, val_labels = train_test_split(
    texts_array,
    labels_array,
    test_size=0.15,
    random_state=42,
    stratify=labels_array
)

print(f"✅ Train: {len(train_texts)} samples")
print(f"✅ Val:   {len(val_texts)} samples")
print(f"   - Train scams: {train_labels.sum()} ({train_labels.sum()/len(train_labels)*100:.1f}%)")
print(f"   - Val scams:   {val_labels.sum()} ({val_labels.sum()/len(val_labels)*100:.1f}%)")

# ==========================================
# 3. Load Tokenizer & Model
# ==========================================
print("\n🤖 Loading BERT model...")
model_name = "distilbert-base-uncased"  # Faster, smaller version of BERT
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2,
    problem_type="single_label_classification"
)

print(f"✅ Model: {model_name}")
print(f"   Parameters: {model.num_parameters():,}")

# ==========================================
# 4. Create Dataset Class
# ==========================================
class FraudDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = int(self.labels[idx])
        
        encoding = self.tokenizer(
            text,
            add_special_tokens=True,
            max_length=self.max_length,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

train_dataset = FraudDataset(train_texts, train_labels, tokenizer)
val_dataset = FraudDataset(val_texts, val_labels, tokenizer)

print(f"✅ Datasets created")

# ==========================================
# 5. Evaluation Metrics
# ==========================================
def compute_metrics(eval_pred):
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, predictions, average='binary'
    )
    acc = accuracy_score(labels, predictions)
    
    return {
        'accuracy': acc,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }

# ==========================================
# 6. Training Configuration
# ==========================================
print("\n⚙️ Configuring training...")

output_dir = 'bert_fraud_model'
os.makedirs(output_dir, exist_ok=True)

training_args = TrainingArguments(
    output_dir=output_dir,
    
    # Training hyperparameters
    num_train_epochs=5,              # More epochs for better learning
    per_device_train_batch_size=16,  # Adjust based on GPU memory
    per_device_eval_batch_size=32,
    learning_rate=2e-5,              # Standard BERT learning rate
    weight_decay=0.01,
    warmup_steps=500,
    
    # Evaluation & saving
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    
    # Logging
    logging_steps=100,
    
    # Performance
    fp16=torch.cuda.is_available(),  # Use mixed precision if GPU available
    dataloader_num_workers=0,        # Set to 0 for Windows compatibility
    
    # Save space
    save_total_limit=2,              # Keep only 2 best checkpoints
)

print(f"✅ Training config:")
print(f"   - Epochs: {training_args.num_train_epochs}")
print(f"   - Batch size: {training_args.per_device_train_batch_size}")
print(f"   - Learning rate: {training_args.learning_rate}")
print(f"   - Device: {'GPU (CUDA)' if torch.cuda.is_available() else 'CPU'}")

# ==========================================
# 7. Train Model
# ==========================================
print("\n🚀 Starting training...")
print("-" * 70)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics,
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)]
)

# Train
train_result = trainer.train()

print("\n" + "=" * 70)
print("✅ Training completed!")
print("=" * 70)

# ==========================================
# 8. Evaluate Model
# ==========================================
print("\n📊 Evaluating model...")
eval_results = trainer.evaluate()

print("\n🎯 Validation Results:")
print(f"   - Accuracy:  {eval_results['eval_accuracy']:.4f} ({eval_results['eval_accuracy']*100:.2f}%)")
print(f"   - Precision: {eval_results['eval_precision']:.4f}")
print(f"   - Recall:    {eval_results['eval_recall']:.4f}")
print(f"   - F1 Score:  {eval_results['eval_f1']:.4f}")

# ==========================================
# 9. Test on Sample Fraud Cases
# ==========================================
print("\n🧪 Testing on sample fraud cases...")

test_cases = [
    {
        "text": "Congratulations! You are selected for software engineer role. Send ₹5000 for training. Contact on WhatsApp: 9876543210",
        "expected": "SCAM"
    },
    {
        "text": "Thank you for applying. We would like to schedule an interview with you next Tuesday at 2 PM. Please confirm your availability.",
        "expected": "LEGIT"
    },
    {
        "text": "Pay ₹1000 registration fee to confirm your job. Selected without interview. Join immediately!",
        "expected": "SCAM"
    },
    {
        "text": "Dear candidate, Your interview is scheduled for tomorrow at our office. Please bring your resume and ID proof.",
        "expected": "LEGIT"
    },
    {
        "text": "URGENT! Transfer money now! Selected for high paying job. No interview needed. Pay training fee of ₹3000.",
        "expected": "SCAM"
    }
]

model.eval()
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model.to(device)

print("\n" + "-" * 70)
for i, case in enumerate(test_cases, 1):
    inputs = tokenizer(
        case['text'],
        add_special_tokens=True,
        max_length=128,
        padding='max_length',
        truncation=True,
        return_tensors='pt'
    )
    
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]
        prediction = torch.argmax(probs).item()
    
    pred_label = "SCAM" if prediction == 1 else "LEGIT"
    scam_prob = probs[1].item()
    
    status = "✅" if pred_label == case['expected'] else "❌"
    
    print(f"\n{status} Test {i}:")
    print(f"   Text: {case['text'][:80]}...")
    print(f"   Expected: {case['expected']}")
    print(f"   Predicted: {pred_label} (Scam prob: {scam_prob:.1%})")

# ==========================================
# 10. Save Model
# ==========================================
print("\n💾 Saving model...")
trainer.save_model(output_dir)
tokenizer.save_pretrained(output_dir)

print(f"✅ Model saved to: {output_dir}/")
print(f"   - config.json")
print(f"   - model.safetensors")
print(f"   - tokenizer files")

# Save metadata
metadata = {
    'model_name': model_name,
    'train_samples': len(train_texts),
    'val_samples': len(val_texts),
    'accuracy': float(eval_results['eval_accuracy']),
    'precision': float(eval_results['eval_precision']),
    'recall': float(eval_results['eval_recall']),
    'f1': float(eval_results['eval_f1']),
    'trained_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
}

import json
with open(f'{output_dir}/training_metadata.json', 'w') as f:
    json.dump(metadata, f, indent=2)

print(f"✅ Metadata saved")

# ==========================================
# Summary
# ==========================================
print("\n" + "=" * 70)
print("🎉 BERT Training Complete!")
print("=" * 70)
print(f"\n📊 Final Results:")
print(f"   Model: {model_name}")
print(f"   Accuracy:  {eval_results['eval_accuracy']*100:.2f}%")
print(f"   Precision: {eval_results['eval_precision']:.4f}")
print(f"   Recall:    {eval_results['eval_recall']:.4f}")
print(f"   F1 Score:  {eval_results['eval_f1']:.4f}")
print(f"\n📁 Model Location: {os.path.abspath(output_dir)}")
print(f"\n✅ Ready to use in Streamlit app!")
print(f"   App will automatically detect and use the fine-tuned model.")
print("=" * 70)
