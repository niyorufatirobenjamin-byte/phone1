# -*- coding: utf-8 -*-
"""
Created on Sun Oct  5 21:06:11 2025

@author: Benjamin
"""

# test_model.py

import pickle
import pandas as pd

# Load model
with open("phone_sales_data.sav", "rb") as f:
    model = pickle.load(f)

# Test with a new phone
new_phone = pd.DataFrame([{
    'Screen Size (inches)': 6.2,
    'RAM (GB)': 4,
    'Storage (GB)': 64,
    'Battery Capacity (mAh)': 4000,
    'Camera Quality (MP)': 48
}])

predicted_price = model.predict(new_phone)[0]
print("💰 Predicted Price:", predicted_price)