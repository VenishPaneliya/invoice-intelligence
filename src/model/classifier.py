import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv('data/labels.csv')

def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r'\d+', ' ', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df['text_clean'] = df['text'].apply(preprocess_text)

X_train, X_val, y_train, y_val = train_test_split(
    df['text_clean'], df['category'], test_size=0.2, stratify=df['category'], random_state=42
)

vectorizer = TfidfVectorizer(max_features=7000, ngram_range=(1,3), stop_words='english')
X_train_vec = vectorizer.fit_transform(X_train)
X_val_vec = vectorizer.transform(X_val)

model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train_vec, y_train)

def predict_invoice(text):
    text_clean = preprocess_text(text)
    vec = vectorizer.transform([text_clean])
    pred = model.predict(vec)[0]
    prob = np.max(model.predict_proba(vec))
    return pred, float(prob)
