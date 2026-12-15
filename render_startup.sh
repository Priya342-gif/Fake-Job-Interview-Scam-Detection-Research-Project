#!/bin/bash
# ============================================
# Render Startup Script
# Configures environment and starts Streamlit
# ============================================

echo "🚀 Starting FraudGuard Pro Deployment..."
echo "========================================"

# Check if running on Render
if [ -z "$RENDER" ]; then
    echo "⚠️  Not running on Render. Skipping Render-specific setup."
else
    echo "✅ Detected Render environment"
fi

# Install system dependencies
echo "📦 Installing system dependencies..."

# Tesseract OCR
if ! command -v tesseract &> /dev/null; then
    echo "📥 Installing Tesseract OCR..."
    apt-get update
    apt-get install -y tesseract-ocr
    echo "✅ Tesseract installed"
else
    echo "✅ Tesseract already installed"
fi

# Python dependencies
echo "📥 Installing Python dependencies..."
pip install -r requirements.txt --no-cache-dir

# Verify critical imports
echo "🔍 Verifying imports..."
python -c "
import streamlit
import transformers
import pytesseract
import google.auth
print('✅ All critical imports verified')
" || {
    echo "⚠️  Warning: Some imports failed, but app may still work"
}

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p ~/.streamlit

# Configure Streamlit
cat > ~/.streamlit/config.toml << EOF
[logger]
level = "info"

[client]
showErrorDetails = true

[theme]
primaryColor = "#B44446"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#1a1a1a"
font = "sans serif"
EOF

echo "✅ Streamlit configured"

# Start the application
echo "🎯 Starting Streamlit application..."
streamlit run app_final.py \
    --server.port=$PORT \
    --server.address=0.0.0.0 \
    --server.headless=true \
    --logger.level=info
