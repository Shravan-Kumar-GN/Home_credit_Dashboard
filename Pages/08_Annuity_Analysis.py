import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Annuity Analysis",
    page_icon="💵",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Annuity Groups
df["ANNUITY_GROUP"] = pd.qcut(
    df["AMT_ANNUITY"],
    4,
    labels=["Low", "Medium", "High", "Very High"],
    duplicates="drop"
)

st.title("💵 Annuity Analysis")
st.caption("Analyze annual loan payment obligations and their relationship with default risk.")

# KPI Cards
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Annuity",
    f"{df['AMT_ANNUITY'].mean():,.0f}"
)

c2.metric(
    "Median Annuity",
    f"{df['AMT_ANNUITY'].median():,.0f}"
)

c3.metric(
    "Maximum Annuity",
    f"{df['AMT_ANNUITY'].max():,.0f}"
)

default_annuity = df.loc[
    df["TARGET"] == 1,
    "AMT_ANNUITY"
].mean()

c4.metric(
    "Default Customers Avg Annuity",
    f"{default_annuity:,.0f}"
)

st.divider()

# Distribution
st.subheader("📊 Annuity Distribution")

fig = px.histogram(
    df,
    x="AMT_ANNUITY",
    nbins=50,
    title="Annuity Amount Distribution",
    labels={
        "AMT_ANNUITY": "Annuity Amount",
        "count": "Number of Customers"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Annuity by Target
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
        y="AMT_ANNUITY",
        color="TARGET",
        title="Annuity by TARGET",
        labels={
            "TARGET": "Default Status",
            "AMT_ANNUITY": "Annuity Amount"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    fig = px.scatter(
        df.sample(min(10000, len(df))),
        x="AMT_INCOME_TOTAL",
        y="AMT_ANNUITY",
        color="TARGET",
        title="Annuity vs Income",
        labels={
            "AMT_INCOME_TOTAL": "Total Income",
            "AMT_ANNUITY": "Annuity Amount",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Annuity vs Credit
st.subheader("💳 Annuity vs Credit")

fig = px.scatter(
    df.sample(min(10000, len(df))),
    x="AMT_CREDIT",
    y="AMT_ANNUITY",
    color="TARGET",
    title="Annuity vs Credit Amount",
    labels={
        "AMT_CREDIT": "Credit Amount",
        "AMT_ANNUITY": "Annuity Amount",
        "TARGET": "Default Status"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Income Type + Annuity Group
c1, c2 = st.columns(2)

with c1:

    income_type = (
        df.groupby("NAME_INCOME_TYPE")["AMT_ANNUITY"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    income_type.columns = [
        "Income Type",
        "Average Annuity"
    ]

    fig = px.bar(
        income_type,
        x="Income Type",
        y="Average Annuity",
        color="Income Type",
        text="Average Annuity",
        title="Average Annuity by Income Type",
        labels={
            "Income Type": "Income Type",
            "Average Annuity": "Average Annuity"
        }
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    risk = (
        df.groupby("ANNUITY_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    risk.columns = [
        "Annuity Group",
        "Default Rate"
    ]

    fig = px.bar(
        risk,
        x="Annuity Group",
        y="Default Rate",
        color="Annuity Group",
        text="Default Rate",
        title="Default Rate by Annuity Group",
        labels={
            "Annuity Group": "Annuity Group",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%"
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk = risk.loc[
    risk["Default Rate"].idxmax(),
    "Annuity Group"
]

highest_income_type = income_type.loc[
    income_type["Average Annuity"].idxmax(),
    "Income Type"
]

st.markdown(f"""
- **Average Annuity:** {df["AMT_ANNUITY"].mean():,.0f}
- **Median Annuity:** {df["AMT_ANNUITY"].median():,.0f}
- **Average Annuity of Defaulters:** {default_annuity:,.0f}
- **Highest Risk Annuity Group:** {highest_risk}
- **Highest Average Annuity Income Type:** {highest_income_type}
""")