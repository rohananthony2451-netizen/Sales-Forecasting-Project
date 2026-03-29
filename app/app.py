import streamlit as st
import pandas as pd
from xgboost import XGBRegressor
import pickle

st.title("Sales Forecasting App")

store = st.number_input("Enter Store ID")
date = st.date_input("Select Date")

st.write("Prediction coming soon...")