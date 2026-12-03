import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

LOGISTIC_MODEL_PATH = BASE_DIR / "models"/ "logistic" /"logistic_model.pkl"
LOGISTIC_SCALER_PATH = BASE_DIR / "models" / "logistic" / "logistic_scaler.pkl"

SVM_MODEL = BASE_DIR / 'models' /'svm' / 'svm_model.pkl'
SVM_SCALER = BASE_DIR / 'models' /'svm' / 'svm_scaler.pkl'


def read_logistic():
    model = joblib.load(LOGISTIC_MODEL_PATH)
    scaler = joblib.load(LOGISTIC_SCALER_PATH)
    
    return model, scaler

def read_svm():
    model = joblib.load(SVM_MODEL)
    scaler = joblib.load(SVM_SCALER)
    
    return model, scaler
