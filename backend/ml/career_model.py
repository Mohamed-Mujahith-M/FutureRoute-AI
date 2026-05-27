import joblib

# Load trained model
model = joblib.load("ml/career_prediction_model.pkl")

def predict_career(resume_text):

    prediction = model.predict([resume_text])

    return prediction[0]