import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Contract Analysis",
    page_icon="📄",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("📄 Contract Type Analysis")
st.caption("Compare loan applications, financial characteristics and default risk by contract type.")

# Default rates
contract_risk = (
    df.groupby("NAME_CONTRACT_TYPE")["TARGET"]
    .mean()
    .mul(100)
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Cash Loan Applications",
    f"{(df['NAME_CONTRACT_TYPE'] == 'Cash loans').sum():,}"
)

c2.metric(
    "Revolving Loan Applications",
    f"{(df['NAME_CONTRACT_TYPE'] == 'Revolving loans').sum():,}"
)

c3.metric(
    "Cash Loan Default Rate",
    f"{contract_risk.get('Cash loans', 0):.2f}%"
)

c4.metric(
    "Revolving Loan Default Rate",
    f"{contract_risk.get('Revolving loans', 0):.2f}%"
)

st.divider()

# Applications + Default Rate
c1, c2 = st.columns(2)

with c1:

    applications = (
        df["NAME_CONTRACT_TYPE"]
        .value_counts()
        .reset_index()
    )

    applications.columns = [
        "Contract Type",
        "Applications"
    ]

    fig = px.bar(
        applications,
        x="Contract Type",
        y="Applications",
        color="Contract Type",
        text="Applications",
        title="Applications by Contract Type",
        labels={
            "Contract Type": "Contract Type",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    risk = contract_risk.reset_index()

    risk.columns = [
        "Contract Type",
        "Default Rate"
    ]

    fig = px.bar(
        risk,
        x="Contract Type",
        y="Default Rate",
        color="Contract Type",
        text="Default Rate",
        title="Default Rate by Contract Type",
        labels={
            "Contract Type": "Contract Type",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Average Credit + Income
c1, c2 = st.columns(2)

with c1:

    credit = (
        df.groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"]
        .mean()
        .reset_index()
    )

    credit.columns = [
        "Contract Type",
        "Average Credit"
    ]

    fig = px.bar(
        credit,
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

with c2:

    income = (
        df.groupby("NAME_CONTRACT_TYPE")["AMT_INCOME_TOTAL"]
        .mean()
        .reset_index()
    )

    income.columns = [
        "Contract Type",
        "Average Income"
    ]

    fig = px.bar(
        income,
        x="Contract Type",
        y="Average Income",
        color="Contract Type",
        text="Average Income",
        title="Average Income by Contract Type",
        labels={
            "Contract Type": "Contract Type",
            "Average Income": "Average Income"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

# Average Annuity + Credit-to-Income Ratio
c1, c2 = st.columns(2)

with c1:

    annuity = (
        df.groupby("NAME_CONTRACT_TYPE")["AMT_ANNUITY"]
        .mean()
        .reset_index()
    )

    annuity.columns = [
        "Contract Type",
        "Average Annuity"
    ]

    fig = px.bar(
        annuity,
        x="Contract Type",
        y="Average Annuity",
        color="Contract Type",
        text="Average Annuity",
        title="Average Annuity by Contract Type",
        labels={
            "Contract Type": "Contract Type",
            "Average Annuity": "Average Annuity"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    df["CREDIT_INCOME_RATIO"] = (
        df["AMT_CREDIT"] /
        df["AMT_INCOME_TOTAL"].replace(0, pd.NA)
    )

    ratio = (
        df.groupby("NAME_CONTRACT_TYPE")["CREDIT_INCOME_RATIO"]
        .mean()
        .reset_index()
    )

    ratio.columns = [
        "Contract Type",
        "Average Ratio"
    ]

    fig = px.bar(
        ratio,
        x="Contract Type",
        y="Average Ratio",
        color="Contract Type",
        text="Average Ratio",
        title="Credit-to-Income Ratio by Contract Type",
        labels={
            "Contract Type": "Contract Type",
            "Average Ratio": "Credit-to-Income Ratio"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}")

    st.plotly_chart(fig, use_container_width=True)

# Comparison Table
st.subheader("📋 Contract Type Comparison")

comparison = df.groupby("NAME_CONTRACT_TYPE").agg(
    Customers=("TARGET", "count"),
    Defaults=("TARGET", "sum"),
    Default_Rate=("TARGET", "mean"),
    Avg_Income=("AMT_INCOME_TOTAL", "mean"),
    Avg_Credit=("AMT_CREDIT", "mean"),
    Avg_Annuity=("AMT_ANNUITY", "mean")
).reset_index()

comparison.columns = [
    "Contract Type",
    "Customers",
    "Defaults",
    "Default Rate",
    "Avg Income",
    "Avg Credit",
    "Avg Annuity"
]

comparison["Default Rate"] = comparison["Default Rate"] * 100

st.dataframe(
    comparison.style.format({
        "Default Rate": "{:.2f}%",
        "Avg Income": "{:,.0f}",
        "Avg Credit": "{:,.0f}",
        "Avg Annuity": "{:,.0f}"
    }),
    use_container_width=True,
    hide_index=True
)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk = contract_risk.idxmax()
highest_credit = credit.loc[
    credit["Average Credit"].idxmax(),
    "Contract Type"
]
highest_income = income.loc[
    income["Average Income"].idxmax(),
    "Contract Type"
]

st.markdown(f"""
- **Higher Default Risk:** {highest_risk}
- **Higher Average Credit:** {highest_credit}
- **Higher Average Income:** {highest_income}
- **Cash Loan Default Rate:** {contract_risk.get('Cash loans', 0):.2f}%
- **Revolving Loan Default Rate:** {contract_risk.get('Revolving loans', 0):.2f}%
""")