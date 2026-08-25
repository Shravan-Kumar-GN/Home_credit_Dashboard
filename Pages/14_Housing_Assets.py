import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Housing & Assets",
    page_icon="🏠",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🏠 Housing & Asset Analysis")
st.caption("Analyze vehicle ownership, property ownership and housing type against credit risk.")

# KPIs
both = (
    (df["FLAG_OWN_CAR"] == "Y") &
    (df["FLAG_OWN_REALTY"] == "Y")
).sum()

property_risk = (
    df.groupby("FLAG_OWN_REALTY")["TARGET"]
    .mean()
    .mul(100)
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Car Owners",
    f"{(df['FLAG_OWN_CAR'] == 'Y').sum():,}"
)

c2.metric(
    "Property Owners",
    f"{(df['FLAG_OWN_REALTY'] == 'Y').sum():,}"
)

c3.metric(
    "Own Both",
    f"{both:,}"
)

c4.metric(
    "Property Owner Default Rate",
    f"{property_risk.get('Y', 0):.2f}%"
)

st.divider()

# Ownership Distribution
c1, c2 = st.columns(2)

with c1:

    car = (
        df["FLAG_OWN_CAR"]
        .map({"Y": "Owns Car", "N": "No Car"})
        .value_counts()
        .reset_index()
    )

    car.columns = [
        "Car Ownership",
        "Customers"
    ]

    fig = px.pie(
        car,
        names="Car Ownership",
        values="Customers",
        hole=0.45,
        title="Car Ownership Distribution",
        labels={
            "Car Ownership": "Car Ownership",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    property_data = (
        df["FLAG_OWN_REALTY"]
        .map({"Y": "Owns Property", "N": "No Property"})
        .value_counts()
        .reset_index()
    )

    property_data.columns = [
        "Property Ownership",
        "Customers"
    ]

    fig = px.pie(
        property_data,
        names="Property Ownership",
        values="Customers",
        hole=0.45,
        title="Property Ownership Distribution",
        labels={
            "Property Ownership": "Property Ownership",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Default Rate by Ownership
c1, c2 = st.columns(2)

with c1:

    car_risk = (
        df.groupby("FLAG_OWN_CAR")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    car_risk["FLAG_OWN_CAR"] = car_risk["FLAG_OWN_CAR"].map({
        "Y": "Owns Car",
        "N": "No Car"
    })

    car_risk.columns = [
        "Car Ownership",
        "Default Rate"
    ]

    fig = px.bar(
        car_risk,
        x="Car Ownership",
        y="Default Rate",
        color="Car Ownership",
        text="Default Rate",
        title="Default Rate by Car Ownership",
        labels={
            "Car Ownership": "Car Ownership",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

with c2:

    property_risk_data = (
        df.groupby("FLAG_OWN_REALTY")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    property_risk_data["FLAG_OWN_REALTY"] = (
        property_risk_data["FLAG_OWN_REALTY"]
        .map({
            "Y": "Owns Property",
            "N": "No Property"
        })
    )

    property_risk_data.columns = [
        "Property Ownership",
        "Default Rate"
    ]

    fig = px.bar(
        property_risk_data,
        x="Property Ownership",
        y="Default Rate",
        color="Property Ownership",
        text="Default Rate",
        title="Default Rate by Property Ownership",
        labels={
            "Property Ownership": "Property Ownership",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Housing Type
c1, c2 = st.columns(2)

with c1:

    housing = (
        df["NAME_HOUSING_TYPE"]
        .value_counts()
        .reset_index()
    )

    housing.columns = [
        "Housing Type",
        "Applications"
    ]

    fig = px.bar(
        housing,
        x="Housing Type",
        y="Applications",
        color="Housing Type",
        text="Applications",
        title="Applicants by Housing Type",
        labels={
            "Housing Type": "Housing Type",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    housing_risk = (
        df.groupby("NAME_HOUSING_TYPE")["TARGET"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
        .reset_index()
    )

    housing_risk.columns = [
        "Housing Type",
        "Default Rate"
    ]

    fig = px.bar(
        housing_risk,
        x="Default Rate",
        y="Housing Type",
        color="Housing Type",
        orientation="h",
        text="Default Rate",
        title="Default Rate by Housing Type",
        labels={
            "Housing Type": "Housing Type",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Average Credit
st.subheader("💳 Average Credit by Housing Type")

credit = (
    df.groupby("NAME_HOUSING_TYPE")["AMT_CREDIT"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

credit.columns = [
    "Housing Type",
    "Average Credit"
]

fig = px.bar(
    credit,
    x="Housing Type",
    y="Average Credit",
    color="Housing Type",
    text="Average Credit",
    title="Average Credit by Housing Type",
    labels={
        "Housing Type": "Housing Type",
        "Average Credit": "Average Credit Amount"
    }
)

fig.update_traces(texttemplate="%{text:,.0f}")

st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_housing_risk = housing_risk.loc[
    housing_risk["Default Rate"].idxmax(),
    "Housing Type"
]

highest_credit_housing = credit.loc[
    credit["Average Credit"].idxmax(),
    "Housing Type"
]

st.markdown(f"""
- **Car Owners:** {(df['FLAG_OWN_CAR'] == 'Y').sum():,}
- **Property Owners:** {(df['FLAG_OWN_REALTY'] == 'Y').sum():,}
- **Highest Risk Housing Type:** {highest_housing_risk}
- **Highest Average Credit Housing Type:** {highest_credit_housing}
- **Property Owner Default Rate:** {property_risk.get('Y', 0):.2f}%
""")