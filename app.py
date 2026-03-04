import streamlit as st
import pandas as pd
from func import logic

st.title("Risk Management Indicator Tool")

click = st.button("Click Me")

if(click):
    logic("1.csv")
