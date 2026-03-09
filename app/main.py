from fastapi import FastAPI
import joblib
import pandas as pd
from pydantic import BaseModel

# 1. Initialize the FastAPI app
app = FastAPI(title="Loan Prediction API")

# 2. Load the 'Brain' we created in Phase 2
# We need both the model and the encoders to transform user input
model = joblib.load('models/loan_model.pkl')
encoders = joblib.load('models/encoders.pkl')

# 3. Define the 'Schema' 
# This tells FastAPI exactly what data to expect from the user
class LoanApplication(BaseModel):
    Gender: str
    Married: str
    Dependents: str
    Education: str
    Self_Employed: str
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float
    Property_Area: str

@app.get("/")
def home():
    return {"message": "Loan Prediction API is running!"}

# 4. The Prediction Endpoint
@app.post("/predict")
def predict_loan_status(data: LoanApplication):
    # Convert the incoming JSON data into a Pandas DataFrame
    input_data = pd.DataFrame([data.dict()])
    
    # We must encode the text inputs just like we did in Phase 2
    # e.g., Convert 'Male' back to 1
    for col, le in encoders.items():
        if col in input_data.columns:
            # We use the encoder we saved earlier
            input_data[col] = le.transform(input_data[col].astype(str))
            
    # Make the prediction
    prediction = model.predict(input_data)
    
    # Convert numerical 1/0 back to 'Approved'/'Rejected'
    status = "Approved" if prediction[0] == 1 else "Rejected"
    
    return {
        "loan_status": status,
        "prediction_code": int(prediction[0])
    }