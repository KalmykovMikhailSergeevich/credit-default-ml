import joblib
import numpy as np

def load_model():
    return joblib.load("models/model.joblib")

def predict(model, features: list):
    features = np.array(features).reshape(1, -1)
    prob = model.predict_proba(features)[0][1]
    pred = int(prob > 0.5)
    return pred, prob