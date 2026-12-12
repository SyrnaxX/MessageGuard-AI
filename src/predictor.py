import joblib
import os
import pandas as pd

from src.preprocessing import clean_text as preprocess_clean_text, extract_url as extract_url_func
from src.feature_extraction import extract_url_features as get_url_features
from src.decision_engine import MessageGuardDecisionEngine

class MessageGuardPredictor:
    def __init__(self, artifacts_dir='artifacts'):
        self.artifacts_dir = os.path.abspath(artifacts_dir)
        self.engine = MessageGuardDecisionEngine(strategy='trust_lr')
        
        # Define Paths
        self.tfidf_path = os.path.join(self.artifacts_dir, 'text_branch', 'tfidf.pkl')
        self.nb_path = os.path.join(self.artifacts_dir, 'text_branch', 'nb_model.pkl')
        self.lr_path = os.path.join(self.artifacts_dir, 'text_branch', 'lr_model.pkl')
        self.rf_url_path = os.path.join(self.artifacts_dir, 'url_branch', 'url_classification_model')
        
        print("Loading Artifacts...")
        self._load_models()
    
    def _load_models(self):
        """Loads all saved models and vectorizers."""
        try:
            self.vectorizer = joblib.load(self.tfidf_path)
            self.nb_model = joblib.load(self.nb_path)
            self.lr_model = joblib.load(self.lr_path)
        except FileNotFoundError as e:
            raise Exception(f"❌ Model file missing: {e}. Please check the 'artifacts' folder structure.")
        except Exception as e:
            raise Exception(f"Failed to load text models: {e}")

        try:
            self.url_model = joblib.load(self.rf_url_path)
            print("All models and vectorizers loaded successfully!")
        except Exception as e:
            self.url_model = None
            print(f"URL model could not be loaded: {e}")

    def analyze_message(self, message_text):
        """
        Main entry point: Takes raw text, runs full pipeline, returns risk assessment.
        Uses EXACT same preprocessing as training.
        """
        # 1. Preprocessing (Using imported functions to ensure consistency)
        cleaned_text = preprocess_clean_text(message_text)
        extracted_url = extract_url_func(message_text)
        
        # Safety Check
        if not cleaned_text or len(cleaned_text.strip()) == 0:
            raise ValueError("Please enter a message containing readable text.")
        
        # 2. Text Branch Prediction
        text_vec = self.vectorizer.transform([cleaned_text])
        
        nb_pred = int(self.nb_model.predict(text_vec)[0])
        lr_pred = int(self.lr_model.predict(text_vec)[0])
        
        # Get probabilities for transparency
        nb_prob = float(self.nb_model.predict_proba(text_vec)[0][1])
        lr_prob = float(self.lr_model.predict_proba(text_vec)[0][1])

        # 3. URL Branch Prediction
        url_pred = None
        url_prob = None
        
        if extracted_url and self.url_model is not None:
            # Get features using the dedicated module
            url_features_dict = get_url_features(extracted_url)
            
            if url_features_dict:
                feature_order = self.url_model.feature_names_in_
                df_features = pd.DataFrame([url_features_dict])[feature_order]
                
                url_pred = int(self.url_model.predict(df_features)[0])
                url_prob = float(self.url_model.predict_proba(df_features)[0][1])
        
        # 4. Decision Engine Integration
        result = self.engine.analyze(
            nb_pred=nb_pred, 
            lr_pred=lr_pred, 
            url_pred=url_pred,
            nb_prob=nb_prob,
            lr_prob=lr_prob,
            url_prob=url_prob,
        )
        
        # Add technical details for transparency
        result['details'] = {
            'input_message': message_text[:50] + "..." if len(message_text) > 50 else message_text,
            'cleaned_text': cleaned_text[:50] + "..." if len(cleaned_text) > 50 else cleaned_text,
            'extracted_url': extracted_url,
            'text_predictions': {'naive_bayes': nb_pred, 'logistic_regression': lr_pred},
            'text_probabilities': {'nb': round(nb_prob, 4), 'lr': round(lr_prob, 4)},
            'url_prediction': url_pred if url_pred is not None else "Not Assessed",
            'url_probability': round(url_prob, 4) if url_prob is not None else None
        }
        
        return result