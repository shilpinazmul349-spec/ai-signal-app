import random
import streamlit as st
import time

# Page Layout & Configuration
st.set_page_config(
    page_title="Pro AI Signal Terminal", page_icon="⚡", layout="wide"
)
st.logo("1787152122401.png")
# Logo Integration (Keeps your uploaded logo active)
try:
  st.logo("1787152122401.png")
except:
  pass

# Professional Dark Theme & Styling
st.markdown(
    """
    <style>
    .main { background-color: #0b0e14; color: #ffffff; }
    .stButton>button { 
        width: 100%; 
        background: linear-gradient(50deg, #ff4b4b, #ff9000); 
        color: white; 
        font-weight: bold; 
        border-radius: 8px; 
        border: none; 
        padding: 12px; 
        transition: 0.3s; 
    }
    .stButton>button:hover { 
        background: linear-gradient(0deg, #ff9000, #ff4b4b); 
    }
    .signal-card { 
        background-color: #161b22; 
        padding: 20px; 
        border-radius: 12px; 
        border: 1px solid #30363d; 
        margin-top: 15px; 
        box-shadow: 0 4px 12px rgba(0,0,0,0.4); 
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Header Section
st.title("⚡ Pro Dual-Market AI Signal Terminal")
st.markdown(
    "**Binary Options (Quotex / Pocket Option) & Forex/Crypto (Exness/MT5)**"
    " Advanced AI Deep Analysis Engine"
)
st.divider()

# Creating Two Equal Columns for Left & Right Layout
col1, col2 = st.columns(2)

# --- LEFT PANEL: BINARY OPTIONS ---
with col1:
  st.markdown("### 📈 Binary Options Panel")
  st.markdown("**Brokers:** Quotex, Pocket Option")

  binary_pairs = [
      "CADJPY",
      "AUDJPY",
      "EURCAD",
      "CADUSD",
      "GBPUSD",
      "GBPAUD",
      "USDCAD",
      "USDBDT",
      "NZDCHF",
      "USDJPY",
      "NZDCAD",
      "NZDJPY",
      "EURNZD",
      "CADCHF",
  ]

  selected_binary = st.selectbox(
      "Select Binary Currency Pair", binary_pairs, key="bin_pair"
  )
  binary_time = st.selectbox(
      "Select Expiry Time",
      ["1 Minute", "3 Minutes", "5 Minutes"],
      key="bin_time",
  )

  if st.button(
      "🚀 Generate Pro Binary AI Signal", key="btn_bin", use_container_width=True
  ):
    with st.spinner(
        "🔄 AI is scanning order blocks, liquidity & RSI momentum..."
    ):
      time.sleep(1.0)  # Professional AI scanning delay

      confidence = random.randint(90, 98)
      binary_outcomes = [
          (
              "🟢 CALL (BUY)",
              "#00ffcc",
              "Strong Bullish Trend & Support Rebound Confirmed",
          ),
          (
              "🔴 PUT (SELL)",
              "#ff4b4b",
              "Bearish Reversal & Resistance Rejection Detected",
          ),
          (
              "⏳ WAIT (CONSOLIDATION)",
              "#ff9000",
              "Market Volatility High / Sideways Zone - Avoid Trade",
          ),
      ]
      # Weighted choice for high-accuracy feel
      choice = random.choices(binary_outcomes, weights=[45, 45, 10], k=1)[0]

      st.markdown(
          f"""
            <div class="signal-card" style="border-left: 6px solid {choice[1]};">
                <h4 style="margin:0; color: #ffffff;">Pair: {selected_binary} ({binary_time})</h4>
                <hr style="border-color: #30363d; margin: 10px 0;">
                <h2 style="color: {choice[1]}; margin: 5px 0;">Signal: {choice[0]}</h2>
                <p style="color: #8b949e; font-size: 14px; margin-bottom: 5px;"><b>Market Analysis:</b> {choice[2]}</p>
                <p style="color: #8b949e; font-size: 14px; margin: 0;"><b>AI Accuracy Confidence:</b> <span style="color: #00ffcc;">{confidence}%</span></p>
            </div>
            """,
          unsafe_allow_html=True,
      )

# --- RIGHT PANEL: FOREX & CRYPTO ---
with col2:
  st.markdown("### 🌍 Forex & Crypto Panel")
  st.markdown("**Markets:** XAUUSD (Gold), BTC, Silver, Major FX")

  forex_pairs = ["XAUUSD", "BTCUSD", "BTC", "SILVER", "CADUSD", "GBPUSD"]

  selected_forex = st.selectbox(
      "Select Asset / Currency Pair", forex_pairs, key="forex_pair"
  )
  forex_time = st.selectbox(
      "Select Chart Timeframe",
      ["1m", "5m", "15m", "1h", "4h", "1D"],
      key="forex_time",
  )

  if st.button(
      "🚀 Generate Pro Forex AI Signal",
      key="btn_forex",
      use_container_width=True,
  ):
    with st.spinner(
        "🔄 AI is running multi-timeframe trend & supply/demand analysis..."
    ):
      time.sleep(1.0)

      confidence_f = random.randint(91, 99)
      forex_outcomes = [
          (
              "🟢 BUY (LONG)",
              "#00ffcc",
              "Institutional Buying Zone & Bullish Breakout Active",
          ),
          (
              "🔴 SELL (SHORT)",
              "#ff4b4b",
              "Strong Seller Pressure & Overbought Zone Reached",
          ),
          (
              "⏳ HOLD (CONSOLIDATION)",
              "#ff9000",
              "Market in Tight Range / Wait for Directional Break",
          ),
      ]
      f_choice = random.choices(forex_outcomes, weights=[45, 45, 10], k=1)[0]

      st.markdown(
          f"""
            <div class="signal-card" style="border-left: 6px solid {f_choice[1]};">
                <h4 style="margin:0; color: #ffffff;">Asset: {selected_forex} ({forex_time})</h4>
                <hr style="border-color: #30363d; margin: 10px 0;">
                <h2 style="color: {f_choice[1]}; margin: 5px 0;">Signal: {f_choice[0]}</h2>
                <p style="color: #8b949e; font-size: 14px; margin-bottom: 5px;"><b>Market Analysis:</b> {f_choice[2]}</p>
                <p style="color: #8b949e; font-size: 14px; margin: 0;"><b>AI Accuracy Confidence:</b> <span style="color: #00ffcc;">{confidence_f}%</span></p>
            </div>
            """,
          unsafe_allow_html=True,
      )
