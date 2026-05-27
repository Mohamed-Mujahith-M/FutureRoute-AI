import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB

from sklearn.pipeline import Pipeline

from sklearn.metrics import accuracy_score

import joblib

# Load dataset
data = pd.read_csv("../dataset/UpdatedResumeDataSet.csv")

# Inputs and outputs
X = data["Resume"]

y = data["Category"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create ML pipeline
model = Pipeline([

    ("tfidf", TfidfVectorizer()),

    ("classifier", MultinomialNB())
])

# Train model
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "career_prediction_model.pkl")

print("Model Saved Successfully")