import streamlit as st

st.set_page_config(
    page_title="FinDash Studio | Automated Financial & Business Dashboards",
    page_icon="📈",
    layout="wide"
)

# Hero Section
st.title("📈 FinDash Studio — Automated Finance & Business Dashboards")
st.subheader("Turn messy Excel & CSV files into live, interactive financial decision tools.")
st.write(
    "I combine **Finance domain expertise** with **Python & Streamlit** to build custom, "
    "automated dashboards for D2C brands, startups, agencies, and finance teams."
)

st.divider()

# Live Demos Showcase
st.header("🚀 Try Live Interactive Demos (Select from Left Sidebar)")
c1, c2, c3 = st.columns(3)

with c1:
    st.info("### 1️⃣ D2C Profit & ROAS Tracker")
    st.write("Track daily net profit after GST, COGS, ad spend, and RTO losses with a 'What-If' simulator.")
    st.caption("👈 Open **1 D2C Profit Tracker** in the sidebar")

with c2:
    st.success("### 2️⃣ Startup Cash Flow & Runway")
    st.write("Monitor monthly cash inflow, burn rate, expense breakdown, and runway months automatically.")
    st.caption("👈 Open **2 Cash Flow Runway** in the sidebar")

with c3:
    st.warning("### 3️⃣ P&L & Ratio Analyzer")
    st.write("Upload Trial Balance or P&L data to get instant Gross/Net Margins, Current Ratio, and trends.")
    st.caption("👈 Open **3 PnL Ratio Analyzer** in the sidebar")

st.divider()

# Pricing Packages
st.header("💼 Service Packages")
p1, p2, p3 = st.columns(3)

with p1:
    st.markdown("### Starter Dashboard")
    st.markdown("## ₹5,000 / $65")
    st.write("- Upload CSV/Excel -> Auto KPIs & Charts\n- Up to 4 custom financial metrics\n- 3-day delivery + 1 revision")

with p2:
    st.markdown("### Growth & Unit Economics")
    st.markdown("## ₹9,500 / $120")
    st.write("- Multi-page interactive dashboard\n- What-If scenario simulators\n- Cloud deployment + password protection")

with p3:
    st.markdown("### Custom CFO / Automation Suite")
    st.markdown("## ₹15,000+ / $190+")
    st.write("- Google Sheets / API live sync\n- Automated PDF/Excel report export\n- Dedicated support & custom logic")

st.divider()

# Contact Section
st.header("📩 Request a Custom Dashboard")
st.write("Want a dashboard tailored to your exact business numbers? Reach out directly:")
st.markdown(
    "- **Email:** `harora00222@gmail.com` *(harora00222@gmail.com)*\n"
    "- **WhatsApp / Call:** `+91-8851060620` *(+91-8851060620)*\n"
    "- **Turnaround Time:** 3 to 5 Business Days"
)