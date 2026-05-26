# Customer Churn Prediction

Machine Learning project for predicting customer churn in a telecom company.

## Project Overview

This application predicts the probability of customer churn based on demographic and behavioral data.

The project includes:
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Machine Learning model training
- Streamlit web application for real-time predictions

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## Model Features

The model uses customer information such as:
- Contract type
- Internet service
- Monthly charges
- Tenure
- Payment method
- Additional services

## Application Preview

![App Screenshot](screenshots/app_preview.jpg)

## How to Run

Clone the repository:

```bash
git clone https://github.com/amelialiszka/customer-churn-prediction.git
cd customer-churn-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

## Results

The model predicts customer churn probability and classifies customers as:
- High Risk
- Low Risk

## Future Improvements

- Model optimization
- Better feature engineering
- Cloud deployment
- SHAP explainability
