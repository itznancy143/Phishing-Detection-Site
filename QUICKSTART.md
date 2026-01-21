# 🛡️ Phishing Detection System - Quick Start Guide

## 30-Second Setup

### Windows PowerShell

```powershell
# 1. Install dependencies (2 min)
pip install -r requirements.txt

# 2. Run application
python App.py
```

### Mac/Linux Terminal

```bash
# 1. Install dependencies (2 min)
pip3 install -r requirements.txt

# 2. Run application
python3 App.py
```

## Access the Application

Open your browser and go to:
```
http://localhost:5000
```

## First Time Setup

1. **Register Account**
   - Click "Create Account"
   - Enter username, email, password
   - Click "Register"

2. **Login**
   - Enter your credentials
   - Click "Login"

3. **Analyze a URL**
   - Paste a URL: `https://example.com`
   - Click "Analyze"
   - View results

4. **Analyze Email**
   - Click "Email" tab
   - Paste email content
   - Click "Analyze"
   - View results

## Features Demonstrated

### URL Analysis
```
Input:  https://google.com
Result: SAFE (Low risk)

Input:  http://192.168.1.1@phishing.com/verify
Result: DANGEROUS (High risk)
```

### Email Analysis
```
Input:  "Dear User, click here to verify your account immediately"
Result: SUSPICIOUS (Medium risk)

Input:  "Thank you for your purchase"
Result: SAFE (Low risk)
```

## Risk Levels

🟢 **SAFE** (0-33%)
- No suspicious indicators
- Safe to interact with

🟡 **SUSPICIOUS** (34-66%)
- Some warning signs
- Verify before interacting

🔴 **DANGEROUS** (67-100%)
- Strong phishing indicators
- Do NOT interact

## Available Analysis

### URL Features Detected
- ✅ HTTPS/SSL encryption
- ✅ IP address in URL
- ✅ @ symbol (phishing indicator)
- ✅ Suspicious TLDs (.tk, .ml, etc.)
- ✅ Typosquatting (misspelled domains)
- ✅ Excessive subdomains
- ✅ Unusual URL length
- ✅ Special characters

### Email Features Detected
- ✅ Urgent language ("Act now!", "Limited time")
- ✅ Suspicious keywords (verify, confirm, update)
- ✅ Generic greetings (Dear User)
- ✅ Requests for sensitive info
- ✅ Attachment mentions
- ✅ Excessive punctuation

## Dashboard Features

- 📊 **Real-time Analysis**: Instant phishing detection
- 📈 **Risk Meter**: Visual risk assessment
- 📋 **History**: View past analyses
- 👤 **User Profile**: Account information
- 🔄 **Clear History**: Remove old analyses

## Tips for Use

1. **Test URLs**
   - Safe: https://google.com, https://github.com
   - Suspicious: https://example.tk, https://192.168.1.1
   - Phishing: https://go0gle.com (typosquatting)

2. **Test Emails**
   - Real: "Thank you for your order"
   - Suspicious: "Verify your account now"
   - Phishing: "Urgent: Update your password immediately"

3. **Share Results**
   - Copy analysis findings
   - Share with team members
   - Report suspicious items

## Common Questions

**Q: How accurate is the detection?**
A: High risk items (67%+) are very likely phishing. Lower risk items should be verified manually.

**Q: Can I analyze real emails?**
A: Yes, copy the email content and paste it in the Email tab.

**Q: Is my data saved?**
A: Yes, in your analysis history. You can clear it anytime.

**Q: Can I analyze multiple items at once?**
A: Currently one at a time. Check history for past analyses.

**Q: What if I disagree with the result?**
A: Trust your instincts. The system is a helper, not absolute truth.

## Keyboard Shortcuts

- **Ctrl+Enter** in analysis field: Submit analysis
- **Tab** key: Move between URL and Email tabs

## Troubleshooting

### "Port 5000 already in use"
```powershell
# Find and stop the process using port 5000
Get-Process | Where-Object {$_.ProcessName -eq "python"} | Stop-Process

# Or use a different port in App.py
```

### "ModuleNotFoundError"
```powershell
pip install -r requirements.txt --upgrade
```

### "Database error"
```powershell
# Delete the database and restart
Remove-Item DataBase\user.db
python App.py
```

## Keyboard Commands

| Action | Keys |
|--------|------|
| Analyze | Ctrl+Enter |
| Tab: URL | Click URL tab |
| Tab: Email | Click Email tab |
| Logout | Click Logout button |
| Clear History | Click Clear History |

## Performance Notes

- Feature extraction: ~50ms
- Prediction: ~10ms
- Total analysis: ~100-200ms

**Most analyses complete in under 1 second!**

## What's Included

✅ Full web application
✅ User authentication
✅ Real-time analysis
✅ Analysis history
✅ Beautiful dark UI
✅ Mobile responsive
✅ API endpoints
✅ ML model (optional)
✅ Complete documentation

## Advanced: Train Your Own Model

```powershell
# Only if you have phishing dataset
python train_model.py
```

This will:
1. Load data from DataSet/phishing_data.csv
2. Extract features
3. Train Random Forest model
4. Display accuracy metrics
5. Save model to model/phishing_model.pkl

## System Requirements

- Python 3.8+
- 100MB disk space
- 512MB RAM
- Any browser (Chrome, Firefox, Safari, Edge)

## Browser Support

- ✅ Chrome/Edge (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Mobile browsers

## Security Notes

1. Don't share your credentials
2. Don't use your real passwords on test
3. Run locally (not on public network initially)
4. Change SECRET_KEY in production

## Getting Help

1. Check README.md for overview
2. See SETUP.md for installation help
3. Review API_DOCS.md for endpoints
4. Check DEVELOPMENT.md for architecture

## Next Steps

1. ✅ Install and run
2. ✅ Create account
3. ✅ Test with sample URLs/emails
4. ✅ Check analysis results
5. ✅ Explore history and features
6. (Optional) Train ML model with your dataset

## Enjoy! 🚀

Your phishing detection system is now ready to use!

For detailed information, see the full documentation files.

---

**Need help?** Check the documentation files or review the code comments.

**Have feedback?** Refer to DEVELOPMENT.md for enhancement ideas.

**Ready to deploy?** Check SETUP.md for production deployment steps.
