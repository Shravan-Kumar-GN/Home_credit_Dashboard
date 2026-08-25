import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Employment Analysis",
    page_icon="💼",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Employment Years
df["DAYS_EMPLOYED"] = df["DAYS_EMPLOYED"].replace(
    365243, float("nan")
)
df["EMPLOYMENT_YEARS"] = df["DAYS_EMPLOYED"].abs() / 365

st.title("💼 Employment Analysis")
st.caption("Explore employment history and its relationship with credit risk.")

# KPIs
occupation_risk = (
    df.dropna(subset=["OCCUPATION_TYPE"])
    .groupby("OCCUPATION_TYPE")["TARGET"]
    .mean()
    .mul(100)
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Employment",
    f"{df['EMPLOYMENT_YEARS'].mean():.1f} Years"
)

c2.metric(
    "Most Common Occupation",
    df["OCCUPATION_TYPE"].mode().iloc[0]
)

c3.metric(
    "Most Common Income Type",
    df["NAME_INCOME_TYPE"].mode().iloc[0]
)

c4.metric(
    "Highest Risk Occupation",
    occupation_risk.idxmax()
)

st.divider()

# Employment Analysis
c1, c2 = st.columns(2)

with c1:
    fig = px.histogram(
        df,
        x="EMPLOYMENT_YEARS",
        nbins=40,
        title="Employment Years Distribution",
        labels={
            "EMPLOYMENT_YEARS": "Employment Years",
            "count": "Number of Customers"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:

    df["EMP_GROUP"] = pd.cut(
        df["EMPLOYMENT_YEARS"],
        bins=[0, 2, 5, 10, 20, float("inf")],
        labels=[
            "0–2 Years",
            "2–5 Years",
            "5–10 Years",
            "10–20 Years",
            "20+ Years"
        ]
    )

    employment_risk = (
        df.groupby("EMP_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    employment_risk.columns = [
        "Employment Group",
        "Default Rate"
    ]

    fig = px.bar(
        employment_risk,
        x="Employment Group",
        y="Default Rate",
        color="Employment Group",
        text="Default Rate",
        title="Default Rate by Employment Years",
        labels={
            "Employment Group": "Employment Experience",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

# Income Type
c1, c2 = st.columns(2)

with c1:

    income = (
        df["NAME_INCOME_TYPE"]
        .value_counts()
        .reset_index()
    )

    income.columns = [
        "Income Type",
        "Applications"
    ]

    fig = px.bar(
        income,
        x="Income Type",
        y="Applications",
        color="Income Type",
        text="Applications",
        title="Applications by Income Type",
        labels={
            "Income Type": "Income Type",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    income_risk = (
        df.groupby("NAME_INCOME_TYPE")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    income_risk.columns = [
        "Income Type",
        "Default Rate"
    ]

    fig = px.bar(
        income_risk,
        x="Income Type",
        y="Default Rate",
        color="Income Type",
        text="Default Rate",
        title="Default Rate by Income Type",
        labels={
            "Income Type": "Income Type",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

# Occupation
c1, c2 = st.columns(2)

with c1:

    occupation = (
        df["OCCUPATION_TYPE"]
        .value_counts()
        .reset_index()
    )

    occupation.columns = [
        "Occupation",
        "Applications"
    ]

    fig = px.bar(
        occupation,
        x="Applications",
        y="Occupation",
        color="Occupation",
        orientation="h",
        title="Applications by Occupation",
        labels={
            "Occupation": "Occupation",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    risk = occupation_risk.reset_index()

    risk.columns = [
        "Occupation",
        "Default Rate"
    ]

    fig = px.bar(
        risk,
        x="Default Rate",
        y="Occupation",
        color="Occupation",
        orientation="h",
        text="Default Rate",
        title="Default Rate by Occupation",
        labels={
            "Occupation": "Occupation",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

# Organization
st.subheader("🏢 Default Rate by Organization Type")

organization = (
    df.groupby("ORGANIZATION_TYPE")["TARGET"]
    .mean()
    .mul(100)
    .sort_values(ascending=False)
    .head(20)
    .reset_index()
)

organization.columns = [
    "Organization Type",
    "Default Rate"
]

fig = px.bar(
    organization,
    x="Default Rate",
    y="Organization Type",
    color="Organization Type",
    orientation="h",
    text="Default Rate",
    title="Top 20 Organization Types by Default Rate",
    labels={
        "Organization Type": "Organization Type",
        "Default Rate": "Default Rate (%)"
    }
)

fig.update_traces(texttemplate="%{text:.2f}%")
st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_income_risk = income_risk.loc[
    income_risk["Default Rate"].idxmax(),
    "Income Type"
]

highest_employment_risk = employment_risk.loc[
    employment_risk["Default Rate"].idxmax(),
    "Employment Group"
]

st.markdown(f"""
- **Average Employment:** {df["EMPLOYMENT_YEARS"].mean():.1f} years
- **Most Common Occupation:** {df["OCCUPATION_TYPE"].mode().iloc[0]}
- **Most Common Income Type:** {df["NAME_INCOME_TYPE"].mode().iloc[0]}
- **Highest Risk Occupation:** {occupation_risk.idxmax()}
- **Highest Risk Income Type:** {highest_income_risk}
- **Highest Risk Employment Group:** {highest_employment_risk}
""")