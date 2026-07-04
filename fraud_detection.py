import streamlit as st
import pandas as pd
import joblib

model=joblib.load('fraud_detection_model.pkl')
st.title("Fraud Detection App")
st.markdown("Please enter the transaction details below to predict whether it is fraudulent or not.")
st.divider()
transaction_type=st.selectbox("Transaction Type",['CASH_OUT','PAYMENT','CASH_IN','TRANSFER','DEBIT'])
amount=st.number_input("Amount",min_value=0.0,value=1000.0)
oldbalanceOrg=st.number_input("Old balance (Sender)",min_value=0.0,value=1000.0)
newBalanceOrig=st.number_input("New balance (Sender)",min_value=0.0,value=1000.0)
oldbalanceDest=st.number_input("Old balance (Receiver)",min_value=0.0,value=0.0)
newbalanceDest=st.number_input("New balance (Receiver)",min_value=0.0,value=0.0)

if st.button("Predict"):
    input_data=pd.DataFrame([{
        'type':transaction_type,
        'amount':amount,
        'oldbalanceOrg':oldbalanceOrg,
        'newbalanceOrig':newBalanceOrig, 
        'oldbalanceDest':oldbalanceDest,
        'newbalanceDest':newbalanceDest,
        'balanceDiffOrig':newBalanceOrig - oldbalanceOrg,
        'balanceDiffDest':newbalanceDest - oldbalanceDest
    }])
    
    prediction=model.predict(input_data)[0]
    st.subheader(f"Prediction: {int(prediction)}")
    if prediction==1:
        st.error("The transaction is predicted to be fraudulent.")
    else:
        st.success("The transaction is predicted to be legitimate.")