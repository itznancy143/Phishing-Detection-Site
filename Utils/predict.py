import os
import joblib
import numpy as np
from .feature_extraction import FeatureExtractor

class PhishingPredictor:
    """Predict phishing probability for URLs and emails."""
    
    def __init__(self, model_path=None, vectorizer_path=None):
        self.model_path = model_path or os.path.join(
            os.path.dirname(__file__), '..', 'model', 'phishing_model.pkl'
        )
        self.vectorizer_path = vectorizer_path or os.path.join(
            os.path.dirname(__file__), '..', 'model', 'vectorizer.pkl'
        )
        
        self.feature_extractor = FeatureExtractor()
        self.model = None
        self.vectorizer = None
        self.load_model()
    
    def load_model(self):
        """Load the trained model and vectorizer."""
        try:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
            if os.path.exists(self.vectorizer_path):
                self.vectorizer = joblib.load(self.vectorizer_path)
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = None
            self.vectorizer = None
    
    def predict_url(self, url):
        """Predict phishing probability for a URL."""
        try:
            features = self.feature_extractor.extract_url_features(url)
            
            if self.model is None:
                return self._rule_based_url_prediction(url, features)
            
            # Convert features to array
            feature_array = np.array([list(features.values())])
            probability = self.model.predict_proba(feature_array)[0][1]
            
            return {
                'probability': float(probability),
                'is_phishing': probability > 0.5,
                'confidence': float(max(probability, 1 - probability)),
                'risk_score': int(probability * 100)
            }
        except Exception as e:
            print(f"Error predicting URL: {e}")
            return {'probability': 0, 'is_phishing': False, 'confidence': 0, 'risk_score': 0}
    
    def predict_email(self, content):
        """Predict phishing probability for email content."""
        try:
            features = self.feature_extractor.extract_email_features(content)
            
            if self.model is None:
                return self._rule_based_email_prediction(content, features)
            
            # Convert features to array
            feature_array = np.array([list(features.values())])
            probability = self.model.predict_proba(feature_array)[0][1]
            
            return {
                'probability': float(probability),
                'is_phishing': probability > 0.5,
                'confidence': float(max(probability, 1 - probability)),
                'risk_score': int(probability * 100)
            }
        except Exception as e:
            print(f"Error predicting email: {e}")
            return {'probability': 0, 'is_phishing': False, 'confidence': 0, 'risk_score': 0}
    
    def _rule_based_url_prediction(self, url, features):
        """Fallback rule-based URL prediction."""
        risk_score = 0
        
        if features['has_https'] == 0:
            risk_score += 20
        if features['has_ip'] == 1:
            risk_score += 25
        if features['has_at_symbol'] == 1:
            risk_score += 30
        if features['has_suspicious_tld'] == 1:
            risk_score += 15
        if features['suspicious_domain'] == 1:
            risk_score += 25
        if features['url_length'] > 75:
            risk_score += 10
        if features['special_chars_count'] > 10:
            risk_score += 10
        if features['has_nonstandard_port'] == 1:
            risk_score += 20
        
        risk_score = min(risk_score, 100)
        
        return {
            'probability': risk_score / 100,
            'is_phishing': risk_score > 50,
            'confidence': 0.7,
            'risk_score': risk_score
        }
    
    def _rule_based_email_prediction(self, content, features):
        """Fallback rule-based email prediction."""
        risk_score = 0
        
        if features['has_urgent_language'] == 1:
            risk_score += 20
        if features['suspicious_keyword_count'] > 2:
            risk_score += features['suspicious_keyword_count'] * 8
        if features['generic_greeting'] == 1:
            risk_score += 15
        if features['asks_for_sensitive_info'] == 1:
            risk_score += 30
        if features['mentions_attachment'] == 1:
            risk_score += 15
        if features['exclamation_count'] > 5:
            risk_score += 10
        
        risk_score = min(risk_score, 100)
        
        return {
            'probability': risk_score / 100,
            'is_phishing': risk_score > 50,
            'confidence': 0.7,
            'risk_score': risk_score
        }
    
    def get_risk_classification(self, risk_score):
        """Classify risk level based on score."""
        if risk_score < 33:
            return 'SAFE'
        elif risk_score < 67:
            return 'SUSPICIOUS'
        else:
            return 'DANGEROUS'
    
    def analyze_url(self, url):
        """Comprehensive URL analysis."""
        prediction = self.predict_url(url)
        features = self.feature_extractor.extract_url_features(url)
        
        findings = []
        
        if features['has_https'] == 0:
            findings.append('⚠️ No HTTPS encryption detected')
        if features['has_ip'] == 1:
            findings.append('⚠️ URL contains IP address instead of domain')
        if features['has_at_symbol'] == 1:
            findings.append('⚠️ URL contains @ symbol')
        if features['has_suspicious_tld'] == 1:
            findings.append('⚠️ Suspicious TLD detected')
        if features['suspicious_domain'] == 1:
            findings.append('⚠️ Domain appears to be a typosquatting attempt')
        if features['url_length'] > 75:
            findings.append('⚠️ URL is unusually long')
        if features['subdomain_count'] > 3:
            findings.append('⚠️ Multiple subdomain levels detected')
        
        if not findings:
            findings.append('✅ No obvious phishing indicators detected')
        
        return {
            'prediction': prediction,
            'risk_classification': self.get_risk_classification(prediction['risk_score']),
            'findings': findings,
            'features': features
        }
    
    def analyze_email(self, content):
        """Comprehensive email analysis."""
        prediction = self.predict_email(content)
        features = self.feature_extractor.extract_email_features(content)
        
        findings = []
        
        if features['has_urgent_language'] == 1:
            findings.append('⚠️ Uses urgent/pressure tactics')
        if features['suspicious_keyword_count'] > 2:
            findings.append(f'⚠️ Contains {features["suspicious_keyword_count"]} suspicious keywords')
        if features['generic_greeting'] == 1:
            findings.append('⚠️ Uses generic greeting instead of your name')
        if features['asks_for_sensitive_info'] == 1:
            findings.append('⚠️ Requests sensitive information')
        if features['mentions_attachment'] == 1:
            findings.append('⚠️ Mentions attachments or documents')
        if features['exclamation_count'] > 5:
            findings.append('⚠️ Excessive exclamation marks')
        
        if not findings:
            findings.append('✅ No obvious phishing indicators detected')
        
        return {
            'prediction': prediction,
            'risk_classification': self.get_risk_classification(prediction['risk_score']),
            'findings': findings,
            'features': features
        }
