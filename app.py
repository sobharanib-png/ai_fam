import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load trained model
model = pickle.load(open("crop_model.pkl", "rb"))

# Title
st.title("🌱 AI-Based Smart Farming Assistant")
st.write("Get the best crop recommendation based on soil and weather data.")

# Inputs
n = st.number_input("Nitrogen (N)", min_value=0, max_value=150, value=50)
p = st.number_input("Phosphorus (P)", min_value=0, max_value=150, value=50)
k = st.number_input("Potassium (K)", min_value=0, max_value=150, value=50)
temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=60.0)
ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=300.0, value=100.0)

if st.button("Predict Best Crop 🌾"):
    features = np.array([[n, p, k, temperature, humidity, ph, rainfall]])
    prediction = model.predict(features)[0]
    st.success(f"🌾 Recommended Crop: **{prediction.upper()}**")
