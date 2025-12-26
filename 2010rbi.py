import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="RBI Market Dashboard",
    layout="centered"
)

# Title
st.title("RBI Monetary Policy & Financial Market Dashboard")
st.subheader("Graph-Based Analysis (Dashboard Project)")

# Sample Data (Illustrative)
data = {
    "Year": ["2019", "2020", "2021", "2022", "2023", "2024"],
    "Repo Rate (%)": [6.25, 4.00, 4.00, 6.50, 6.50, 6.50],
    "10-Year G-Sec Yield (%)": [7.4, 6.0, 6.2, 7.3, 7.2, 7.1],
    "Equity Index": [36000, 38000, 52000, 61000, 65000, 72000]
}

df = pd.DataFrame(data)

# Display Data
st.write("### Data Overview")
st.dataframe(df)

# ---------------- Repo Rate Chart ----------------
st.write("### Repo Rate Trend")
fig1, ax1 = plt.subplots()
ax1.plot(df["Year"], df["Repo Rate (%)"], marker='o')
ax1.set_xlabel("Year")
ax1.set_ylabel("Repo Rate (%)")
ax1.set_title("RBI Repo Rate Movement")
st.pyplot(fig1)

st.info("Repo rate reflects RBI's monetary policy stance.")

# ---------------- G-Sec Yield Chart ----------------
st.write("### 10-Year Government Bond Yield Trend")
fig2, ax2 = plt.subplots()
ax2.plot(df["Year"], df["10-Year G-Sec Yield (%)"], marker='o')
ax2.set_xlabel("Year")
ax2.set_ylabel("Yield (%)")
ax2.set_title("Government Bond Yield Movement")
st.pyplot(fig2)

st.info("Bond yields react quickly to RBI policy signals.")

# ---------------- Equity Market Chart ----------------
st.write("### Equity Market Movement")
fig3, ax3 = plt.subplots()
ax3.plot(df["Year"], df["Equity Index"], marker='o')
ax3.set_xlabel("Year")
ax3.set_ylabel("Index Level")
ax3.set_title("Benchmark Equity Index Trend")
st.pyplot(fig3)

st.info("Equity markets respond to liquidity and interest rate expectations.")

# ---------------- Insights ----------------
st.write("### Key Dashboard Insights")
st.success(
    "• Repo rate directly influences bond yields\n"
    "• Policy transmission is faster in debt markets\n"
    "• Stable monetary policy improves investor confidence"
