import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Home Credit Dashboard",
    page_icon="🏦",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🏦 Home Credit Default Risk Dashboard")
st.markdown("### Loan Application & Credit Risk Overview")

# Dataset Overview
st.subheader("📊 Dataset Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Applications", f"{len(df):,}")
c2.metric("Total Features", f"{df.shape[1]:,}")
c3.metric("Default Customers", f"{df['TARGET'].sum():,}")
c4.metric("Default Rate", f"{df['TARGET'].mean() * 100:.2f}%")

# Financial Summary
st.subheader("💰 Financial Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Credit", f"{df['AMT_CREDIT'].sum():,.0f}")
c2.metric("Average Credit", f"{df['AMT_CREDIT'].mean():,.0f}")
c3.metric("Average Income", f"{df['AMT_INCOME_TOTAL'].mean():,.0f}")
c4.metric("Average Annuity", f"{df['AMT_ANNUITY'].mean():,.0f}")

# Default Overview
st.subheader("🎯 Default Overview")

target = df["TARGET"].value_counts().rename(
    {0: "Non-Default", 1: "Default"}
)

fig = px.pie(
    values=target.values,
    names=target.index,
    hole=0.5,
    title="Default vs Non-Default Customers"
)

st.plotly_chart(fig, use_container_width=True)

# Applicant Overview
st.subheader("👥 Applicant Overview")

c1, c2 = st.columns(2)

with c1:
    gender = df["CODE_GENDER"].value_counts().reset_index()
    gender.columns = ["Gender", "Applications"]

    fig = px.bar(
        gender,
        x="Gender",
        y="Applications",
        title="Applications by Gender"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    contract = df["NAME_CONTRACT_TYPE"].value_counts().reset_index()
    contract.columns = ["Contract Type", "Applications"]

    fig = px.bar(
        contract,
        x="Contract Type",
        y="Applications",
        title="Applications by Contract Type"
    )

    st.plotly_chart(fig, use_container_width=True)

# Key Insights
st.subheader("💡 Key Insights")

income = df["NAME_INCOME_TYPE"].mode()[0]
education = df["NAME_EDUCATION_TYPE"].mode()[0]

st.markdown(f"""
- **Default Rate:** {df['TARGET'].mean() * 100:.2f}%
- **Average Income:** {df['AMT_INCOME_TOTAL'].mean():,.0f}
- **Average Credit:** {df['AMT_CREDIT'].mean():,.0f}
- **Most Common Income Type:** {income}
- **Most Common Education:** {education}
""")

st.info("👈 Use the sidebar to explore the detailed analysis pages.")