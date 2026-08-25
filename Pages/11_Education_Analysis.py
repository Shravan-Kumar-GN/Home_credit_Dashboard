import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Education Analysis",
    page_icon="🎓",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🎓 Education & Credit Risk Analysis")
st.caption("Compare income, credit and default risk across education levels.")

# KPI calculations
education_count = df["NAME_EDUCATION_TYPE"].value_counts()

default_rate = (
    df.groupby("NAME_EDUCATION_TYPE")["TARGET"]
    .mean()
    .mul(100)
)

avg_income = (
    df.groupby("NAME_EDUCATION_TYPE")["AMT_INCOME_TOTAL"]
    .mean()
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Most Common Education",
    education_count.idxmax()
)

c2.metric(
    "Highest Income Education",
    avg_income.idxmax()
)

c3.metric(
    "Lowest Default Education",
    default_rate.idxmin()
)

c4.metric(
    "Highest Default Education",
    default_rate.idxmax()
)

st.divider()

# Customers by Education
c1, c2 = st.columns(2)

with c1:

    data = education_count.reset_index()
    data.columns = ["Education", "Customers"]

    fig = px.bar(
        data,
        x="Education",
        y="Customers",
        color="Education",
        text="Customers",
        title="Customers by Education",
        labels={
            "Education": "Education Level",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    data = default_rate.reset_index()
    data.columns = ["Education", "Default Rate"]

    fig = px.bar(
        data,
        x="Education",
        y="Default Rate",
        color="Education",
        text="Default Rate",
        title="Default Rate by Education",
        labels={
            "Education": "Education Level",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%"
    )

    st.plotly_chart(fig, use_container_width=True)

# Income + Credit
c1, c2 = st.columns(2)

with c1:

    income = (
        df.groupby("NAME_EDUCATION_TYPE")["AMT_INCOME_TOTAL"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    income.columns = ["Education", "Average Income"]

    fig = px.bar(
        income,
        x="Average Income",
        y="Education",
        color="Education",
        orientation="h",
        text="Average Income",
        title="Average Income by Education",
        labels={
            "Education": "Education Level",
            "Average Income": "Average Income"
        }
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    credit = (
        df.groupby("NAME_EDUCATION_TYPE")["AMT_CREDIT"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    credit.columns = ["Education", "Average Credit"]

    fig = px.bar(
        credit,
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

    fig.update_traces(
        texttemplate="%{text:,.0f}"
    )

    st.plotly_chart(fig, use_container_width=True)

# Annuity + Credit-to-Income Ratio
c1, c2 = st.columns(2)

with c1:

    annuity = (
        df.groupby("NAME_EDUCATION_TYPE")["AMT_ANNUITY"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    annuity.columns = ["Education", "Average Annuity"]

    fig = px.bar(
        annuity,
        x="Education",
        y="Average Annuity",
        color="Education",
        text="Average Annuity",
        title="Average Annuity by Education",
        labels={
            "Education": "Education Level",
            "Average Annuity": "Average Annuity"
        }
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    df["CREDIT_INCOME_RATIO"] = (
        df["AMT_CREDIT"] /
        df["AMT_INCOME_TOTAL"].replace(0, pd.NA)
    )

    ratio = (
        df.groupby("NAME_EDUCATION_TYPE")["CREDIT_INCOME_RATIO"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    ratio.columns = ["Education", "Average Ratio"]

    fig = px.bar(
        ratio,
        x="Average Ratio",
        y="Education",
        color="Education",
        orientation="h",
        text="Average Ratio",
        title="Credit-to-Income Ratio by Education",
        labels={
            "Education": "Education Level",
            "Average Ratio": "Credit-to-Income Ratio"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}"
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

st.markdown(f"""
- **Most Common Education:** {education_count.idxmax()}
- **Highest Average Income:** {avg_income.idxmax()}
- **Lowest Default Rate:** {default_rate.idxmin()} ({default_rate.min():.2f}%)
- **Highest Default Rate:** {default_rate.idxmax()} ({default_rate.max():.2f}%)
- **Highest Credit-to-Income Ratio:** {ratio.loc[ratio["Average Ratio"].idxmax(), "Education"]}
""")