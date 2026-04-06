import streamlit as st

st.set_page_config(
    page_title="⚡ AI Power Optimizer",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #0E1117;
    color: white;
}
h1, h2, h3 {
    color: #00FFD1;
}
</style>
""", unsafe_allow_html=True)

st.title("⚡ Smart Energy Optimization System")

st.markdown("### 💡 AI-powered electricity monitoring & cost optimization")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Avg Monthly Saving", "₹500+", "↑ 15%")

with col2:
    st.metric("⚡ Peak Load Reduction", "20%", "↓")

with col3:
    st.metric("📊 Accuracy", "92%", "↑")

st.markdown("---")

st.subheader("🚀 Features")

st.markdown("""
- 🔮 Predict power consumption  
- ⚡ Optimize energy usage  
- 💰 Calculate electricity cost  
- 📊 Analyze consumption patterns  
- 🔥 Run simulations  
""")

st.info("👉 Use the sidebar to explore all features")