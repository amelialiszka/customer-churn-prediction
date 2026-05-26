import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="ChurnPrediction | Retention Analytics",
    page_icon="🔮",
    layout="wide"
)

@st.cache_resource
def load_model():
    return joblib.load('model/churn_model.pkl')

model = load_model()

st.title("🔮 Client churn prediction")
st.markdown("#### *Enterprise-grade Customer Retention Analytics*")
st.caption("Predict customer churn probability based on behavioral and demographic data.")
st.divider()

with st.container():
    st.subheader("📋 Customer Data Input")
    
    col1, col2, col3 = st.columns(3)  
    with col1:
        st.info("**Demographics & Tenure**")
        tenure = st.slider("Tenure (Months)", 0, 72, 12)
        gender = st.selectbox("Gender", ["Male", "Female"])
        SeniorCitizen = st.selectbox("Senior Citizen", ["No", "Yes"])
        Partner = st.selectbox("Has Partner?", ["Yes", "No"])
        Dependents = st.selectbox("Has Dependents?", ["Yes", "No"])

    with col2:
        st.info("**Services Used**")
        InternetService = st.selectbox("Internet Service", ["Fiber optic", "DSL", "No"])
        OnlineSecurity = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
        OnlineBackup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
        DeviceProtection = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])
        TechSupport = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])
        PhoneService = st.selectbox("Phone Service", ["Yes", "No"])

    with col3:
        st.info("**Contract & Billing**")
        Contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
        PaymentMethod = st.selectbox("Payment Method", [
            "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
        ])
        PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])
        MonthlyCharges = st.number_input("Monthly Charges ($)", min_value=0.0, value=65.0)
        TotalCharges = st.number_input("Total Charges ($)", min_value=0.0, value=500.0)

    st.write("")
    run_analysis = st.button("RUN PREDICTION ANALYTICS", use_container_width=True, type="primary")

if run_analysis:
    senior_val = 1 if SeniorCitizen == "Yes" else 0
    
    input_data = {
        'gender': gender, 'SeniorCitizen': senior_val, 'Partner': Partner,
        'Dependents': Dependents, 'tenure': tenure, 'PhoneService': PhoneService,
        'MultipleLines': "No", # Simplified for UI
        'InternetService': InternetService, 'OnlineSecurity': OnlineSecurity,
        'OnlineBackup': OnlineBackup, 'DeviceProtection': DeviceProtection,
        'TechSupport': TechSupport, 'StreamingTV': "No", 'StreamingMovies': "No",
        'Contract': Contract, 'PaperlessBilling': PaperlessBilling,
        'PaymentMethod': PaymentMethod, 'MonthlyCharges': MonthlyCharges,
        'TotalCharges': TotalCharges
    }
    
    df_input = pd.DataFrame([input_data])
    
    try:
        prediction = model.predict(df_input)[0]
        probability = model.predict_proba(df_input)[0][1]

        st.divider()
        
        res_col1, res_col2 = st.columns([1, 2])
        
        with res_col1:
            if prediction == 1:
                st.error("### 🚨 HIGH RISK")
            else:
                st.success("### ✅ LOW RISK")
            st.metric("Churn Probability", f"{probability:.1%}")

        with res_col2:
            st.write("### Retention Insight")
            st.progress(float(probability))
            if probability > 0.6:
                st.warning("Customer is likely to leave. High-priority for retention campaigns.")
            else:
                st.info("Customer loyalty is currently stable.")
                
    except Exception as e:
        st.error(f"Prediction error: {e}")