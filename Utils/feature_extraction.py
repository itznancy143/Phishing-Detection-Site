import re
import pandas as pd
from urllib.parse import urlparse
import requests

class FeatureExtractor:
    """Extract features from URLs and email content for phishing detection."""
    
    def __init__(self):
        self.suspicious_keywords = [
            'verify', 'confirm', 'urgent', 'action required', 'click here',
            'update', 'validate', 'confirm identity', 'unlock', 'claim',
            'act now', 'limited time', 'password', 'account', 'bank',
            'reset', 'reactivate', 'suspended', 'compromised', 'unusual activity'
        ]
        self.suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.top', '.xyz', '.download']
    
    def extract_url_features(self, url):
        """Extract features from a URL."""
        features = {}
        
        try:
            parsed = urlparse(url)
            
            # 1. Check if HTTPS is used
            features['has_https'] = 1 if parsed.scheme == 'https' else 0
            
            # 2. Check for IP address in URL
            features['has_ip'] = 1 if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url) else 0
            
            # 3. Check domain length
            domain = parsed.netloc
            features['domain_length'] = len(domain)
            
            # 4. Check for @ symbol (phishing indicator)
            features['has_at_symbol'] = 1 if '@' in url else 0
            
            # 5. Check for suspicious TLD
            features['has_suspicious_tld'] = 1 if any(url.endswith(tld) for tld in self.suspicious_tlds) else 0
            
            # 6. Count subdomain levels
            features['subdomain_count'] = len(domain.split('.')) - 2
            
            # 7. Check for typosquatting (common misspellings)
            features['suspicious_domain'] = 1 if self._check_typosquatting(domain) else 0
            
            # 8. URL length (longer URLs can be suspicious)
            features['url_length'] = len(url)
            
            # 9. Check for special characters
            features['special_chars_count'] = len(re.findall(r'[!@#$%^&*()_+=\[\]{};:\'",.<>?/\\|`~-]', url))
            
            # 10. Check port number
            features['has_nonstandard_port'] = 1 if parsed.port and parsed.port not in [80, 443] else 0
            
        except Exception as e:
            print(f"Error extracting URL features: {e}")
            features = {k: 0 for k in range(10)}
        
        return features
    
    def extract_email_features(self, content):
        """Extract features from email content."""
        features = {}
        content_lower = content.lower()
        
        # 1. Check for urgent language
        urgent_words = ['urgent', 'immediate', 'act now', 'limited time', 'asap']
        features['has_urgent_language'] = 1 if any(word in content_lower for word in urgent_words) else 0
        
        # 2. Count suspicious keywords
        suspicious_count = sum(1 for keyword in self.suspicious_keywords if keyword in content_lower)
        features['suspicious_keyword_count'] = min(suspicious_count, 5)
        
        # 3. Check for generic greetings
        generic_greetings = ['dear user', 'dear customer', 'dear member', 'dear valued']
        features['generic_greeting'] = 1 if any(greeting in content_lower for greeting in generic_greetings) else 0
        
        # 4. Check for spelling errors (approximate)
        words = content.split()
        features['avg_word_length'] = sum(len(w) for w in words) / len(words) if words else 0
        
        # 5. Check for links in email
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        features['has_links'] = 1 if re.search(url_pattern, content) else 0
        
        # 6. Check for sensitive information requests
        sensitive_words = ['password', 'credit card', 'ssn', 'bank account', 'pin', 'cvv']
        features['asks_for_sensitive_info'] = 1 if any(word in content_lower for word in sensitive_words) else 0
        
        # 7. Check for attachments mentioned
        features['mentions_attachment'] = 1 if any(word in content_lower for word in ['attachment', 'document', 'file']) else 0
        
        # 8. Email length
        features['content_length'] = len(content)
        
        # 9. Exclamation mark count
        features['exclamation_count'] = content.count('!')
        
        # 10. Question mark count
        features['question_count'] = content.count('?')
        
        return features
    
    def _check_typosquatting(self, domain):
        """Simple typosquatting check."""
        legitimate_domains = ['google', 'facebook', 'twitter', 'amazon', 'microsoft', 'apple', 'paypal', 'bank']
        
        for legit in legitimate_domains:
            if legit in domain and domain != legit + '.com':
                return True
        
        return False
    
    def get_feature_names(self, feature_type='url'):
        """Get feature names for the extracted features."""
        if feature_type == 'url':
            return [
                'has_https', 'has_ip', 'domain_length', 'has_at_symbol',
                'has_suspicious_tld', 'subdomain_count', 'suspicious_domain',
                'url_length', 'special_chars_count', 'has_nonstandard_port'
            ]
        else:  # email
            return [
                'has_urgent_language', 'suspicious_keyword_count', 'generic_greeting',
                'avg_word_length', 'has_links', 'asks_for_sensitive_info',
                'mentions_attachment', 'content_length', 'exclamation_count', 'question_count'
            ]
