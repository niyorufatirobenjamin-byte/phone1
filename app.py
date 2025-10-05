# -*- coding: utf-8 -*-
"""
Created on Sun Oct  5 21:06:21 2025

@author: Benjamin
"""

# app.py

import streamlit as st
import pandas as pd
import pickle
import os

# ✅ First Streamlit command
st.set_page_config(page_title="Phone Price Predictor", page_icon="📱", layout="centered")

st.title("📱 Phone Price Prediction App")
st.write("Enter phone specifications to predict the price.")

# Load model
@st.cache_resource
def load_model():
    model_file = "phone_sales_data.sav"
    if os.path.exists(model_file):
        with open(model_file, "rb") as f:
            return pickle.load(f)
    return None

model = load_model()

if model is None:
    st.error("❌ Model file not found. Please upload `phone_sales_data.sav`.")
    st.stop()

# Inputs
screen_size = st.number_input("Screen Size (inches)", 4.5, 7.5, 6.2)
ram = st.number_input("RAM (GB)", 1, 16, 4)
storage = st.number_input("Storage (GB)", 8, 512, 64)
battery = st.number_input("Battery Capacity (mAh)", 1000, 6000, 4000)
camera = st.number_input("Camera Quality (MP)", 2, 200, 48)

if st.button("🔮 Predict Price"):
    input_data = pd.DataFrame([{
        'Screen Size (inches)': float(screen_size),
        'RAM (GB)': int(ram),
        'Storage (GB)': int(storage),
        'Battery Capacity (mAh)': int(battery),
        'Camera Quality (MP)': int(camera)
    }])
    price = model.predict(input_data)[0]
    st.success(f"💰 Predicted Price: **${price:.2f}**")