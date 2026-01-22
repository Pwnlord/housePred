import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load the saved model
model = joblib.load('model/house_price_model.pkl')

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

st.title("🏠 House Price Prediction System")
st.markdown("Enter the house features below to estimate the market Sale Price.")

# Input fields for the 6 selected features
overall_qual = st.slider("Overall Quality (1-10)", 1, 10, 5)
gr_liv_area = st.number_input("Above Grade Living Area (sqft)", 500, 5000, 1500)
garage_cars = st.selectbox("Garage Car Capacity", [0, 1, 2, 3, 4])
full_bath = st.selectbox("Full Bathrooms", [0, 1, 2, 3, 4])
year_built = st.number_input("Year Built", 1800, 2026, 2000)
total_bsmt_sf = st.number_input("Total Basement Area (sqft)", 0, 3000, 1000)

if st.button("Predict Price"):
    # Create a dataframe for the input
    input_data = pd.DataFrame([[overall_qual, gr_liv_area, garage_cars, full_bath, year_built, total_bsmt_sf]], 
                              columns=['OverallQual', 'GrLivArea', 'GarageCars', 'FullBath', 'YearBuilt', 'TotalBsmtSF'])
    
    # Prediction
    prediction = model.predict(input_data)
    
    st.success(f"### Estimated Sale Price: ${prediction[0]:,.2f}")