import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Cash Flow & Runway Tracker", layout="wide")
st.title("💸 Startup Cash Flow & Runway Tracker")

data = {
    "Month": list(("Jul 2026", "Aug 2026", "Sep 2026", "Oct 2026", "Nov 2026", "Dec 2026")),
    "Cash_Inflow": list((450000, 520000, 490000, 610000, 680000, 750000)),
    "Payroll": list((250000, 250000, 280000, 280000, 300000, 300000)),
    "Marketing_Ops": list((180000, 210000, 195000, 220000, 240000, 260000)),
    "Software_Rent": list((70000, 70000, 75000, 75000, 80000, 80000)),
}
df = pd.DataFrame(data)
df["Total_Outflow"] = df["Payroll"] + df["Marketing_Ops"] + df["Software_Rent"]
df["Net_Cash_Flow"] = df["Cash_Inflow"] - df["Total_Outflow"]

cash_in_bank = st.sidebar.number_input("Current Cash in Bank (₹)", value=2500000, step=100000)
avg_burn = abs(df[df["Net_Cash_Flow"] < 0]["Net_Cash_Flow"].mean()) if (df["Net_Cash_Flow"] < 0).any() else 0
runway = f"{(cash_in_bank / avg_burn):.1f} Months" if avg_burn > 0 else "Cash Flow Positive"

c1, c2, c3 = st.columns(3)
c1.metric("Current Bank Balance", f"₹{cash_in_bank:,.0f}")
c2.metric("Latest Month Net Cash Flow", f"₹{df['Net_Cash_Flow'].iloc[-1]:,.0f}")
c3.metric("Estimated Runway", runway)

fig = px.bar(df, x="Month", y=list(("Cash_Inflow", "Total_Outflow")), barmode="group", title="Monthly Cash Inflow vs. Outflow")
st.plotly_chart(fig, use_container_width=True)
st.dataframe(df, use_container_width=True)
