# 🎯 INSTALLATION & SETUP CHECKLIST

## Pre-Installation Checklist
- [ ] Python 3.8+ installed
- [ ] pip package manager available
- [ ] At least 100MB disk space
- [ ] Internet connection (for initial setup)

---

## Installation Steps

### ✅ Step 1: Install Python Packages (2-3 minutes)
```bash
pip install -r requirements.txt
```

**What this installs:**
- Flask web framework
- SQLAlchemy for database
- scikit-learn for ML
- All other dependencies

**Expected Output:**
```
Successfully installed Flask Flask-SQLAlchemy scikit-learn pandas...
```

### ✅ Step 2: Run the Application
```bash
python App.py
```

**Expected Output:**
```
* Running on http://0.0.0.0:5000
* Debug mode: on
```

### ✅ Step 3: Access in Browser
```
http://localhost:5000
```

**Expected Result:**
- Login page appears
- Database created: DataBase/user.db
- Ready to register and use!

---

## Post-Installation Checklist

### Application Setup
- [ ] Application runs without errors
- [ ] Browser shows login page
- [ ] Can create new account
- [ ] Can login with new account
- [ ] Dashboard displays correctly

### Feature Testing
- [ ] URL analysis works
- [ ] Email analysis works
- [ ] Results display properly
- [ ] History is saved
- [ ] Clear history works
- [ ] Logout works

---

## Verification Steps

### 1. Python Installation
```bash
python --version
# Should show: Python 3.8.x or higher
```

### 2. Dependencies Installation
```bash
pip list | findstr Flask scikit-learn
# Should show installed packages
```

### 3. Application Start
```bash
python App.py
# Should show running on localhost:5000
```

### 4. Database Creation
Check if file exists:
```bash
ls DataBase/user.db
# Should exist after first run
```

---

## Test URLs for Verification

### Safe URLs (Should show SAFE)
```
https://www.google.com
https://www.github.com
https://www.python.org
```

### Suspicious URLs (Should show SUSPICIOUS)
```
http://example.com
http://verification-service.tk
https://192.168.1.1/login
```

### Dangerous URLs (Should show DANGEROUS)
```
http://192.168.1.1@paypal.tk/verify
http://go0gle.com@phishing.ml/login
http://secure-verify-now.cf/account
```

---

## Test Emails for Verification

### Safe Email (Should show SAFE)
```
Thank you for your recent purchase. Your order has been confirmed.
```

### Suspicious Email (Should show SUSPICIOUS)
```
Dear User, please verify your account by clicking here immediately.
```

### Dangerous Email (Should show DANGEROUS)
```
URGENT: Your account has been compromised! Click here now to verify your identity and password immediately or your account will be suspended!
```

---

## Optional: Train ML Model

### Prerequisites
- Have a CSV file with phishing data
- File should be at: DataSet/phishing_data.csv
- CSV should have columns: url, label (or similar)

### Training Steps
```bash
python train_model.py
```

**Expected Output:**
```
Dataset loaded: XXXX samples
Extracting features from URLs...
Training model...
============================================
MODEL PERFORMANCE
============================================
Accuracy:  0.95XX
Precision: 0.95XX
Recall:    0.95XX
F1-Score:  0.95XX
```

### After Training
- [ ] Model saved to model/phishing_model.pkl
- [ ] Scaler saved to model/vectorizer.pkl
- [ ] App will use trained model for predictions

---

## Troubleshooting Checklist

### Issue: Port 5000 already in use
- [ ] Check for other Flask instances
- [ ] Kill process on port 5000
- [ ] Try different port in App.py

### Issue: ModuleNotFoundError
- [ ] Run: `pip install -r requirements.txt` again
- [ ] Check Python version (need 3.8+)
- [ ] Verify pip is updated: `pip install --upgrade pip`

### Issue: Database error
- [ ] Delete DataBase/user.db
- [ ] Restart application
- [ ] Create new account

### Issue: Slow performance
- [ ] Check disk space (need 100MB+)
- [ ] Check RAM (need 512MB+)
- [ ] Close other applications

### Issue: Login/Register not working
- [ ] Check browser console (F12)
- [ ] Check Flask logs in terminal
- [ ] Try different browser
- [ ] Clear browser cache

---

## Performance Benchmarks

| Operation | Time |
|-----------|------|
| Feature extraction | 50-100ms |
| Prediction | 10-50ms |
| Total analysis | 100-200ms |
| Database query | 10-50ms |
| Page load | <1 second |

---

## Security Settings to Review

### Before Production Deployment
- [ ] Change SECRET_KEY in .env
- [ ] Set FLASK_ENV=production
- [ ] Enable HTTPS
- [ ] Configure proper database path
- [ ] Set up rate limiting
- [ ] Review database backups
- [ ] Test with real data carefully
- [ ] Set up error logging

---

## Backup & Recovery

### Creating Backups
```bash
# Backup user database
Copy DataBase/user.db to safe location

# Backup analysis history
Export data from database as CSV
```

### Recovery
```bash
# Restore database
Copy backed up user.db to DataBase/

# Restart application
python App.py
```

---

## File Permissions (Linux/Mac)

```bash
# Make Python files executable
chmod +x App.py
chmod +x train_model.py

# Set directory permissions
chmod 755 DataBase/
chmod 755 model/
chmod 755 Static/
chmod 755 Templates/
```

---

## Environment Setup

### Windows PowerShell
```powershell
# Create virtual environment
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run
python App.py
```

### Mac/Linux Terminal
```bash
# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python3 App.py
```

---

## Feature Availability Checklist

### Core Features
- [ ] URL analysis
- [ ] Email analysis
- [ ] Risk scoring
- [ ] Classification (SAFE/SUSPICIOUS/DANGEROUS)

### User Features
- [ ] Registration
- [ ] Login/Logout
- [ ] Profile viewing
- [ ] Analysis history
- [ ] History clearing

### Advanced Features
- [ ] ML model predictions
- [ ] Rule-based fallback
- [ ] Real-time analysis
- [ ] Comprehensive findings
- [ ] Actionable recommendations

---

## Final Verification

### All Systems Go?
- [ ] Python installed
- [ ] Dependencies installed
- [ ] App runs successfully
- [ ] Browser access works
- [ ] Account creation works
- [ ] Analysis works
- [ ] History saves
- [ ] No errors in console

### Ready for Use?
- [ ] All tests pass
- [ ] App responds quickly
- [ ] UI looks correct
- [ ] All features work

---

## Success Criteria

✅ Application runs without errors
✅ Login/Register works
✅ URL analysis functional
✅ Email analysis functional
✅ Results display correctly
✅ History tracking works
✅ Dashboard loads quickly
✅ Responsive design works

---

## Next Steps After Setup

1. **Explore the Application**
   - [ ] Create multiple test accounts
   - [ ] Analyze various URLs
   - [ ] Test email analysis
   - [ ] Review recommendations

2. **Customize (Optional)**
   - [ ] Modify feature extraction
   - [ ] Adjust risk thresholds
   - [ ] Train custom model
   - [ ] Customize UI

3. **Deploy (Optional)**
   - [ ] Set up production server
   - [ ] Configure HTTPS
   - [ ] Set up monitoring
   - [ ] Plan backups

---

## Support Resources

- **Installation Help**: See SETUP.md
- **Quick Start**: See QUICKSTART.md
- **API Documentation**: See API_DOCS.md
- **Development Guide**: See DEVELOPMENT.md
- **File Inventory**: See FILES_MANIFEST.md

---

## Final Checklist Summary

- [ ] Phase 1: Installation (5 minutes)
- [ ] Phase 2: Verification (5 minutes)
- [ ] Phase 3: Testing (10 minutes)
- [ ] Phase 4: Customization (Optional)
- [ ] Phase 5: Deployment (Optional)

**Estimated Total Time**: 20-30 minutes for full setup and testing

---

**Status**: Ready for deployment! 🚀

Date: January 21, 2026
Version: 1.0
