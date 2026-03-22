import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os

texts=[
        "Win money now",
        "Limited offer just for you",
        "Hello How are you",
        "Let's meet tomorrow",
        "Free gift card",
        "Call me later"
    ]
labels=[1,1,0,0,1,0]

vectorizer=CountVectorizer()
X=vectorizer.fit_transform(texts)

model= MultinomialNB()
model.fit(X,labels)

os.makedirs("model",exist_ok=True)
MODEL_PATH=os.path.join("model","model.pkl")

with open(MODEL_PATH,"wb")as f:
    pickle.dump((model,vectorizer),f)

print(f"Model saved successfully at {MODEL_PATH}")