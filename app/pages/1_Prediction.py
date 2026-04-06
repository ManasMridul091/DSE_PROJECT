import streamlit as st
import joblib
st.set_page_config(layout="wide")
model = joblib.load("outputs/models/power_model.pkl")

st.title("🔮 Power Prediction")

col1, col2 = st.columns(2)

with col1:
    hour = st.slider("⏰ Hour", 0, 23)
    day = st.slider("📅 Day (0=Mon)", 0, 6)

with col2:
    appliance_load = st.slider("🔌 Extra Appliance Load (kW)", 0.0, 3.0)

is_weekend = 1 if day >= 5 else 0
is_peak = 1 if 18 <= hour <= 22 else 0

if st.button("🚀 Predict"):

    base = model.predict([[hour, day, is_weekend, is_peak]])[0]
    total = base + appliance_load

    col1, col2 = st.columns(2)

    col1.metric("⚡ Base Load", f"{round(base,2)} kW")
    col2.metric("🔌 Total Load", f"{round(total,2)} kW")

    if total > 3:
        st.warning("⚠️ High consumption expected!")
    else:
        st.success("✅ Normal usage")