import joblib
import os

MODEL_PATH = "models/model.pkl"


def save_model(model, path=MODEL_PATH):
    """
    Save trained model to disk
    """
    if not os.path.exists("models"):
        os.makedirs("models")

    joblib.dump(model, path)
    print(f"✅ Model saved at {path}")


def load_model(path=MODEL_PATH):
    """
    Load model from disk
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Model file not found at: {path}")

    try:
        model = joblib.load(path)
        print("✅ Model loaded successfully")
        return model
    except Exception as e:
        raise RuntimeError(f"❌ Failed to load model: {e}")