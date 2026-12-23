import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="D2C Profit & Unit Economics Dashboard", layout="wide")

st.title("📊 D2C E-Commerce Profit & Cash Flow Tracker")
st.caption("Upload your sales CSV/Excel or explore the live interactive sample data below.")

@st.cache_data
def load_sample_data():
    data = {
        "Date": pd.date_range(start="2026-11-01", periods=15, freq="D"),
        "SKU": list(("Serum 30ml", "Perfume 50ml", "Face Wash", "Serum 30ml", "Perfume 50ml")) * 3,
        "Orders": list((42, 30, 55, 48, 35, 60, 28, 50, 45, 38, 65, 32, 58, 52, 40)),
        "Gross_Revenue": list((33600, 45000, 27500, 38400, 52500, 48000, 42000, 25000, 36000, 57000, 52000, 48000, 29000, 41600, 60000)),
        "COGS": list((10080, 13500, 8250, 11520, 15750, 14400, 12600, 7500, 10800, 17100, 15600, 14400, 8700, 12480, 18000)),
        "Ad_Spend": list((9500, 14000, 8000, 10500, 16000, 13000, 13500, 7500, 10000, 17000, 14500, 15000, 8500, 11500, 18000)),
        "Shipping_RTO": list((3360, 3000, 4400, 3840, 3500, 4800, 2800, 4000, 3600, 3800, 5200, 3200, 4640, 4160, 4000)),
    }
    return pd.DataFrame(data)

st.sidebar.header("⚙️ Controls & Simulator")
uploaded_file = st.sidebar.file_uploader("Upload Sales Data (CSV / Excel)", type=list(("csv", "xlsx")))
gst_rate = st.sidebar.slider("Effective GST % on Revenue", 0, 28, 18)
ad_optimization = st.sidebar.slider("What-If: Reduce Ad Spend by (%)", 0, 30, 0)

if uploaded_file:
    df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
else:
    df = load_sample_data()

df["Adjusted_Ad_Spend"] = df["Ad_Spend"] * (1 - ad_optimization / 100)
df["GST_Amount"] = df["Gross_Revenue"] * (gst_rate / (100 + gst_rate))
df["Net_Revenue"] = df["Gross_Revenue"] - df["GST_Amount"]
df["Net_Profit"] = df["Net_Revenue"] - df["COGS"] - df["Adjusted_Ad_Spend"] - df["Shipping_RTO"]
df["ROAS"] = (df["Gross_Revenue"] / df["Adjusted_Ad_Spend"]).round(2)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Gross Revenue", f"₹{df['Gross_Revenue'].sum():,.0f}")
col2.metric("Net Profit (Post-GST & Ads)", f"₹{df['Net_Profit'].sum():,.0f}", f"{(df['Net_Profit'].sum()/df['Net_Revenue'].sum()*100):.1f}% Margin")
col3.metric("Total Ad Spend", f"₹{df['Adjusted_Ad_Spend'].sum():,.0f}", f"-{ad_optimization}% Simulated" if ad_optimization else None)
col4.metric("Blended ROAS", f"{(df['Gross_Revenue'].sum()/df['Adjusted_Ad_Spend'].sum()):.2f}x")

st.divider()

c1, c2 = st.columns(2)
with c1:
    fig_trend = px.line(df, x="Date", y=list(("Net_Revenue", "Net_Profit")), title="Daily Net Revenue vs. Net Profit", markers=True)
    st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    sku_summary = df.groupby("SKU")[list(("Net_Revenue", "Net_Profit"))].sum().reset_index()
    fig_sku = px.bar(sku_summary, x="SKU", y=list(("Net_Revenue", "Net_Profit")), barmode="group", title="SKU-Wise Profitability")
    st.plotly_chart(fig_sku, use_container_width=True)

st.subheader("📋 Detailed Financial Breakdown")
st.dataframe(df, use_container_width=True)
