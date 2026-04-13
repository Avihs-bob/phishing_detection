import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

print("Loading dataset...")

df = pd.read_csv("clean_phishing_dataset.csv")

X = df["text"]
y = df["label"]

print("Total samples:", len(df))

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000,
    ngram_range=(1,2)
)

print("\nConverting text to TF-IDF vectors...")

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

print("Feature matrix shape (train):", X_train_vec.shape)
print("Feature matrix shape (test):", X_test_vec.shape)


from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("\nTraining Logistic Regression model...")

model = LogisticRegression(max_iter=200)

model.fit(X_train_vec, y_train)

print("Model training complete!")

# Make predictions
y_pred = model.predict(X_test_vec)

# Evaluate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

import pickle

print("\nSaving model and vectorizer...")

with open("phishing_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model and vectorizer saved successfully!")