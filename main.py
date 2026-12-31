import streamlit as st

st.set_page_config(
    page_title="Deriv Auto Bot",
    page_icon="📈",
    layout="centered"
)

st.title("📈 Deriv Auto Trading Bot")
st.caption("Volatility 100 | Demo Mode")

st.subheader("Account Settings")

capital = st.number_input(
    "Starting Capital ($)",
    min_value=10.0,
    value=100.0
)

stake = st.number_input(
    "Stake per Trade ($)",
    min_value=0.35,
    value=0.50
)

st.subheader("Daily Risk Management")

profit_target = st.number_input(
    "Daily Profit Target ($)",
    value=20.0
)

loss_limit = st.number_input(
    "Daily Maximum Loss ($)",
    value=5.0
)

st.subheader("Trading Settings")

market = st.selectbox(
    "Market",
    ["Volatility 100 Index"]
)

duration = st.selectbox(
    "Trade Duration",
    ["1 Minute"]
)

strategy = st.selectbox(
    "Select Strategy",
    [
        "EMA 20/50 + RSI 14",
        "EMA Crossover",
        "RSI Strategy"
    ]
)

st.subheader("Indicator Settings")

ema_fast = st.number_input(
    "Fast EMA",
    value=20
)

ema_slow = st.number_input(
    "Slow EMA",
    value=50
)

rsi_period = st.number_input(
    "RSI Period",
    value=14
)

st.subheader("Bot Safety")

martingale = st.checkbox(
    "Enable Martingale",
    value=False
)

st.info("Martingale is OFF by default.")

st.subheader("Weekly Strategy")

st.write(
    "Strategy එක සතියකට වරක් මෙතැනින් වෙනස් කළ හැකියි."
)

if st.button("Save Settings", use_container_width=True):
    st.success("Settings saved for this dashboard session.")

st.warning(
    "DEMO FOUNDATION ONLY - API trading is not connected yet."
)
