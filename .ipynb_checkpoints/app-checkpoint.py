import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Customer Churn Intelligence",
    page_icon="📊",
    layout="wide"
)

# ---------------- PREMIUM CSS ----------------
st.markdown("""
<style>

.main {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

.card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    text-align: center;
}

h1, h2, h3 {
    color: #f8fafc;
}

.sidebar .sidebar-content {
    background-color: #020617;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("CustomerChurn.csv")
    df.columns = df.columns.str.strip().str.replace(" ", "_")
    df["Total_Charges"] = pd.to_numeric(df["Total_Charges"], errors="coerce")
    df = df.dropna()
    return df

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Filters")

contract = st.sidebar.multiselect(
    "Contract Type",
    df["Contract"].unique(),
    default=df["Contract"].unique()
)

internet = st.sidebar.multiselect(
    "Internet Service",
    df["Internet_Service"].unique(),
    default=df["Internet_Service"].unique()
)

df = df[(df["Contract"].isin(contract)) &
        (df["Internet_Service"].isin(internet))]

# ---------------- HEADER ----------------
st.title("📊 Customer Churn Intelligence Dashboard")
st.markdown("### 🚀 Advanced analytics to understand customer behavior")

# ---------------- KPI SECTION ----------------
total = len(df)
churn_rate = (df["Churn"] == "Yes").mean() * 100
avg_charge = df["Monthly_Charges"].mean()
avg_tenure = df["Tenure"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"<div class='card'><h3>Total Customers</h3><h1>{total}</h1></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='card'><h3>Churn Rate</h3><h1>{churn_rate:.2f}%</h1></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='card'><h3>Avg Monthly Charge</h3><h1>${avg_charge:.2f}</h1></div>", unsafe_allow_html=True)
col4.markdown(f"<div class='card'><h3>Avg Tenure</h3><h1>{avg_tenure:.1f}</h1></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- CHARTS ----------------

# Churn by Contract
fig1 = px.histogram(
    df, x="Contract", color="Churn",
    barmode="group",
    color_discrete_map={"Yes": "#ef4444", "No": "#22c55e"},
    title="Churn by Contract Type"
)

# Tenure Distribution
fig2 = px.histogram(
    df, x="Tenure", color="Churn",
    color_discrete_map={"Yes": "#ef4444", "No": "#22c55e"},
    title="Customer Tenure Distribution"
)

# Charges vs Tenure
fig3 = px.scatter(
    df, x="Monthly_Charges", y="Tenure",
    color="Churn",
    color_discrete_map={"Yes": "#ef4444", "No": "#22c55e"},
    title="Charges vs Tenure"
)

# Internet Service
fig4 = px.pie(
    df, names="Internet_Service",
    title="Internet Service Distribution",
    hole=0.4
)

col1, col2 = st.columns(2)
col1.plotly_chart(fig1, use_container_width=True)
col2.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)
col3.plotly_chart(fig3, use_container_width=True)
col4.plotly_chart(fig4, use_container_width=True)

# ---------------- INSIGHTS ----------------
st.markdown("## 💡 Key Business Insights")

st.markdown("""
- 🔴 Customers with **month-to-month contracts** have the highest churn  
- 🔴 Customers with **higher monthly charges** are more likely to leave  
- 🔴 **New customers (low tenure)** churn more frequently  
- 🟢 Long-term contracts improve retention significantly  
""")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("Data Analytics Project")