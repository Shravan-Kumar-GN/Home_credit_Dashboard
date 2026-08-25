import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Annuity Burden",
    page_icon="⚖️",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Annuity-to-Income Ratio
df["ANNUITY_INCOME_RATIO"] = (
    df["AMT_ANNUITY"] /
    df["AMT_INCOME_TOTAL"].replace(0, pd.NA)
)

# Burden Groups
df["BURDEN_GROUP"] = pd.qcut(
    df["ANNUITY_INCOME_RATIO"],
    4,
    labels=[
        "Low Repayment Burden",
        "Medium Repayment Burden",
        "High Repayment Burden",
        "Very High Repayment Burden"
    ],
    duplicates="drop"
)

st.title("⚖️ Annuity Burden Analysis")
st.caption("Understand repayment burden relative to customer income.")

# Ratio Distribution
st.subheader("📊 Annuity-to-Income Distribution")

fig = px.histogram(
    df,
    x="ANNUITY_INCOME_RATIO",
    nbins=50,
    title="Annuity-to-Income Ratio Distribution",
    labels={
        "ANNUITY_INCOME_RATIO": "Annuity-to-Income Ratio",
        "count": "Number of Customers"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Default Rate + TARGET
c1, c2 = st.columns(2)

with c1:

    risk = (
        df.groupby("BURDEN_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    risk.columns = [
        "Burden Group",
        "Default Rate"
    ]

    fig = px.bar(
        risk,
        x="Burden Group",
        y="Default Rate",
        color="Burden Group",
        text="Default Rate",
        title="Default Rate by Repayment Burden",
        labels={
            "Burden Group": "Repayment Burden",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    target_data = df.copy()

    target_data["TARGET"] = target_data["TARGET"].map({
        0: "Non-Default",
        1: "Default"
    })

    fig = px.box(
        target_data,
        x="TARGET",
        y="ANNUITY_INCOME_RATIO",
        color="TARGET",
        title="Annuity Burden vs TARGET",
        labels={
            "TARGET": "Default Status",
            "ANNUITY_INCOME_RATIO": "Annuity-to-Income Ratio"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Gender + Income Type
c1, c2 = st.columns(2)

with c1:

    gender = (
        df.groupby("CODE_GENDER")["ANNUITY_INCOME_RATIO"]
        .mean()
        .reset_index()
    )

    gender["CODE_GENDER"] = gender["CODE_GENDER"].map({
        "M": "Male",
        "F": "Female"
    })

    gender.columns = [
        "Gender",
        "Average Ratio"
    ]

    fig = px.bar(
        gender,
        x="Gender",
        y="Average Ratio",
        color="Gender",
        text="Average Ratio",
        title="Annuity Burden by Gender",
        labels={
            "Gender": "Gender",
            "Average Ratio": "Average Annuity-to-Income Ratio"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    income = (
        df.groupby("NAME_INCOME_TYPE")["ANNUITY_INCOME_RATIO"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    income.columns = [
        "Income Type",
        "Average Ratio"
    ]

    fig = px.bar(
        income,
        x="Income Type",
        y="Average Ratio",
        color="Income Type",
        text="Average Ratio",
        title="Annuity Burden by Income Type",
        labels={
            "Income Type": "Income Type",
            "Average Ratio": "Average Annuity-to-Income Ratio"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}"
    )

    st.plotly_chart(fig, use_container_width=True)

# Education
st.subheader("🎓 Annuity Burden by Education")

education = (
    df.groupby("NAME_EDUCATION_TYPE")["ANNUITY_INCOME_RATIO"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

education.columns = [
    "Education",
    "Average Ratio"
]

fig = px.bar(
    education,
    x="Average Ratio",
    y="Education",
    color="Education",
    orientation="h",
    text="Average Ratio",
    title="Annuity-to-Income Ratio by Education",
    labels={
        "Education": "Education Level",
        "Average Ratio": "Average Annuity-to-Income Ratio"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}"
)

st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk = risk.loc[
    risk["Default Rate"].idxmax(),
    "Burden Group"
]

highest_gender = gender.loc[
    gender["Average Ratio"].idxmax(),
    "Gender"
]

highest_income = income.loc[
    income["Average Ratio"].idxmax(),
    "Income Type"
]

st.markdown(f"""
- **Average Annuity-to-Income Ratio:** {df["ANNUITY_INCOME_RATIO"].mean():.2f}
- **Highest Risk Burden Group:** {highest_risk}
- **Highest Burden Gender:** {highest_gender}
- **Highest Burden Income Type:** {highest_income}
""")