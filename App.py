from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
from datetime import datetime, timedelta
from Utils.predict import PhishingPredictor

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'phishing-detection-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///./DataBase/user.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)

# Initialize database
db = SQLAlchemy(app)

# Initialize predictor
predictor = PhishingPredictor()

# ==================== Database Models ====================
class User(db.Model):
    """User model for authentication."""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)


class AnalysisHistory(db.Model):
    """Store analysis history for each user."""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    input_text = db.Column(db.Text, nullable=False)
    analysis_type = db.Column(db.String(20), nullable=False)  # 'url' or 'email'
    risk_score = db.Column(db.Integer, nullable=False)
    classification = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref=db.backref('analysis_history', lazy=True))


# ==================== Authentication Decorator ====================
def login_required(f):
    """Decorator to require login for routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ==================== Routes ====================

@app.route('/')
def index():
    """Main dashboard page."""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    history = AnalysisHistory.query.filter_by(user_id=session['user_id']).order_by(
        AnalysisHistory.created_at.desc()
    ).limit(10).all()
    
    return render_template('index.html', user=user, history=history)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page."""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username', '')
        password = data.get('password', '')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session.permanent = True
            return jsonify({'success': True, 'message': 'Login successful!'})
        
        return jsonify({'success': False, 'message': 'Invalid username or password'}), 401
    
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page."""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        confirm_password = data.get('confirm_password', '')
        
        # Validation
        if not username or not email or not password:
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
        
        if password != confirm_password:
            return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'success': False, 'message': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'success': False, 'message': 'Email already registered'}), 400
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Registration successful! Please log in.'})
    
    return render_template('register.html')


@app.route('/logout')
def logout():
    """User logout."""
    session.clear()
    return redirect(url_for('login'))


@app.route('/analyze', methods=['POST'])
@login_required
def analyze():
    """Analyze URL or email content."""
    data = request.get_json()
    input_text = data.get('input', '').strip()
    analysis_type = data.get('type', 'url').lower()
    
    if not input_text:
        return jsonify({'success': False, 'message': 'Please enter a URL or email content'}), 400
    
    try:
        if analysis_type == 'url':
            analysis = predictor.analyze_url(input_text)
        elif analysis_type == 'email':
            analysis = predictor.analyze_email(input_text)
        else:
            return jsonify({'success': False, 'message': 'Invalid analysis type'}), 400
        
        # Save to history
        history = AnalysisHistory(
            user_id=session['user_id'],
            input_text=input_text[:100],  # Store first 100 chars
            analysis_type=analysis_type,
            risk_score=analysis['prediction']['risk_score'],
            classification=analysis['risk_classification']
        )
        db.session.add(history)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': {
                'risk_score': analysis['prediction']['risk_score'],
                'classification': analysis['risk_classification'],
                'findings': analysis['findings'],
                'probability': analysis['prediction']['probability'],
                'confidence': analysis['prediction']['confidence']
            }
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Analysis error: {str(e)}'}), 500


@app.route('/history')
@login_required
def get_history():
    """Get analysis history for current user."""
    history = AnalysisHistory.query.filter_by(user_id=session['user_id']).order_by(
        AnalysisHistory.created_at.desc()
    ).all()
    
    return jsonify({
        'success': True,
        'data': [
            {
                'id': h.id,
                'input_text': h.input_text,
                'analysis_type': h.analysis_type,
                'risk_score': h.risk_score,
                'classification': h.classification,
                'created_at': h.created_at.strftime('%Y-%m-%d %H:%M:%S')
            }
            for h in history
        ]
    })


@app.route('/clear-history', methods=['POST'])
@login_required
def clear_history():
    """Clear analysis history for current user."""
    AnalysisHistory.query.filter_by(user_id=session['user_id']).delete()
    db.session.commit()
    return jsonify({'success': True, 'message': 'History cleared successfully'})


@app.route('/user-info')
@login_required
def get_user_info():
    """Get current user information."""
    user = User.query.get(session['user_id'])
    return jsonify({
        'success': True,
        'data': {
            'username': user.username,
            'email': user.email,
            'joined': user.created_at.strftime('%Y-%m-%d'),
            'total_analyses': len(user.analysis_history)
        }
    })


@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors."""
    return render_template('login.html'), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({'success': False, 'message': 'Server error occurred'}), 500


# ==================== Database Initialization ====================
def init_db():
    """Initialize database tables."""
    with app.app_context():
        db.create_all()
        print("Database initialized successfully!")


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
