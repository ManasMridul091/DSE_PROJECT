import streamlit as st
import joblib
from src.optimization import suggest_optimization, calculate_cost
st.set_page_config(layout="wide")
model = joblib.load("outputs/models/power_model.pkl")

st.title("⚡ Smart Optimization")

col1, col2 = st.columns(2)

with col1:
    hour = st.slider("⏰ Hour", 0, 23)
    day = st.slider("📅 Day", 0, 6)

with col2:
    ac = st.slider("❄️ AC Usage (kW)", 0.0, 2.0)
    washing = st.slider("🧺 Washing Machine (kW)", 0.0, 1.5)
    other = st.slider("🔌 Other Appliances", 0.0, 2.0)

extra_load = ac + washing + other

is_weekend = 1 if day >= 5 else 0
is_peak = 1 if 18 <= hour <= 22 else 0

if st.button("⚡ Optimize"):

    base = model.predict([[hour, day, is_weekend, is_peak]])[0]
    total = base + extra_load

    cost = calculate_cost(total, hour)
    suggestion = suggest_optimization(hour, total)

    col1, col2 = st.columns(2)

    col1.metric("⚡ Total Load", f"{round(total,2)} kW")
    col2.metric("💰 Cost", f"₹ {cost}")

    st.markdown("### 💡 Recommendation")
    st.info(suggestion)