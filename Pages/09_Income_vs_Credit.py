import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Income vs Credit",
    page_icon="📈",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Credit-to-Income Ratio
df["CREDIT_INCOME_RATIO"] = (
    df["AMT_CREDIT"] /
    df["AMT_INCOME_TOTAL"].replace(0, pd.NA)
)

# Risk Groups
bins = [0, 2, 4, 6, float("inf")]
labels = ["Low", "Moderate", "High", "Very High"]

df["RATIO_GROUP"] = pd.cut(
    df["CREDIT_INCOME_RATIO"],
    bins=bins,
    labels=labels
)

st.title("📈 Income vs Credit Analysis")
st.caption("Analyze whether credit amounts are proportional to customer income.")

# KPI Cards
c1, c2, c3 = st.columns(3)

c1.metric(
    "Average Credit/Income Ratio",
    f"{df['CREDIT_INCOME_RATIO'].mean():.2f}"
)

c2.metric(
    "Highest Credit/Income Ratio",
    f"{df['CREDIT_INCOME_RATIO'].max():.2f}"
)

high_ratio = df[
    df["CREDIT_INCOME_RATIO"] > 4
]

high_ratio_default = high_ratio["TARGET"].mean() * 100

c3.metric(
    "High Ratio Default Rate",
    f"{high_ratio_default:.2f}%"
)

st.divider()

# Income vs Credit
st.subheader("💰 Income vs Credit")

plot_df = df.sample(min(10000, len(df)))

fig = px.scatter(
    plot_df,
    x="AMT_INCOME_TOTAL",
    y="AMT_CREDIT",
    color="TARGET",
    title="Income vs Credit Amount",
    labels={
        "AMT_INCOME_TOTAL": "Total Income",
        "AMT_CREDIT": "Credit Amount",
        "TARGET": "Default Status"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Ratio Distribution + Default Rate
c1, c2 = st.columns(2)

with c1:

    fig = px.histogram(
        df,
        x="CREDIT_INCOME_RATIO",
        nbins=50,
        title="Credit-to-Income Ratio Distribution",
        labels={
            "CREDIT_INCOME_RATIO": "Credit-to-Income Ratio",
            "count": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    ratio_risk = (
        df.groupby("RATIO_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    ratio_risk.columns = [
        "Risk Group",
        "Default Rate"
    ]

    fig = px.bar(
        ratio_risk,
        x="Risk Group",
        y="Default Rate",
        color="Risk Group",
        text="Default Rate",
        title="Default Rate by Credit-to-Income Group",
        labels={
            "Risk Group": "Credit-to-Income Risk Group",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%"
    )

    st.plotly_chart(fig, use_container_width=True)

# Gender + Education
c1, c2 = st.columns(2)

with c1:

    gender = (
        df.groupby("CODE_GENDER")["CREDIT_INCOME_RATIO"]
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
        title="Credit-to-Income Ratio by Gender",
        labels={
            "Gender": "Gender",
            "Average Ratio": "Average Credit-to-Income Ratio"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    education = (
        df.groupby("NAME_EDUCATION_TYPE")["CREDIT_INCOME_RATIO"]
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
        title="Credit-to-Income Ratio by Education",
        labels={
            "Education": "Education Level",
            "Average Ratio": "Average Credit-to-Income Ratio"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}"
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_ratio_group = ratio_risk.loc[
    ratio_risk["Default Rate"].idxmax(),
    "Risk Group"
]

highest_ratio_education = education.loc[
    education["Average Ratio"].idxmax(),
    "Education"
]

highest_ratio_gender = gender.loc[
    gender["Average Ratio"].idxmax(),
    "Gender"
]

st.markdown(f"""
- **Average Credit-to-Income Ratio:** {df["CREDIT_INCOME_RATIO"].mean():.2f}
- **High Ratio Default Rate:** {high_ratio_default:.2f}%
- **Highest Risk Ratio Group:** {highest_ratio_group}
- **Highest Ratio Education Group:** {highest_ratio_education}
- **Higher Ratio Gender:** {highest_ratio_gender}
""")