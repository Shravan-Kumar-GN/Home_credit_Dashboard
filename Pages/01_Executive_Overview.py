import streamlit as st
import pandas as pd
import plotly.express as px

from utils import load_data, clean_data


# -----------------------------
# Page Setup
# -----------------------------

st.set_page_config(
    page_title="Executive Overview",
    layout="wide"
)

st.title("Executive Overview")
st.caption("Overall view of loan applications and credit risk")


# -----------------------------
# Load Data
# -----------------------------

df = load_data("application_train.csv")
df = clean_data(df)


# -----------------------------
# KPI Calculations
# -----------------------------

total_applications = len(df)

default_customers = df["TARGET"].sum()

non_default_customers = (
    total_applications - default_customers
)

default_rate = (
    default_customers / total_applications * 100
)

total_credit = df["AMT_CREDIT"].sum()

average_credit = df["AMT_CREDIT"].mean()

average_income = df["AMT_INCOME_TOTAL"].mean()

average_annuity = df["AMT_ANNUITY"].mean()


# -----------------------------
# KPI Cards
# -----------------------------

row1 = st.columns(4)

row1[0].metric(
    "Total Applications",
    f"{total_applications:,}"
)

row1[1].metric(
    "Total Default Customers",
    f"{default_customers:,}"
)

row1[2].metric(
    "Total Non-Default Customers",
    f"{non_default_customers:,}"
)

row1[3].metric(
    "Default Rate",
    f"{default_rate:.2f}%"
)


row2 = st.columns(4)

row2[0].metric(
    "Total Credit Amount",
    f"{total_credit:,.0f}"
)

row2[1].metric(
    "Average Credit Amount",
    f"{average_credit:,.0f}"
)

row2[2].metric(
    "Average Income",
    f"{average_income:,.0f}"
)

row2[3].metric(
    "Average Annuity",
    f"{average_annuity:,.0f}"
)


st.divider()


# -----------------------------
# 1. Default vs Non-Default
# -----------------------------

st.subheader("Default vs Non-Default Customers")

default_df = pd.DataFrame({
    "Status": [
        "Default",
        "Non-Default"
    ],
    "Customers": [
        default_customers,
        non_default_customers
    ]
})

fig = px.bar(
    default_df,
    x="Status",
    y="Customers",
    title="Default vs Non-Default Customers"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# 2. Applications by Gender
# -----------------------------

st.subheader("Applications by Gender")

gender_df = (
    df["CODE_GENDER"]
    .value_counts()
    .reset_index()
)

gender_df.columns = [
    "Gender",
    "Applications"
]

fig = px.bar(
    gender_df,
    x="Gender",
    y="Applications",
    title="Applications by Gender"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# 3. Applications by Contract
# -----------------------------

st.subheader("Applications by Contract Type")

contract_df = (
    df["NAME_CONTRACT_TYPE"]
    .value_counts()
    .reset_index()
)

contract_df.columns = [
    "Contract Type",
    "Applications"
]

fig = px.bar(
    contract_df,
    x="Contract Type",
    y="Applications",
    title="Applications by Contract Type"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# 4. Applications by Income Type
# -----------------------------

st.subheader("Applications by Income Type")

income_df = (
    df["NAME_INCOME_TYPE"]
    .value_counts()
    .reset_index()
)

income_df.columns = [
    "Income Type",
    "Applications"
]

fig = px.bar(
    income_df,
    x="Income Type",
    y="Applications",
    title="Applications by Income Type"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# 5. Credit Amount Distribution
# -----------------------------

st.subheader("Credit Amount Distribution")

fig = px.histogram(
    df,
    x="AMT_CREDIT",
    nbins=50,
    title="Credit Amount Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# 6. Overall Applicant Summary
# -----------------------------

st.subheader("Overall Applicant Summary")

summary_df = pd.DataFrame({
    "Metric": [
        "Applications",
        "Default Customers",
        "Non-Default Customers"
    ],
    "Count": [
        total_applications,
        default_customers,
        non_default_customers
    ]
})

fig = px.bar(
    summary_df,
    x="Metric",
    y="Count",
    title="Overall Applicant Summary"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# Insights
# -----------------------------

st.divider()

st.subheader("Key Insights")

most_common_income = (
    df["NAME_INCOME_TYPE"]
    .mode()[0]
)

most_common_education = (
    df["NAME_EDUCATION_TYPE"]
    .mode()[0]
)

income_risk = (
    df.groupby("NAME_INCOME_TYPE")["TARGET"]
    .mean()
    .sort_values(ascending=False)
)

highest_risk_income = income_risk.index[0]

highest_risk_rate = (
    income_risk.iloc[0] * 100
)

st.markdown(
    f"""
- **Overall Default Rate:** {default_rate:.2f}%
- **Average Customer Income:** {average_income:,.0f}
- **Average Loan Amount:** {average_credit:,.0f}
- **Most Common Income Type:** {most_common_income}
- **Most Common Education Level:** {most_common_education}
- **Highest Risk Customer Segment:** {highest_risk_income} 
  ({highest_risk_rate:.2f}% default rate)
"""
)