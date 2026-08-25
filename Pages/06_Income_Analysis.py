import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Income Analysis",
    page_icon="💰",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Income Groups
bins = [0, 50000, 100000, 150000, 200000, 300000, 500000, float("inf")]
labels = [
    "Below 50K", "50K–100K", "100K–150K",
    "150K–200K", "200K–300K", "300K–500K", "Above 500K"
]

df["INCOME_GROUP"] = pd.cut(
    df["AMT_INCOME_TOTAL"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

st.title("💰 Income & Credit Risk Analysis")
st.caption("Explore customer income patterns and their relationship with default risk.")

# KPIs
c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Income", f"{df['AMT_INCOME_TOTAL'].sum():,.0f}")
c2.metric("Average Income", f"{df['AMT_INCOME_TOTAL'].mean():,.0f}")
c3.metric("Median Income", f"{df['AMT_INCOME_TOTAL'].median():,.0f}")
c4.metric("Maximum Income", f"{df['AMT_INCOME_TOTAL'].max():,.0f}")

default_income = df.loc[
    df["TARGET"] == 1, "AMT_INCOME_TOTAL"
].mean()

c5.metric("Default Customer Avg Income", f"{default_income:,.0f}")

st.divider()

# Income Distribution
st.subheader("📊 Income Distribution")

fig = px.histogram(
    df,
    x="AMT_INCOME_TOTAL",
    nbins=50,
    title="Customer Income Distribution",
    labels={
        "AMT_INCOME_TOTAL": "Total Income",
        "count": "Number of Customers"
    }
)

fig.update_layout(
    xaxis_title="Total Income",
    yaxis_title="Number of Customers"
)

st.plotly_chart(fig, use_container_width=True)

# Income Groups + Default Rate
c1, c2 = st.columns(2)

with c1:

    income_group = (
        df["INCOME_GROUP"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    income_group.columns = ["Income Group", "Customers"]

    fig = px.bar(
        income_group,
        x="Income Group",
        y="Customers",
        color="Income Group",
        text="Customers",
        title="Customers by Income Group",
        labels={
            "Income Group": "Income Group",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    risk = (
        df.groupby("INCOME_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    risk.columns = ["Income Group", "Default Rate"]

    fig = px.bar(
        risk,
        x="Income Group",
        y="Default Rate",
        color="Income Group",
        text="Default Rate",
        title="Default Rate by Income Group",
        labels={
            "Income Group": "Income Group",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Income vs Credit
c1, c2 = st.columns(2)

with c1:

    fig = px.scatter(
        df.sample(min(10000, len(df))),
        x="AMT_INCOME_TOTAL",
        y="AMT_CREDIT",
        color="TARGET",
        title="Income vs Credit",
        labels={
            "AMT_INCOME_TOTAL": "Total Income",
            "AMT_CREDIT": "Credit Amount",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    fig = px.scatter(
        df.sample(min(10000, len(df))),
        x="AMT_INCOME_TOTAL",
        y="AMT_ANNUITY",
        color="TARGET",
        title="Income vs Annuity",
        labels={
            "AMT_INCOME_TOTAL": "Total Income",
            "AMT_ANNUITY": "Annuity Amount",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Income by Education
c1, c2 = st.columns(2)

with c1:

    education = (
        df.groupby("NAME_EDUCATION_TYPE")["AMT_INCOME_TOTAL"]
        .mean()
        .reset_index()
    )

    education.columns = ["Education", "Average Income"]

    fig = px.bar(
        education,
        x="Education",
        y="Average Income",
        color="Education",
        text="Average Income",
        title="Average Income by Education",
        labels={
            "Education": "Education Level",
            "Average Income": "Average Income"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    occupation = (
        df.groupby("OCCUPATION_TYPE")["AMT_INCOME_TOTAL"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    occupation.columns = ["Occupation", "Average Income"]

    fig = px.bar(
        occupation,
        x="Average Income",
        y="Occupation",
        color="Occupation",
        orientation="h",
        title="Average Income by Occupation",
        labels={
            "Occupation": "Occupation",
            "Average Income": "Average Income"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_income_group = risk.loc[
    risk["Default Rate"].idxmax(), "Income Group"
]

highest_income_education = education.loc[
    education["Average Income"].idxmax(), "Education"
]

st.markdown(f"""
- **Average Customer Income:** {df["AMT_INCOME_TOTAL"].mean():,.0f}
- **Median Customer Income:** {df["AMT_INCOME_TOTAL"].median():,.0f}
- **Highest Risk Income Group:** {highest_income_group}
- **Highest Income Education Group:** {highest_income_education}
- **Average Income of Defaulters:** {default_income:,.0f}
""")