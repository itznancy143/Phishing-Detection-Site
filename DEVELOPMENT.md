# Phishing Detection System - Development Guide

## Project Overview

This is a full-stack web application for detecting phishing URLs and emails using machine learning and rule-based detection.

## Architecture

### Backend (Flask)
- **App.py**: Main Flask application with routes
- **Utils/feature_extraction.py**: Feature extraction logic
- **Utils/predict.py**: Phishing prediction logic
- **train_model.py**: Model training script

### Database (SQLite)
- User authentication
- Analysis history storage
- All data stored locally

### Frontend (HTML/CSS/JavaScript)
- Responsive dashboard
- Real-time analysis
- User authentication interface
- Analysis history display

## Development Workflow

### 1. Setting Up Development Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the Application

```bash
# First time setup
python App.py

# Subsequent runs (server will be running)
# The app starts at http://localhost:5000
```

### 3. Making Changes

#### Backend Changes
- Modify routes in `App.py`
- Update feature extraction in `Utils/feature_extraction.py`
- Change prediction logic in `Utils/predict.py`
- Restart the server to see changes

#### Frontend Changes
- Modify HTML files in `Templates/`
- Update CSS in `Static/style.css`
- Update JavaScript in `Static/script.js`
- Browser auto-refresh or hard refresh (Ctrl+F5)

#### Model Changes
- Update feature extraction in `feature_extraction.py`
- Modify training script in `train_model.py`
- Run: `python train_model.py`
- Restart Flask app to use new model

## Code Structure

### App.py

**Key Components:**
- Flask app initialization
- Database configuration
- User model
- AnalysisHistory model
- Authentication decorator
- API routes

**Adding a New Route:**
```python
@app.route('/new-endpoint', methods=['GET', 'POST'])
@login_required
def new_endpoint():
    # Your code here
    return jsonify({'success': True})
```

### Utils/feature_extraction.py

**Key Class: FeatureExtractor**
- `extract_url_features(url)`: Extract features from URL
- `extract_email_features(content)`: Extract features from email
- `get_feature_names()`: Get feature column names

**Adding New Features:**
```python
def extract_url_features(self, url):
    features = {}
    # Add new feature
    features['new_feature'] = some_calculation(url)
    return features
```

### Utils/predict.py

**Key Class: PhishingPredictor**
- `load_model()`: Load trained ML model
- `predict_url(url)`: Predict phishing probability for URL
- `predict_email(content)`: Predict phishing probability for email
- `analyze_url(url)`: Comprehensive URL analysis
- `analyze_email(content)`: Comprehensive email analysis

### train_model.py

**Main Steps:**
1. Load data from CSV
2. Extract features
3. Train model
4. Evaluate performance
5. Save model

**Modifying Training:**
```python
# Change model parameters
model = RandomForestClassifier(
    n_estimators=150,  # Increase estimators
    max_depth=20,      # Increase depth
    random_state=42
)
```

## Database Schema

### User Table
```
id (Integer, Primary Key)
username (String, Unique)
email (String, Unique)
password (String, Hashed)
created_at (DateTime)
```

### AnalysisHistory Table
```
id (Integer, Primary Key)
user_id (Integer, Foreign Key)
input_text (Text)
analysis_type (String)
risk_score (Integer)
classification (String)
created_at (DateTime)
```

## Testing

### Manual Testing
1. Create test user account
2. Analyze various URLs and emails
3. Verify classification accuracy
4. Check history storage
5. Test clear history function

### Testing URLs
- Legitimate: https://google.com, https://github.com
- Suspicious: http://example.tk, http://192.168.1.1/login
- Phishing: http://go0gle.com@phishing.tk/

## Debugging

### Enable Flask Debug Mode
Already enabled in App.py when running directly.

### View Logs
- Flask development server logs appear in terminal
- Check browser console (F12) for frontend errors

### Database Debugging
```python
# In Flask shell
from App import db, User, AnalysisHistory
User.query.all()
AnalysisHistory.query.all()
```

## Performance Optimization

### Current Performance
- Feature extraction: ~50-100ms
- Prediction: ~10-50ms
- Total analysis: ~100-200ms

### Optimization Ideas
1. Cache predictions for duplicate inputs
2. Use async processing for model inference
3. Optimize feature extraction algorithms
4. Database indexing for history queries

## Common Issues

### Issue: Port 5000 already in use
**Solution:** Change port in App.py or kill existing process

### Issue: Model not found
**Solution:** Run `python train_model.py` to train a new model

### Issue: Database locked
**Solution:** Close all Flask instances and delete `.db` file

## Contributing Guidelines

1. Test changes locally
2. Follow PEP 8 style guide
3. Add comments for complex code
4. Update documentation
5. Test both URL and email analysis

## Future Enhancements

- [ ] Integration with VirusTotal API
- [ ] Real-time model updates
- [ ] Email provider integration
- [ ] Browser extension
- [ ] Advanced DNS checking
- [ ] Multi-language support
- [ ] Machine learning model improvement
- [ ] Webhook integration

## Resources

- Flask Documentation: https://flask.palletsprojects.com/
- scikit-learn: https://scikit-learn.org/
- SQLAlchemy: https://www.sqlalchemy.org/
- Werkzeug Security: https://werkzeug.palletsprojects.com/
