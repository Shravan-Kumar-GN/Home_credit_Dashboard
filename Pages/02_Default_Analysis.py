import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Default Analysis",
    page_icon="🎯",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🎯 Target / Default Analysis")
st.markdown("### Analysis of customer default risk")

# KPI Cards
default = (df["TARGET"] == 1).sum()
non_default = (df["TARGET"] == 0).sum()
total = len(df)

default_rate = default / total * 100
non_default_rate = non_default / total * 100

c1, c2, c3, c4 = st.columns(4)

c1.metric("TARGET = 0", f"{non_default:,}")
c2.metric("TARGET = 1", f"{default:,}")
c3.metric("Default Rate", f"{default_rate:.2f}%")
c4.metric("Non-Default Rate", f"{non_default_rate:.2f}%")

st.divider()

# TARGET Count
st.subheader("📊 TARGET Count")

target_count = pd.DataFrame({
    "TARGET": ["Non-Default", "Default"],
    "Customers": [non_default, default]
})

fig = px.bar(
    target_count,
    x="TARGET",
    y="Customers",
    text="Customers",
    title="TARGET Customer Count"
)

st.plotly_chart(fig, use_container_width=True)

# TARGET Percentage
st.subheader("🥧 TARGET Percentage")

fig = px.pie(
    target_count,
    names="TARGET",
    values="Customers",
    hole=0.5,
    title="Default vs Non-Default Percentage"
)

st.plotly_chart(fig, use_container_width=True)

# Group Default Rates
st.subheader("📈 Default Rate by Customer Segments")

c1, c2 = st.columns(2)

with c1:
    gender = (
        df.groupby("CODE_GENDER")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    fig = px.bar(
        gender,
        x="CODE_GENDER",
        y="TARGET",
        text="TARGET",
        title="Default Rate by Gender"
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    income = (
        df.groupby("NAME_INCOME_TYPE")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    fig = px.bar(
        income,
        x="NAME_INCOME_TYPE",
        y="TARGET",
        title="Default Rate by Income Type"
    )

    st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    education = (
        df.groupby("NAME_EDUCATION_TYPE")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    fig = px.bar(
        education,
        x="NAME_EDUCATION_TYPE",
        y="TARGET",
        title="Default Rate by Education"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    contract = (
        df.groupby("NAME_CONTRACT_TYPE")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    fig = px.bar(
        contract,
        x="NAME_CONTRACT_TYPE",
        y="TARGET",
        title="Default Rate by Contract Type"
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_gender = gender.loc[gender["TARGET"].idxmax(), "CODE_GENDER"]
highest_income = income.loc[income["TARGET"].idxmax(), "NAME_INCOME_TYPE"]
highest_education = education.loc[
    education["TARGET"].idxmax(), "NAME_EDUCATION_TYPE"
]
highest_contract = contract.loc[
    contract["TARGET"].idxmax(), "NAME_CONTRACT_TYPE"
]

st.markdown(f"""
- **Overall Default Rate:** {default_rate:.2f}%
- **Non-Default Rate:** {non_default_rate:.2f}%
- **Highest Risk Gender:** {highest_gender}
- **Highest Risk Income Type:** {highest_income}
- **Highest Risk Education Level:** {highest_education}
- **Highest Risk Contract Type:** {highest_contract}
""")