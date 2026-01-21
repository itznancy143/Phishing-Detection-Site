# 🛡️ Phishing Detection System

A comprehensive web-based system designed to identify and protect against phishing attacks. This application analyzes URLs and email content to detect phishing indicators and provides users with actionable recommendations.

## 📋 Features

### Core Detection Features
- **URL Analysis**
  - HTTPS/SSL encryption verification
  - IP address detection
  - Domain reputation checking
  - Typosquatting detection
  - Suspicious TLD identification
  - Port anomaly detection

- **Email Content Analysis**
  - Urgency tactic detection
  - Suspicious keyword identification
  - Grammar and spelling error detection
  - Generic greeting recognition
  - Sensitive information request alerts
  - Attachment threat detection

- **Risk Scoring**
  - 0-100% risk assessment
  - Real-time risk classification (SAFE/SUSPICIOUS/DANGEROUS)
  - Visual risk meter with color-coded indicators
  - Detailed findings for each analysis

### User Interface
- **Dashboard**
  - Clean, modern dark theme interface
  - Real-time analysis results
  - Detailed findings and recommendations
  - Analysis history tracking
  - Educational phishing tips section

- **Login System**
  - Secure authentication interface
  - Password visibility toggle
  - Remember me functionality
  - Professional design with animations

- **Responsive Design**
  - Mobile-friendly interface
  - Tablet and desktop optimization
  - Touch-friendly controls
  - Smooth animations and transitions

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

1. **Navigate to project directory:**
```bash
cd Phishing
```

2. **Install required dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the Flask application:**
```bash
python App.py
```

4. **Access the application:**
Open your browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
Phishing/
├── App.py                 # Flask application entry point
├── Train_model.py         # ML model training script
├── requirements.txt       # Python dependencies
├── README.md              # This file
│
├── Templates/             # HTML templates
│   ├── index.html         # Main dashboard
│   └── login.html         # Login page
│
├── Static/                # CSS and JavaScript
│   ├── style.css          # Stylesheet
│   └── script.js          # Client-side logic
│
├── DataBase/              # Database files
│
├── DataSet/               # Training data
│
├── model/                 # ML model files
│
└── Utils/                 # Utility modules
```

## 🎯 How to Use

### 1. Login
- Navigate to the login page
- Enter your credentials
- Click "Login" to access the dashboard

### 2. Analyze a URL or Email
1. Go to the dashboard
2. Paste a URL or email content in the analysis box
3. Click the "Analyze" button (or press Ctrl+Enter)
4. Review the results instantly

### 3. Interpret Results

**Risk Scores:**
- **0-30%**: SAFE ✓ - Appears to be legitimate
- **30-60%**: SUSPICIOUS ⚠️ - Proceed with caution
- **60-100%**: DANGEROUS ✗ - Do not interact

**Findings Section:**
- ✓ Green indicators: Positive security features
- ✗ Red indicators: Concerning phishing indicators
- ⚠️ Yellow indicators: Warning signs

### 4. View Analysis History
- Recent analyses appear in the "Recent Analyses" section
- Click any history item to re-analyze it
- History is stored locally in your browser

## 🔍 Detection Methodology

### URL Analysis Checks
```
✓ HTTPS/SSL encryption verification
✓ Domain legitimacy checking
✓ IP address usage detection
✓ Suspicious TLD identification
✓ Non-standard port detection
✓ URL length analysis
✓ Query parameter analysis
```

### Email Analysis Checks
```
✓ Urgency tactics (urgent, immediately, verify)
✓ Suspicious keywords (password, credit card, SSN)
✓ Grammar and spelling errors
✓ Generic greetings
✓ Sensitive information requests
✓ Attachment mentions
```

## 🛡️ Security Best Practices

### Tips for Users
1. **Check the Sender**: Always verify sender email addresses carefully
2. **Hover Over Links**: Don't click links directly; hover to see actual URL
3. **Look for HTTPS**: Legitimate sites use HTTPS encryption
4. **Be Suspicious of Urgency**: Phishers often create artificial urgency
5. **Never Share Passwords**: Real companies never ask for passwords via email
6. **Watch for Generic Greetings**: Legitimate companies use your name
7. **Report Phishing**: Report suspicious emails to your email provider
8. **Keep Software Updated**: Update browsers and security software regularly

## 📊 Risk Assessment Categories

### SAFE (0-30%)
- Uses HTTPS encryption
- Legitimate domain with good reputation
- Normal URL structure
- No suspicious indicators

### SUSPICIOUS (30-60%)
- Minor concerning indicators
- New or unfamiliar domain
- Non-standard features
- Mixed security signals
- **Action**: Verify with caution

### DANGEROUS (60-100%)
- Multiple phishing indicators
- Known phishing domain
- IP-based address
- Suspicious TLD
- Generic greetings with urgent requests
- **Action**: Do not interact, report to provider

## 🔧 Configuration

### Adjusting Risk Thresholds
Edit the risk score calculation in `Static/script.js`:

```javascript
function calculateRiskScore(input, isUrl) {
    let score = 0;
    // Modify individual checks and weights here
}
```

### Customizing Detection Rules
- URL checks: Lines 80-110 in `script.js`
- Email checks: Lines 112-130 in `script.js`
- Suspicious domains list: Line 155
- Suspicious TLDs: Line 167

## 📈 Machine Learning Integration

The system includes provisions for ML model integration:

1. **Training Data**: Place training datasets in `DataSet/`
2. **Model Training**: Run `Train_model.py` to train models
3. **Model Storage**: Trained models stored in `model/`
4. **Integration**: Update `App.py` to use trained models

## 🐛 Troubleshooting

### CSS/JavaScript Not Loading
- Ensure relative paths are correct: `../Static/`
- Check browser console for 404 errors
- Clear browser cache (Ctrl+F5)

### Analysis Not Working
- Verify JavaScript console for errors
- Check Flask server is running
- Ensure input field is not empty

### History Not Saving
- Check browser localStorage is enabled
- Verify cookies are allowed
- Check browser developer tools console

## 📝 API Integration

To connect with a backend ML model, update the `performAnalysis()` function in `script.js`:

```javascript
async function performAnalysis(input) {
    const response = await fetch('/api/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ input: input })
    });
    
    return await response.json();
}
```

## 🔐 Security Considerations

- **Frontend Validation**: All client-side analysis is for demonstration
- **Backend Validation**: Implement server-side verification for production
- **HTTPS Only**: Always use HTTPS in production
- **Rate Limiting**: Implement rate limiting to prevent abuse
- **Data Privacy**: Do not store analyzed URLs without user consent
- **Model Updates**: Regularly update detection models

## 📚 Educational Resources

### Understanding Phishing
- Email Spoofing
- URL Manipulation
- Typosquatting
- Social Engineering
- Credential Harvesting

### Related Technologies
- SSL/TLS Encryption
- Domain Registration
- Email Authentication (SPF, DKIM, DMARC)
- Machine Learning for Security
- Web Security Best Practices

## 🤝 Contributing

To contribute to this project:

1. Test new detection methods
2. Improve risk scoring algorithms
3. Add more phishing indicators
4. Enhance UI/UX
5. Optimize performance

## 📄 License

This project is provided as-is for educational and security purposes.

## ⚠️ Disclaimer

This tool is designed to help identify potential phishing attacks. However:
- No system is 100% accurate
- Always use multiple verification methods
- Consult security professionals for critical decisions
- Report actual phishing to proper authorities
- Keep security software updated

## 📞 Support & Feedback

For issues, questions, or suggestions:
- Check the troubleshooting section above
- Review browser console for error messages
- Verify all dependencies are installed
- Ensure Flask server is running correctly

## 🎓 Learning Outcomes

Users of this system will learn:
- How to identify phishing attacks
- Common phishing tactics and indicators
- Email security best practices
- URL analysis techniques
- Risk assessment methodologies
- Cybersecurity awareness

---

**Last Updated**: January 19, 2026

🛡️ **Stay Safe Online!**
