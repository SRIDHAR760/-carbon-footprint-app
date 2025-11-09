
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Carbon Footprint Estimator", page_icon="🌍", layout="wide")

# Title and description
st.title("🌍 Dynamic Carbon Footprint Estimator")
st.markdown("Track and reduce your carbon emissions in real-time")

# Sidebar for user input
st.sidebar.header("📊 Log Your Daily Activities")

# Activity logging
category = st.sidebar.selectbox("Category", ["transportation", "food", "energy", "shopping"])
subcategory = st.sidebar.text_input("Activity", "car_gasoline")
value = st.sidebar.number_input("Value", min_value=0.0, value=1.0)
unit = st.sidebar.text_input("Unit", "km")

if st.sidebar.button("Add Activity"):
    st.success(f"Added {value} {unit} of {subcategory}")

# Main dashboard
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Your Carbon Footprint")
    
    # Sample data for demo
    categories = ['Transport', 'Food', 'Energy', 'Shopping']
    emissions = [8.5, 6.2, 12.1, 4.0]
    
    fig, ax = plt.subplots()
    ax.bar(categories, emissions, color=['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4'])
    ax.set_ylabel('kg CO₂e')
    plt.xticks(rotation=45)
    st.pyplot(fig)

with col2:
    st.subheader("💡 Personalized Suggestions")
    suggestions = [
        "Switch to public transport 2 days/week",
        "Replace beef with chicken 1 meal/week",
        "Use LED bulbs and unplug devices"
    ]
    
    for i, suggestion in enumerate(suggestions, 1):
        st.write(f"{i}. {suggestion}")

# Progress section
st.subheader("🎯 Progress Towards Goals")
current = 9.1  # tonnes/year
target = 2.0   # tonnes/year

progress = max(0, min(100, (target/current)*100))
st.progress(int(progress))
st.write(f"Current: {current} tonnes/year | Target: {target} tonnes/year")

st.success("🚀 Your carbon footprint dashboard is live!")
