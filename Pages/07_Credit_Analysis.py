import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Credit Analysis",
    page_icon="💳",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Credit Groups
bins = [0, 100000, 300000, 500000, 700000, 1000000, float("inf")]
labels = [
    "Below 100K", "100K–300K", "300K–500K",
    "500K–700K", "700K–1M", "Above 1M"
]

df["CREDIT_GROUP"] = pd.cut(
    df["AMT_CREDIT"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

st.title("💳 Credit Amount Analysis")
st.caption("Explore requested credit amounts and their relationship with default risk.")

# KPI Cards
c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Credit", f"{df['AMT_CREDIT'].sum():,.0f}")
c2.metric("Average Credit", f"{df['AMT_CREDIT'].mean():,.0f}")
c3.metric("Median Credit", f"{df['AMT_CREDIT'].median():,.0f}")
c4.metric("Maximum Credit", f"{df['AMT_CREDIT'].max():,.0f}")
c5.metric("Minimum Credit", f"{df['AMT_CREDIT'].min():,.0f}")

st.divider()

# Credit Distribution
st.subheader("📊 Credit Amount Distribution")

fig = px.histogram(
    df,
    x="AMT_CREDIT",
    nbins=50,
    title="Credit Amount Distribution",
    labels={
        "AMT_CREDIT": "Credit Amount",
        "count": "Number of Customers"
    }
)

fig.update_layout(
    xaxis_title="Credit Amount",
    yaxis_title="Number of Customers"
)

st.plotly_chart(fig, use_container_width=True)

# Credit by TARGET + Gender
c1, c2 = st.columns(2)

with c1:

    target_data = df.copy()
    target_data["TARGET"] = target_data["TARGET"].map({
        0: "Non-Default",
        1: "Default"
    })

    fig = px.box(
        target_data,
        x="TARGET",
        y="AMT_CREDIT",
        color="TARGET",
        title="Credit Amount by TARGET",
        labels={
            "TARGET": "Default Status",
            "AMT_CREDIT": "Credit Amount"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    gender = (
        df.groupby("CODE_GENDER")["AMT_CREDIT"]
        .mean()
        .reset_index()
    )

    gender["CODE_GENDER"] = gender["CODE_GENDER"].map({
        "M": "Male",
        "F": "Female"
    })

    gender.columns = ["Gender", "Average Credit"]

    fig = px.bar(
        gender,
        x="Gender",
        y="Average Credit",
        color="Gender",
        text="Average Credit",
        title="Average Credit by Gender",
        labels={
            "Gender": "Gender",
            "Average Credit": "Average Credit Amount"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

# Credit by Income Type + Education
c1, c2 = st.columns(2)

with c1:

    income = (
        df.groupby("NAME_INCOME_TYPE")["AMT_CREDIT"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    income.columns = ["Income Type", "Average Credit"]

    fig = px.bar(
        income,
        x="Income Type",
        y="Average Credit",
        color="Income Type",
        text="Average Credit",
        title="Average Credit by Income Type",
        labels={
            "Income Type": "Income Type",
            "Average Credit": "Average Credit Amount"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    education = (
        df.groupby("NAME_EDUCATION_TYPE")["AMT_CREDIT"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    education.columns = ["Education", "Average Credit"]

    fig = px.bar(
        education,
        x="Average Credit",
        y="Education",
        color="Education",
        orientation="h",
        text="Average Credit",
        title="Average Credit by Education",
        labels={
            "Education": "Education Level",
            "Average Credit": "Average Credit Amount"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

# Contract Type
st.subheader("📑 Credit by Contract Type")

contract = (
    df.groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

contract.columns = ["Contract Type", "Average Credit"]

fig = px.bar(
    contract,
    x="Contract Type",
    y="Average Credit",
    color="Contract Type",
    text="Average Credit",
    title="Average Credit by Contract Type",
    labels={
        "Contract Type": "Contract Type",
        "Average Credit": "Average Credit Amount"
    }
)

fig.update_traces(texttemplate="%{text:,.0f}")

st.plotly_chart(fig, use_container_width=True)

# Default Rate by Credit Range
st.subheader("⚠️ Default Rate by Credit Range")

risk = (
    df.groupby("CREDIT_GROUP", observed=True)["TARGET"]
    .mean()
    .mul(100)
    .reset_index()
)

risk.columns = ["Credit Range", "Default Rate"]

fig = px.bar(
    risk,
    x="Credit Range",
    y="Default Rate",
    color="Credit Range",
    text="Default Rate",
    title="Default Rate by Credit Range",
    labels={
        "Credit Range": "Credit Range",
        "Default Rate": "Default Rate (%)"
    }
)

fig.update_traces(texttemplate="%{text:.2f}%")

st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk_range = risk.loc[
    risk["Default Rate"].idxmax(), "Credit Range"
]

highest_credit_gender = gender.loc[
    gender["Average Credit"].idxmax(), "Gender"
]

highest_credit_income = income.loc[
    income["Average Credit"].idxmax(), "Income Type"
]

st.markdown(f"""
- **Average Credit Amount:** {df["AMT_CREDIT"].mean():,.0f}
- **Median Credit Amount:** {df["AMT_CREDIT"].median():,.0f}
- **Highest Risk Credit Range:** {highest_risk_range}
- **Gender with Higher Average Credit:** {highest_credit_gender}
- **Highest Average Credit by Income Type:** {highest_credit_income}
""")