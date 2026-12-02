
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Page title
st.set_page_config(page_title="House Price Prediction")

st.title("🏠 House Price Prediction")
st.write("Enter house details to estimate its price.")

# User inputs
MedInc = st.number_input("Median Income", min_value=0.0, value=3.0)
HouseAge = st.number_input("House Age", min_value=1.0, value=20.0)
AveRooms = st.number_input("Average Rooms", min_value=1.0, value=5.0)
AveBedrms = st.number_input("Average Bedrooms", min_value=0.0, value=1.0)
Population = st.number_input("Population", min_value=1.0, value=1000.0)
AveOccup = st.number_input("Average Occupancy", min_value=0.1, value=3.0)
Latitude = st.number_input("Latitude", value=34.0)
Longitude = st.number_input("Longitude", value=-118.0)

# Prediction button
if st.button("Predict House Price"):

    input_data = pd.DataFrame([[
        MedInc,
        HouseAge,
        AveRooms,
        AveBedrms,
        Population,
        AveOccup,
        Latitude,
        Longitude
    ]], columns=[
        "MedInc", "HouseAge", "AveRooms",
        "AveBedrms", "Population", "AveOccup",
        "Latitude", "Longitude"
    ])

    prediction = model.predict(input_data)

    price = prediction[0] * 100000

    st.success("Estimated House Price")
    st.subheader("$ " + str(round(price, 2)))
