# 🚀 BERT Training on Google Colab - Step by Step Guide

## 📋 Prerequisites
- Google account (free)
- `training_dataset.csv` file (you have this)
- `BERT_Fraud_Training_Colab.ipynb` file (created)

---

## ⏱️ Time Required: ~25 minutes

---

## 📝 STEP-BY-STEP INSTRUCTIONS

### **STEP 1: Open Google Colab** (1 minute)
1. Go to: **https://colab.research.google.com/**
2. Sign in with your Google account

### **STEP 2: Upload the Notebook** (1 minute)
1. Click **File** → **Upload notebook**
2. Select `BERT_Fraud_Training_Colab.ipynb` from your project folder
3. Wait for upload to complete

### **STEP 3: Enable GPU** (30 seconds) ⚡ IMPORTANT!
1. Click **Runtime** (top menu)
2. Click **Change runtime type**
3. Under "Hardware accelerator" select: **T4 GPU**
4. Click **Save**

> ⚠️ **Without GPU, training will take 6-8 hours! With GPU: only 15-20 minutes**

### **STEP 4: Run the Cells** (20 minutes)

Click on the first cell and press **Shift + Enter** to run it. Then continue with each cell:

#### **Cell 1-2: Install libraries & Check GPU** (2 min)
- Installs transformers, PyTorch, etc.
- Shows GPU name (should say "Tesla T4" or similar)
- If it says "CPU", go back to Step 3!

#### **Cell 3: Upload Dataset** (1 min)
- Click "Choose Files" button
- Select `training_dataset.csv` from your project folder
- Wait for upload (file is ~5MB)
- Should show: "Total samples: 15985"

#### **Cell 4-6: Prepare Data & Load BERT** (2 min)
- Prepares dataset
- Loads BERT model
- Just press Shift+Enter on each cell

#### **Cell 7-8: Train the Model** (15-20 min) ⏳
- **This is the longest step**
- You'll see progress bars and training metrics
- Each epoch takes ~5-7 minutes (3 epochs total)
- **Don't close the browser!**
- You can minimize the window and do other work

#### **Cell 9-10: Evaluate & Test** (1 min)
- Shows accuracy, F1 score
- Tests on sample messages
- Should show 95%+ accuracy

#### **Cell 11-13: Save & Download** (2 min)
- Creates ZIP file (~400MB)
- Automatically downloads to your computer
- File name: `bert_fraud_model_trained.zip`

---

## 💾 STEP 5: Install the Trained Model (3 minutes)

After download completes:

### **On Your PC:**

1. **Extract the ZIP file**
   - Right-click `bert_fraud_model_trained.zip`
   - Click "Extract All"
   - Extract to your project folder

2. **Replace old model**
   ```
   Your project folder:
   ├── bert_fraud_model/  ← DELETE or rename this (old SST-2 model)
   ├── bert_fraud_model_trained/  ← Extracted folder
   ```

3. **Rename the folder**
   - Rename `bert_fraud_model_trained` to `bert_fraud_model`

4. **Final structure should be:**
   ```
   fraudDetection/
   ├── bert_fraud_model/  ← New trained model
   │   ├── config.json
   │   ├── model.safetensors
   │   ├── tokenizer.json
   │   └── ...
   ├── app_company_verify.py
   ├── training_dataset.csv
   └── ...
   ```

---

## 🧪 STEP 6: Test the New Model (2 minutes)

1. **Start your app:**
   ```powershell
   streamlit run app_company_verify.py --server.port=8501
   ```

2. **Go to:** http://localhost:8501

3. **Test with LEGITIMATE message:**
   ```
   We are pleased to offer you the position of Senior Software Engineer at Microsoft. 
   Your starting salary will be $120,000 per year with full benefits.
   ```
   **Expected:** ✅ LEGITIMATE (Low risk, 20-40%)

4. **Test with FRAUD message:**
   ```
   congratulations u get selected pay Rs 5000 registration fee immediately 
   through phonepe send screenshot urgent work from home earn 50000
   ```
   **Expected:** 🚨 SCAM (High risk, 90-95%)

---

## ✅ Success Indicators

Your training was successful if:

- ✅ Training accuracy: **95%+**
- ✅ Validation accuracy: **95%+**
- ✅ F1 Score: **0.85+**
- ✅ Legitimate messages show LOW RISK
- ✅ Fraud messages show HIGH RISK
- ✅ Model used shows: **"BERT"**

---

## ⚠️ Troubleshooting

### "No GPU available"
- Go back to Runtime → Change runtime type → Select T4 GPU
- Restart runtime: Runtime → Restart runtime

### "Out of memory"
- Reduce batch size in Cell 7:
  - Change `per_device_train_batch_size=16` to `8`
  - Change `per_device_eval_batch_size=32` to `16`

### Training too slow (>30 minutes)
- Check if GPU is enabled (Cell 2 should show "Tesla T4")
- If on CPU, enable GPU and restart

### Download fails
- Try downloading again: re-run Cell 13
- Or manually download from Files panel (left sidebar)

### Model still giving wrong results
- Make sure you renamed folder correctly to `bert_fraud_model`
- Delete old model folder completely
- Restart Streamlit app

---

## 📞 Need Help?

If stuck on any step, share:
1. Which step you're on
2. Screenshot of the error
3. Output of the cell

---

## 🎯 Summary

| Step | Time | What happens |
|------|------|--------------|
| 1-3 | 2 min | Setup Colab + Enable GPU |
| 4 | 20 min | Train BERT model |
| 5 | 3 min | Install trained model |
| 6 | 2 min | Test the model |
| **TOTAL** | **~27 min** | **BERT trained & working!** |

---

**Ready to start? Open Google Colab and upload the notebook!** 🚀
