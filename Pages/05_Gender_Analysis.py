import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Gender Analysis",
    page_icon="⚥",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("⚥ Gender & Credit Analysis")
st.caption("Comparison of credit characteristics and default risk across genders.")

# KPI calculations
male = df[df["CODE_GENDER"] == "M"]
female = df[df["CODE_GENDER"] == "F"]

male_rate = male["TARGET"].mean() * 100
female_rate = female["TARGET"].mean() * 100

c1, c2, c3, c4 = st.columns(4)

c1.metric("Male Applicants", f"{len(male):,}")
c2.metric("Female Applicants", f"{len(female):,}")
c3.metric("Male Default Rate", f"{male_rate:.2f}%")
c4.metric("Female Default Rate", f"{female_rate:.2f}%")

st.divider()

# Applicant and Default Counts
gender_count = (
    df["CODE_GENDER"]
    .value_counts()
    .rename({"M": "Male", "F": "Female"})
    .reset_index()
)

gender_count.columns = ["Gender", "Applicants"]

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        gender_count,
        x="Gender",
        y="Applicants",
        color="Gender",
        text="Applicants",
        title="Applicants by Gender",
        labels={
            "Gender": "Gender",
            "Applicants": "Number of Applicants"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    default_count = (
        df[df["TARGET"] == 1]["CODE_GENDER"]
        .value_counts()
        .rename({"M": "Male", "F": "Female"})
        .reset_index()
    )

    default_count.columns = ["Gender", "Defaults"]

    fig = px.bar(
        default_count,
        x="Gender",
        y="Defaults",
        color="Gender",
        text="Defaults",
        title="Default Customers by Gender",
        labels={
            "Gender": "Gender",
            "Defaults": "Number of Defaults"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

# Rates
rates = (
    df.groupby("CODE_GENDER")["TARGET"]
    .mean()
    .mul(100)
    .rename(index={"M": "Male", "F": "Female"})
    .reset_index()
)

rates.columns = ["Gender", "Default Rate"]

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        rates,
        x="Gender",
        y="Default Rate",
        color="Gender",
        text="Default Rate",
        title="Default Rate by Gender",
        labels={
            "Gender": "Gender",
            "Default Rate": "Default Rate (%)"
        }
    )
    fig.update_traces(texttemplate="%{text:.2f}%")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    income = df.groupby("CODE_GENDER")["AMT_INCOME_TOTAL"].mean().reset_index()
    income["CODE_GENDER"] = income["CODE_GENDER"].map({"M": "Male", "F": "Female"})
    income.columns = ["Gender", "Average Income"]

    fig = px.bar(
        income,
        x="Gender",
        y="Average Income",
        color="Gender",
        text="Average Income",
        title="Average Income by Gender",
        labels={
            "Gender": "Gender",
            "Average Income": "Average Income"
        }
    )
    fig.update_traces(texttemplate="%{text:,.0f}")
    st.plotly_chart(fig, use_container_width=True)

# Credit & Annuity
c1, c2 = st.columns(2)

for col, value, title, label in [
    (c1, "AMT_CREDIT", "Average Credit by Gender", "Average Credit"),
    (c2, "AMT_ANNUITY", "Average Annuity by Gender", "Average Annuity")
]:
    data = df.groupby("CODE_GENDER")[value].mean().reset_index()
    data["CODE_GENDER"] = data["CODE_GENDER"].map({"M": "Male", "F": "Female"})
    data.columns = ["Gender", label]

    fig = px.bar(
        data,
        x="Gender",
        y=label,
        color="Gender",
        text=label,
        title=title,
        labels={"Gender": "Gender", label: label}
    )
    fig.update_traces(texttemplate="%{text:,.0f}")
    col.plotly_chart(fig, use_container_width=True)

# Comparison Table
st.divider()

st.subheader("📋 Gender Comparison")

comparison = df.groupby("CODE_GENDER").agg(
    Customers=("TARGET", "count"),
    Defaults=("TARGET", "sum"),
    Default_Rate=("TARGET", "mean"),
    Avg_Income=("AMT_INCOME_TOTAL", "mean"),
    Avg_Credit=("AMT_CREDIT", "mean")
).reset_index()

comparison["CODE_GENDER"] = comparison["CODE_GENDER"].map({
    "M": "Male",
    "F": "Female"
})

comparison["Default_Rate"] *= 100

comparison.columns = [
    "Gender",
    "Customers",
    "Defaults",
    "Default Rate (%)",
    "Avg Income",
    "Avg Credit"
]

st.dataframe(
    comparison.style.format({
        "Customers": "{:,.0f}",
        "Defaults": "{:,.0f}",
        "Default Rate (%)": "{:.2f}%",
        "Avg Income": "{:,.0f}",
        "Avg Credit": "{:,.0f}"
    }),
    use_container_width=True,
    hide_index=True
)

# Insights
st.divider()

st.subheader("💡 Key Insights")

higher_risk = "Male" if male_rate > female_rate else "Female"

st.markdown(f"""
- **Higher Default Risk:** {higher_risk}
- **Male Default Rate:** {male_rate:.2f}%
- **Female Default Rate:** {female_rate:.2f}%
- **Higher Average Income:** {"Male" if male["AMT_INCOME_TOTAL"].mean() > female["AMT_INCOME_TOTAL"].mean() else "Female"}
- **Higher Average Credit:** {"Male" if male["AMT_CREDIT"].mean() > female["AMT_CREDIT"].mean() else "Female"}
""")