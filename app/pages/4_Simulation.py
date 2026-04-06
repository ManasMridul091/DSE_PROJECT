import streamlit as st
import joblib
st.set_page_config(layout="wide")
model = joblib.load("outputs/models/power_model.pkl")

st.title("🔥 Energy Simulation")

hour = st.slider("⏰ Hour", 0, 23)

ac = st.slider("❄️ AC Hours", 0, 5)
washing = st.slider("🧺 Washing Cycles", 0, 3)

is_peak = 1 if 18 <= hour <= 22 else 0

if st.button("Run Simulation"):

    base = model.predict([[hour, 3, 0, is_peak]])[0]

    added = (ac * 0.5) + (washing * 0.3)
    new_power = base + added

    st.metric("⚡ New Consumption", f"{round(new_power,2)} kW")

    if new_power > base:
        st.warning("⚠️ Increased usage → Higher bill")
    else:
        st.success("✅ Efficient usage")