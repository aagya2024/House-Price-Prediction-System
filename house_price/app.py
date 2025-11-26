import streamlit as st
import joblib
import numpy as np

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS styling
st.markdown("""
    <style>
        .stApp {
            background-color: #f6f9fc;
            font-family: 'Segoe UI', sans-serif;
        }
        .title {
            text-align: center;
            font-size: 2.2rem;
            color: #2c3e50;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            font-size: 1.1rem;
            color: #5a5a5a;
            margin-bottom: 1.5rem;
        }
        .footer {
            text-align: center;
            color: #888;
            font-size: 0.9rem;
            margin-top: 2rem;
        }
        .stNumberInput label {
            font-weight: 600 !important;
            color: #333 !important;
        }
        .stButton>button {
            background-color: #2c3e50 !important;
            color: white !important;
            border-radius: 10px !important;
            padding: 0.6em 1.5em !important;
            font-size: 1rem !important;
            transition: 0.3s;
        }
        .stButton>button:hover {
            background-color: #1abc9c !important;
            color: #fff !important;
            transform: scale(1.03);
        }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.markdown("<div class='title'>🏡 House Price Prediction App</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Estimate your house price using machine learning</div>", unsafe_allow_html=True)

st.divider()

# Load model
model = joblib.load("model.pkl")

# Input fields in columns
col1, col2 = st.columns(2)

with col1:
    bedrooms = st.number_input("🛏 Number of Bedrooms", min_value=0, value=2)
    livingarea = st.number_input("📏 Living Area (sq ft)", min_value=0, value=2000)
    condition = st.number_input("🏘 Condition (1-5)", min_value=1, max_value=5, value=3)

with col2:
    bathrooms = st.number_input("🚿 Number of Bathrooms", min_value=0, value=2)
    Numberofschools = st.number_input("🏫 Schools Nearby", min_value=0, value=1)

st.divider()

# Predict button
X = [[bedrooms, bathrooms, livingarea, condition, Numberofschools]]

if st.button("🔮 Predict Price"):
    X_array = np.array(X)
    prediction = model.predict(X_array)[0]
    st.balloons()

    st.success(f"🏠 **Estimated Price:** ₹ {prediction:,.2f}")
    st.caption("Based on your input features above.")
else:
    st.info("Enter details and click **Predict Price** to get your house value.")

# Footer
st.markdown("<div class='footer'>Made with ❤️ using Streamlit & Machine Learning</div>", unsafe_allow_html=True)
