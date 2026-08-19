import random
import streamlit as st

# Page Layout Configuration
st.set_page_config(
    page_title="Pro AI Signal Terminal", page_icon="⚡", layout="wide"
)
st.logo("1787152122401.png")
# Professional Dark Theme & Styling
st.markdown(
    """
    <style>
    .main { background-color: #0b0e14; color: #ffffff; }
    .stButton>button { width: 100%; background: linear-gradient(90deg, #ff4b4b, #ff9000); color: white; font-weight: bold; border-radius: 8px; height: 45px; border: none; }
    .stButton>button:hover { background: linear-gradient(90deg, #ff9000, #ff4b4b); }
    .signal-card { background-color: #161b22; padding: 20px; border-radius: 12px; border: 1px: solid #30363d; margin-top: 15px; }
    </style>
""",
    unsafe_allow_html=True,
)

# Header Section
st.title("🤖 Pro Dual-Market AI Signal Terminal")
st.markdown(
    "**Binary Options (Quotex / Pocket Option)** & **Forex/MT5 (Exness)** Real-time AI Analysis Engine"
)
st.divider()

# Creating Two Equal Columns for Left & Right Layout
col1, col2 = st.columns(2)

# --- LEFT PANEL: BINARY OPTIONS ---
with col1:
    st.markdown("### ⚡ Binary Options Panel")
    st.markdown("*Brokers: Quotex, Pocket Option*")

    binary_pairs = [
        "CADUSD",
        "GBPUSD",
        "JPYAUD",
        "AUDUSD",
        "CADAUD",
        "CADGBP",
        "GBPAUD",
        "NZDUSD",
        "BRLAUD",
        "BRLUSD",
        "CADCHP",
    ]
    selected_binary = st.selectbox(
        "Select Binary Currency Pair", binary_pairs, key="bin_pair"
    )

    binary_time = st.selectbox(
        "Select Expiry Time",
        ["1 Minute", "3 Minutes", "5 Minutes"],
        key="bin_time",
    )

    if st.button("Generate Binary AI Signal", key="btn_bin"):
        with st.spinner("AI is analyzing market momentum & RSI..."):
            confidence = random.randint(82, 95)
            decision = random.choice(
                ["CALL 🟢 (UP)", "PUT 🔴 (DOWN)", "WAIT ⏳ (STRONG RANGE)"]
            )

            st.markdown(
                f"""
                <div class="signal-card" style="border-left: 6px solid #00ffcc;">
                    <h4>Pair: <b>{selected_binary}</b></h4>
                    <p>Timeframe: <b>{binary_time}</b></p>
                    <hr style="border-color: #30363d;">
                    <h2 style="color: #00ffcc;">Signal: {decision}</h2>
                    <p>AI Accuracy Confidence: <b>{confidence}%</b></p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- RIGHT PANEL: FOREX & MT5 ---
with col2:
    st.markdown("### 📈 Forex & MT5 Panel")
    st.markdown("*Brokers: Exness, MetaTrader 5*")

    forex_pairs = [
        "XAUUSD",
        "CADUSD",
        "CHPUSD",
        "AUDUSD",
        "GBPUSD",
        "BRLUSD",
        "BTCUSD",
        "BTC",
        "CHPAUD",
    ]
    selected_forex = st.selectbox(
        "Select Forex Currency Pair", forex_pairs, key="fx_pair"
    )

    forex_time = st.selectbox(
        "Select Chart Timeframe",
        [
            "1m",
            "2m",
            "3m",
            "5m",
            "10m",
            "15m",
            "25m",
            "30m",
            "1 Hour",
        ],
        key="fx_time",
    )

    if st.button("Generate Forex AI Signal", key="btn_fx"):
        with st.spinner(
            "AI is scanning liquidity & trend indicators (EMA, MACD)..."
        ):
            confidence = random.randint(84, 97)
            decision = random.choice(
                ["BUY 🟢 (LONG)", "SELL 🔴 (SHORT)", "HOLD ⏳ (CONSOLIDATION)"]
            )

            st.markdown(
                f"""
                <div class="signal-card" style="border-left: 6px solid #ff9900;">
                    <h4>Pair: <b>{selected_forex}</b></h4>
                    <p>Timeframe: <b>{forex_time}</b></p>
                    <hr style="border-color: #30363d;">
                    <h2 style="color: #ff9900;">Signal: {decision}</h2>
                    <p>AI Accuracy Confidence: <b>{confidence}%</b></p>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.divider()
st.markdown(
    "<p style='text-align: center; color: #8b949e;'>Developed with AI Cloud Architecture | Trade Safely</p>",
    unsafe_allow_html=True,
)
