import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Regional Risk",
    page_icon="🌍",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🌍 Regional Risk Analysis")
st.caption("Analyze regional characteristics and their relationship with default risk.")

# KPIs
rating_risk = (
    df.groupby("REGION_RATING_CLIENT")["TARGET"]
    .mean()
    .mul(100)
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Most Common Region Rating",
    str(df["REGION_RATING_CLIENT"].mode().iloc[0])
)

c2.metric(
    "Highest Risk Region Rating",
    str(rating_risk.idxmax())
)

c3.metric(
    "Avg Regional Population",
    f"{df['REGION_POPULATION_RELATIVE'].mean():.4f}"
)

st.divider()

# Region Rating
c1, c2 = st.columns(2)

with c1:

    rating = (
        df["REGION_RATING_CLIENT"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    rating.columns = [
        "Region Rating",
        "Customers"
    ]

    fig = px.bar(
        rating,
        x="Region Rating",
        y="Customers",
        color="Region Rating",
        text="Customers",
        title="Customers by Region Rating",
        labels={
            "Region Rating": "Region Rating",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    risk = rating_risk.reset_index()

    risk.columns = [
        "Region Rating",
        "Default Rate"
    ]

    fig = px.bar(
        risk,
        x="Region Rating",
        y="Default Rate",
        color="Region Rating",
        text="Default Rate",
        title="Default Rate by Region Rating",
        labels={
            "Region Rating": "Region Rating",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Credit + Income by Rating
c1, c2 = st.columns(2)

with c1:

    credit = (
        df.groupby("REGION_RATING_CLIENT")["AMT_CREDIT"]
        .mean()
        .reset_index()
    )

    credit.columns = [
        "Region Rating",
        "Average Credit"
    ]

    fig = px.bar(
        credit,
        x="Region Rating",
        y="Average Credit",
        color="Region Rating",
        text="Average Credit",
        title="Average Credit by Region Rating",
        labels={
            "Region Rating": "Region Rating",
            "Average Credit": "Average Credit Amount"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    income = (
        df.groupby("REGION_RATING_CLIENT")["AMT_INCOME_TOTAL"]
        .mean()
        .reset_index()
    )

    income.columns = [
        "Region Rating",
        "Average Income"
    ]

    fig = px.bar(
        income,
        x="Region Rating",
        y="Average Income",
        color="Region Rating",
        text="Average Income",
        title="Average Income by Region Rating",
        labels={
            "Region Rating": "Region Rating",
            "Average Income": "Average Income"
        }
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    st.plotly_chart(fig, use_container_width=True)

# Region Mismatch
c1, c2 = st.columns(2)

with c1:

    region_mismatch = (
        df.groupby("REG_REGION_NOT_LIVE_REGION")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    region_mismatch.columns = [
        "Region Mismatch",
        "Default Rate"
    ]

    region_mismatch["Region Mismatch"] = (
        region_mismatch["Region Mismatch"]
        .map({0: "No Mismatch", 1: "Mismatch"})
    )

    fig = px.bar(
        region_mismatch,
        x="Region Mismatch",
        y="Default Rate",
        color="Region Mismatch",
        text="Default Rate",
        title="Region Mismatch vs Default",
        labels={
            "Region Mismatch": "Region Mismatch",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    city_mismatch = (
        df.groupby("REG_CITY_NOT_LIVE_CITY")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    city_mismatch.columns = [
        "City Mismatch",
        "Default Rate"
    ]

    city_mismatch["City Mismatch"] = (
        city_mismatch["City Mismatch"]
        .map({0: "No Mismatch", 1: "Mismatch"})
    )

    fig = px.bar(
        city_mismatch,
        x="City Mismatch",
        y="Default Rate",
        color="City Mismatch",
        text="Default Rate",
        title="City Mismatch vs Default",
        labels={
            "City Mismatch": "City Mismatch",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Regional Population
st.subheader("📍 Regional Population Indicator")

fig = px.histogram(
    df,
    x="REGION_POPULATION_RELATIVE",
    nbins=40,
    title="Regional Population Relative Distribution",
    labels={
        "REGION_POPULATION_RELATIVE": "Regional Population Indicator",
        "count": "Number of Customers"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_rating_risk = rating_risk.idxmax()

region_mismatch_high = region_mismatch.loc[
    region_mismatch["Default Rate"].idxmax(),
    "Region Mismatch"
]

city_mismatch_high = city_mismatch.loc[
    city_mismatch["Default Rate"].idxmax(),
    "City Mismatch"
]

st.markdown(f"""
- **Most Common Region Rating:** {df["REGION_RATING_CLIENT"].mode().iloc[0]}
- **Highest Risk Region Rating:** {highest_rating_risk}
- **Highest Risk Region Mismatch:** {region_mismatch_high}
- **Highest Risk City Mismatch:** {city_mismatch_high}
- **Average Regional Population Indicator:** {df["REGION_POPULATION_RELATIVE"].mean():.4f}
""")