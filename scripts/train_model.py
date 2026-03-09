import pandas as pd
import sqlite3
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

def train_model():
    # 1. Fetch data from SQL
    conn = sqlite3.connect('data/loan_database.db')
    df = pd.read_sql_query("SELECT * FROM loans", conn)
    conn.close()
    print("📦 Data fetched from SQL Database.")

    # 2. Preprocessing
    # Drop the ID column (it doesn't help with prediction)
    if 'Loan_ID' in df.columns:
        df = df.drop('Loan_ID', axis=1)

    # Handle Missing Values
    # Numerical: Fill with Mean or Mode
    df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].mean())
    df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].mode()[0])
    df['Credit_History'] = df['Credit_History'].fillna(df['Credit_History'].mode()[0])

    # Categorical: Fill with Mode (the most frequent value)
    cat_cols = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']
    for col in cat_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    # 3. Encoding Categorical Data
    # We save the encoders in a dictionary to use them later in the API
    encoders = {}
    for col in cat_cols + ['Loan_Status']:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le
    
    print("🛠️ Preprocessing and Encoding complete.")

    # 4. Split Data (Features vs Target)
    X = df.drop('Loan_Status', axis=1) # Features (Income, Credit, etc)
    y = df['Loan_Status']              # Target (Approved or Not)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 5. Train the Model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = model.score(X_test, y_test)
    print(f"✅ Model trained! Accuracy: {accuracy:.2f}")

    # 6. Save the Model and Encoders to the 'models' folder
    joblib.dump(model, 'models/loan_model.pkl')
    joblib.dump(encoders, 'models/encoders.pkl')
    print("💾 Model and Encoders saved to the 'models/' folder.")

if __name__ == "__main__":
    train_model()