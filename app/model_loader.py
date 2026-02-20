import joblib
import os

def load_model():
    # Get project root directory
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Build correct absolute path
    model_path = os.path.join(BASE_DIR, "model", "model.pkl")
    
    model = joblib.load(model_path)
    return model