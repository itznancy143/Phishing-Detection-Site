"""
Script to train the phishing detection model.
This script loads data, extracts features, trains the model, and saves it.
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import joblib
from Utils.feature_extraction import FeatureExtractor


def load_data(csv_path='DataSet/phishing_data.csv'):
    """Load phishing dataset from CSV."""
    try:
        df = pd.read_csv(csv_path)
        print(f"Dataset loaded: {len(df)} samples")
        print(f"Columns: {df.columns.tolist()}")
        return df
    except FileNotFoundError:
        print(f"Error: {csv_path} not found!")
        return None


def prepare_features(df):
    """Extract features from URLs in the dataset."""
    feature_extractor = FeatureExtractor()
    
    print("Extracting features from URLs...")
    features_list = []
    
    for idx, row in df.iterrows():
        if idx % 100 == 0:
            print(f"Processing {idx}/{len(df)}...")
        
        url = row.get('url', row.get('URL', ''))
        if pd.isna(url):
            continue
        
        features = feature_extractor.extract_url_features(str(url))
        features_list.append(features)
    
    features_df = pd.DataFrame(features_list)
    print(f"Features extracted: {features_df.shape}")
    
    return features_df


def train_model(X, y):
    """Train the random forest classifier."""
    print("\nTraining model...")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}")
    print(f"Class distribution - Train: {np.bincount(y_train)}")
    print(f"Class distribution - Test: {np.bincount(y_test)}")
    
    # Standardize features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='binary', zero_division=0)
    recall = recall_score(y_test, y_pred, average='binary', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='binary', zero_division=0)
    
    print("\n" + "="*50)
    print("MODEL PERFORMANCE")
    print("="*50)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    print("="*50)
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    print(f"\nConfusion Matrix:\n{cm}")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\nTop 10 Important Features:")
    print(feature_importance.head(10).to_string())
    
    return model, scaler


def save_model(model, scaler, model_path='model/phishing_model.pkl', scaler_path='model/vectorizer.pkl'):
    """Save trained model and scaler."""
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    
    print(f"\nModel saved to: {model_path}")
    print(f"Scaler saved to: {scaler_path}")


def main():
    """Main training pipeline."""
    print("="*50)
    print("PHISHING DETECTION MODEL TRAINING")
    print("="*50)
    
    # Load data
    df = load_data()
    if df is None:
        print("Cannot proceed without data!")
        return
    
    # Check for label column
    label_column = None
    for col in ['label', 'class', 'phishing', 'is_phishing', 'y']:
        if col in df.columns:
            label_column = col
            break
    
    if label_column is None:
        print(f"Error: Could not find label column. Available columns: {df.columns.tolist()}")
        return
    
    # Prepare features
    features_df = prepare_features(df)
    if features_df is None or len(features_df) == 0:
        print("Error: No features extracted!")
        return
    
    # Prepare labels
    y = df[label_column].values[:len(features_df)]
    
    # Train model
    model, scaler = train_model(features_df, y)
    
    # Save model
    save_model(model, scaler)
    
    print("\n✅ Training completed successfully!")


if __name__ == '__main__':
    main()
