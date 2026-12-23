import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="P&L & Financial Ratio Analyzer", layout="wide")
st.title("📑 Automated P&L & Financial Ratio Analyzer")

data = {
    "Quarter": list(("Q1 FY26", "Q2 FY26", "Q3 FY26", "Q4 FY26")),
    "Revenue": list((1200000, 1450000, 1680000, 1950000)),
    "COGS": list((480000, 565000, 638000, 721000)),
    "Operating_Expenses": list((420000, 490000, 540000, 610000)),
    "Interest_Tax": list((75000, 95000, 115000, 145000)),
}
df = pd.DataFrame(data)
df["Gross_Profit"] = df["Revenue"] - df["COGS"]
df["EBITDA"] = df["Gross_Profit"] - df["Operating_Expenses"]
df["Net_Profit"] = df["EBITDA"] - df["Interest_Tax"]
df["Gross_Margin_%"] = (df["Gross_Profit"] / df["Revenue"] * 100).round(1)
df["Net_Margin_%"] = (df["Net_Profit"] / df["Revenue"] * 100).round(1)

c1, c2, c3 = st.columns(3)
c1.metric("Annual Revenue", f"₹{df['Revenue'].sum():,.0f}")
c2.metric("Q4 Gross Margin", f"{df['Gross_Margin_%'].iloc[-1]}%")
c3.metric("Q4 Net Profit Margin", f"{df['Net_Margin_%'].iloc[-1]}%")

fig = px.line(df, x="Quarter", y=list(("Gross_Margin_%", "Net_Margin_%")), markers=True, title="Quarterly Margin Expansion (%)")
st.plotly_chart(fig, use_container_width=True)
st.dataframe(df, use_container_width=True)
