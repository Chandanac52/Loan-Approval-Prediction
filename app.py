

import streamlit as st
import pandas as pd
import pickle

with open("loan_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="*",
    layout="centered"
)

st.title("Loan Approval Prediction")

st.write(
    "Enter applicant details to predict "
    "the loan approval result."
)

st.divider()

income = st.number_input(
    "Income",
    min_value=0,
    value=50000,
    step=1000
)

credit_score = st.number_input(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=700,
    step=10
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0,
    value=60000,
    step=1000
)

if st.button("Predict Loan Approval"):

    input_data = pd.DataFrame({
        "Income": [income],
        "Credit_Score": [credit_score],
        "Loan_Amount": [loan_amount]
    })

  
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Loan Approved!")
    else:
        st.error("Loan Not Approved!")

st.divider()

st.caption(
    "Educational demonstration using artificial data. "
    "Not intended for real lending decisions."
)
