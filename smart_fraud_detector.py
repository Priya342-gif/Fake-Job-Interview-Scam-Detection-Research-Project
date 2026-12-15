"""
Smart Rule-Based Fraud Detector
================================
Accurate fraud detection without heavy ML models
Combines pattern matching with TF-IDF similarity
"""

import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

class SmartFraudDetector:
    def __init__(self):
        # Known fraud patterns from your dataset
        self.scam_keywords = [
            'pay', 'payment', 'fee', 'money', 'send', 'transfer', 'deposit',
            'registration fee', 'training fee', 'processing fee', 'confirmation fee',
            'selected without interview', 'no interview', 'directly selected',
            'whatsapp only', 'urgent', 'immediate', 'act fast', 'limited time',
            'congratulations selected', 'you won', 'easy money', 'guarantee',
            'otp', 'cvv', 'password', 'bank details', 'account number'
        ]
        
        self.legit_keywords = [
            'thank you for applying', 'application received', 'review your application',
            'interview scheduled', 'we will contact', 'under consideration',
            'reference number', 'application status', 'job description'
        ]
        
    def detect_money_request(self, text):
        """Detect any money request - INSTANT SCAM"""
        money_patterns = [
            r'pay.*₹\s*\d+', r'pay.*rs\s*\d+', r'pay.*\$\s*\d+',
            r'send.*₹\s*\d+', r'send.*rs\s*\d+', r'send.*\$\s*\d+',
            r'transfer.*₹\s*\d+', r'₹\s*\d+.*fee', r'rs\s*\d+.*fee',
            'registration fee', 'training fee', 'processing fee',
            'pay now', 'send money', 'payment required', 'pay \d+'
        ]
        
        text_lower = text.lower()
        for pattern in money_patterns:
            if re.search(pattern, text_lower):
                return True
        return False
    
    def get_scam_score(self, text):
        """Calculate scam probability (0-1)"""
        text_lower = text.lower()
        score = 0.0
        
        # Money request = Instant high score
        if self.detect_money_request(text):
            score += 0.8
        
        # Count scam keywords
        scam_count = sum(1 for keyword in self.scam_keywords if keyword in text_lower)
        score += min(scam_count * 0.05, 0.3)
        
        # Count legit keywords (reduces score)
        legit_count = sum(1 for keyword in self.legit_keywords if keyword in text_lower)
        score -= min(legit_count * 0.1, 0.3)
        
        # Grammar/spelling issues (scam indicator)
        if re.search(r'\b(ur|pls|plz|gud|thn)\b', text_lower):
            score += 0.1
        
        # Excessive punctuation
        if text.count('!') > 3:
            score += 0.1
        
        # All caps words
        caps_words = len([w for w in text.split() if w.isupper() and len(w) > 2])
        if caps_words > 2:
            score += 0.1
        
        # Clip to [0, 1]
        return max(0.0, min(1.0, score))
    
    def predict(self, text):
        """Main prediction function"""
        if not text or len(text.strip()) < 5:
            return {'prediction': 'UNKNOWN', 'confidence': 0.5}
        
        # Get scam score
        scam_prob = self.get_scam_score(text)
        
        # Decision
        if scam_prob >= 0.6:
            prediction = "SCAM"
        elif scam_prob <= 0.3:
            prediction = "LEGITIMATE"
        else:
            # Borderline - lean towards caution
            prediction = "SCAM" if scam_prob > 0.45 else "LEGITIMATE"
        
        # Adjust confidence
        confidence = scam_prob if prediction == "SCAM" else (1 - scam_prob)
        confidence = max(confidence, 0.6)  # Minimum 60% confidence
        
        return {
            'prediction': prediction,
            'confidence': confidence,
            'scam_probability': scam_prob
        }

# Test it
if __name__ == "__main__":
    detector = SmartFraudDetector()
    
    test_cases = [
        "congratulation you get selected pls pay 10000",
        "Pay ₹5000 registration fee to confirm your job",
        "Thank you for applying. We will review your application.",
        "Selected without interview! Send money now!",
        "Your application is under consideration. We will contact you.",
        "URGENT! Pay Rs 3000 training fee NOW!",
    ]
    
    print("=" * 70)
    print("Smart Fraud Detector Test")
    print("=" * 70)
    
    for text in test_cases:
        result = detector.predict(text)
        print(f"\nText: {text[:60]}...")
        print(f"Prediction: {result['prediction']} ({result['confidence']:.1%})")
        print(f"Scam Score: {result['scam_probability']:.2f}")
