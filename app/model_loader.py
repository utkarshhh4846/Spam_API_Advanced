import pickle
import os

MODEL_PATH=os.path.join(os.getcwd(),"model","model.pkl")
print("Looking for model at:",MODEL_PATH)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"model.pkl not found at {MODEL_PATH}")

with open(MODEL_PATH,"rb")as f:
    model, vectorizer=pickle.load(f)

print("Model loaded successfully!")