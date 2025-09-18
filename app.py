import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/house_price_model.joblib")

st.title("🏠 USA Housing Price Predictor")

st.write("Enter home details to predict the price.")

# Inputs
bedrooms = st.number_input("Bedrooms", 1, 10, 3)
bathrooms = st.number_input("Bathrooms", 1, 10, 2)
sqft_living = st.number_input("Sqft Living", 500, 10000, 1500)
sqft_lot = st.number_input("Sqft Lot", 500, 50000, 2000)
floors = st.number_input("Floors", 1, 3, 1)
waterfront = st.selectbox("Waterfront", [0, 1])
view = st.selectbox("View", [0, 1, 2, 3, 4])
condition = st.selectbox("Condition", [1, 2, 3, 4, 5])
sqft_above = st.number_input("Sqft Above", 500, 10000, 1200)
sqft_basement = st.number_input("Sqft Basement", 0, 5000, 300)
yr_built = st.number_input("Year Built", 1900, 2025, 2000)
yr_renovated = st.number_input("Year Renovated", 0, 2025, 0)

# Predict
if st.button("Predict Price"):
    input_data = [[bedrooms,bathrooms,sqft_living,sqft_lot,floors,waterfront,view,condition,sqft_above,sqft_basement,yr_built,yr_renovated]]
    pred = model.predict(input_data)[0]
    st.success(f"Predicted House Price: ${pred:,.2f}")
