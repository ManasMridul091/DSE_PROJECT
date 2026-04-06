import streamlit as st
st.set_page_config(layout="wide")
st.title("📊 Energy Analytics Dashboard")

col1, col2 = st.columns(2)

with col1:
    st.image("outputs/graphs/hourly.png", caption="Hourly Usage")

with col2:
    st.image("outputs/graphs/daily.png", caption="Daily Usage")

st.image("outputs/graphs/peak.png", caption="Peak Analysis")

st.markdown("""
### 📌 Insights:
- Peak usage occurs in evening hours  
- Weekend consumption is slightly higher  
- Load spikes indicate heavy appliance usage  
""")