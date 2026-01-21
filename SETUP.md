# Phishing Detection System - Configuration and Setup

This file contains important setup information for the Phishing Detection System.

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Initialize the Database

Run the Flask app to automatically create the database tables:

```bash
python App.py
```

This will create:
- `DataBase/user.db` - User authentication database
- Necessary tables for users and analysis history

### 3. Train the Model (Optional)

If you have a phishing dataset in `DataSet/phishing_data.csv`, train the model:

```bash
python train_model.py
```

The model will be saved to:
- `model/phishing_model.pkl` - Trained classifier
- `model/vectorizer.pkl` - Feature scaler

### 4. Run the Application

```bash
python App.py
```

The application will be available at: `http://localhost:5000`

## Usage

### Login/Register
1. Navigate to the application
2. Create a new account or login with existing credentials

### Analyze a URL
1. Click on the URL tab
2. Enter a URL in the text field
3. Click "Analyze" or press Ctrl+Enter
4. Review the risk assessment and findings

### Analyze Email Content
1. Click on the Email tab
2. Paste email content in the text field
3. Click "Analyze"
4. Review the analysis results

### View Analysis History
- Your analysis history is displayed in the dashboard
- Clear history by clicking the "Clear History" button

## API Endpoints

- `GET /` - Main dashboard (requires login)
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout
- `POST /analyze` - Perform analysis (requires login)
- `GET /history` - Get analysis history (requires login)
- `POST /clear-history` - Clear history (requires login)
- `GET /user-info` - Get current user info (requires login)

## File Structure

```
Phishing/
├── App.py                      # Main Flask application
├── train_model.py             # Model training script
├── requirements.txt           # Python packages
├── .env                       # Environment variables
├── SETUP.md                   # This file
├── DataBase/
│   └── user.db                # User database (auto-created)
├── DataSet/
│   └── phishing_data.csv      # Training data
├── model/
│   ├── phishing_model.pkl     # ML model (auto-created)
│   └── vectorizer.pkl         # Scaler (auto-created)
├── Static/
│   ├── style.css              # Styling
│   └── script.js              # JavaScript
└── Templates/
    ├── index.html             # Dashboard
    ├── login.html             # Login page
    ├── register.html          # Registration page
    └── result.html            # Results display
└── Utils/
    ├── __init__.py            # Package init
    ├── feature_extraction.py   # Feature extraction
    └── predict.py             # Prediction logic
```

## Troubleshooting

### Port Already in Use
If port 5000 is in use, modify the port in App.py:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database Issues
Delete `DataBase/user.db` and restart the app to reset the database.

### Model Not Loading
If the model doesn't load, the app will use rule-based predictions instead. Train a new model using `train_model.py`.

### Import Errors
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt --upgrade
```

## Performance Notes

- Feature extraction: ~50-100ms per URL/email
- Database queries: ~10-50ms
- Total analysis time: ~100-200ms

## Security Considerations

1. Change the `SECRET_KEY` in production
2. Use HTTPS in production
3. Implement rate limiting for the API
4. Use environment variables for sensitive data
5. Regularly update dependencies

## Support

For issues or questions, refer to the README.md file or check the code comments.
