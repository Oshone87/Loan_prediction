import streamlit as st
import requests

# 1. Page Configuration
st.set_page_config(page_title="Loan Eligibility Checker", layout="centered")

st.title("🏦 Loan Approval Prediction Portal")
st.markdown("Enter the applicant's details below to check loan eligibility.")

# 2. Create the Form Layout
with st.form("loan_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        married = st.selectbox("Married", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    with col2:
        income = st.number_input("Applicant Income ($)", min_value=0, value=5000)
        co_income = st.number_input("Coapplicant Income ($)", min_value=0, value=0)
        loan_amt = st.number_input("Loan Amount (in thousands)", min_value=0, value=150)
        loan_term = st.number_input("Loan Term (Days)", min_value=0, value=360)
        credit_history = st.selectbox("Credit History", [1.0, 0.0], help="1.0 for Good, 0.0 for Bad")

    # 3. Submit Button
    submitted = st.form_submit_button("Predict Loan Status")

# 4. Handle Logic on Button Click
if submitted:
    # Prepare the data to match the FastAPI 'LoanApplication' schema
    payload = {
        "Gender": gender,
        "Married": married,
        "Dependents": dependents,
        "Education": education,
        "Self_Employed": self_employed,
        "ApplicantIncome": float(income),
        "CoapplicantIncome": float(co_income),
        "LoanAmount": float(loan_amt),
        "Loan_Amount_Term": float(loan_term),
        "Credit_History": float(credit_history),
        "Property_Area": property_area
    }

    try:
        # Send the data to your FastAPI URL
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            status = result['loan_status']
            
            if status == "Approved":
                st.success(f"🎉 Result: {status}!")
                st.balloons()
            else:
                st.error(f"❌ Result: {status}")
        else:
            st.warning("Error: Could not connect to the Prediction API.")
            
    except Exception as e:
        st.error(f"Error: API is not running. Start the FastAPI server first! ({e})")