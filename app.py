import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

# Train model
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
y = np.array([200, 250, 300, 350, 400])

model = LinearRegression()
model.fit(X, y)

# UI
st.title("Sales Prediction App")

day = st.number_input("Enter Day:", min_value=1)

if st.button("Predict"):
    prediction = model.predict([[day]])
    st.success(f"Predicted Sales: {prediction[0]:.2f}")

import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

# Train model
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
y = np.array([200, 250, 300, 350, 400])

model = LinearRegression()
model.fit(X, y)

# UI
st.set_page_config(page_title="Sales Predictor", page_icon="📊")

st.title("📊 Sales Prediction Tool")
st.write("This tool predicts future sales based on previous trends.")

st.divider()

day = st.number_input("Enter number of days:", min_value=1, step=1)

if st.button("Predict Sales"):
    prediction = model.predict([[day]])
    st.success(f"📈 Estimated Sales: {prediction[0]:.2f}")
st.subheader("Enter past sales data")

day1 = st.number_input("Day 1 sales")
day2 = st.number_input("Day 2 sales")
day3 = st.number_input("Day 3 sales")
day4 = st.number_input("Day 4 sales")
day5 = st.number_input("Day 5 sales")

if st.button("Train & Predict"):
    X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
    y = np.array([day1, day2, day3, day4, day5])

    model.fit(X, y)

    future_day = st.number_input("Predict for day:", min_value=6)

    prediction = model.predict([[future_day]])
    st.success(f"Predicted Sales: {prediction[0]:.2f}")