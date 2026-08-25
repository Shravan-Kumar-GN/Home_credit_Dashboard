import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Family Analysis",
    page_icon="👨‍👩‍👧",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("👨‍👩‍👧 Family & Children Analysis")
st.caption("Analyze household characteristics and their relationship with credit risk.")

# KPIs
family_risk = (
    df.groupby("NAME_FAMILY_STATUS")["TARGET"]
    .mean()
    .mul(100)
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Average Children",
    f"{df['CNT_CHILDREN'].mean():.2f}"
)

c2.metric(
    "Average Family Size",
    f"{df['CNT_FAM_MEMBERS'].mean():.2f}"
)

c3.metric(
    "Customers with Children",
    f"{(df['CNT_CHILDREN'] > 0).sum():,}"
)

c4.metric(
    "Customers without Children",
    f"{(df['CNT_CHILDREN'] == 0).sum():,}"
)

c5.metric(
    "Highest Risk Family Type",
    family_risk.idxmax()
)

st.divider()

# Children
c1, c2 = st.columns(2)

with c1:

    children = (
        df["CNT_CHILDREN"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    children.columns = [
        "Children",
        "Customers"
    ]

    fig = px.bar(
        children,
        x="Children",
        y="Customers",
        color="Children",
        text="Customers",
        title="Customers by Number of Children",
        labels={
            "Children": "Number of Children",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    child_risk = (
        df.groupby("CNT_CHILDREN")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    child_risk.columns = [
        "Children",
        "Default Rate"
    ]

    fig = px.bar(
        child_risk,
        x="Children",
        y="Default Rate",
        color="Children",
        text="Default Rate",
        title="Default Rate by Number of Children",
        labels={
            "Children": "Number of Children",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Family Size
c1, c2 = st.columns(2)

with c1:

    family_size = (
        df["CNT_FAM_MEMBERS"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    family_size.columns = [
        "Family Size",
        "Customers"
    ]

    fig = px.bar(
        family_size,
        x="Family Size",
        y="Customers",
        color="Family Size",
        text="Customers",
        title="Customers by Family Size",
        labels={
            "Family Size": "Number of Family Members",
            "Customers": "Number of Customers"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    family_size_risk = (
        df.groupby("CNT_FAM_MEMBERS")["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    family_size_risk.columns = [
        "Family Size",
        "Default Rate"
    ]

    fig = px.bar(
        family_size_risk,
        x="Family Size",
        y="Default Rate",
        color="Family Size",
        text="Default Rate",
        title="Default Rate by Family Size",
        labels={
            "Family Size": "Number of Family Members",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Family Status
c1, c2 = st.columns(2)

with c1:

    status = (
        df["NAME_FAMILY_STATUS"]
        .value_counts()
        .reset_index()
    )

    status.columns = [
        "Family Status",
        "Applications"
    ]

    fig = px.bar(
        status,
        x="Family Status",
        y="Applications",
        color="Family Status",
        text="Applications",
        title="Applications by Family Status",
        labels={
            "Family Status": "Family Status",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    status_risk = family_risk.reset_index()

    status_risk.columns = [
        "Family Status",
        "Default Rate"
    ]

    fig = px.bar(
        status_risk,
        x="Family Status",
        y="Default Rate",
        color="Family Status",
        text="Default Rate",
        title="Default Rate by Family Status",
        labels={
            "Family Status": "Family Status",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Income vs Family Size
st.subheader("💰 Income vs Family Size")

income_family = (
    df.groupby("CNT_FAM_MEMBERS")["AMT_INCOME_TOTAL"]
    .mean()
    .reset_index()
)

income_family.columns = [
    "Family Size",
    "Average Income"
]

fig = px.bar(
    income_family,
    x="Family Size",
    y="Average Income",
    color="Family Size",
    text="Average Income",
    title="Average Income by Family Size",
    labels={
        "Family Size": "Number of Family Members",
        "Average Income": "Average Income"
    }
)

fig.update_traces(texttemplate="%{text:,.0f}")

st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_child_risk = child_risk.loc[
    child_risk["Default Rate"].idxmax(),
    "Children"
]

highest_family_risk = family_size_risk.loc[
    family_size_risk["Default Rate"].idxmax(),
    "Family Size"
]

st.markdown(f"""
- **Average Children:** {df["CNT_CHILDREN"].mean():.2f}
- **Average Family Size:** {df["CNT_FAM_MEMBERS"].mean():.2f}
- **Highest Risk Family Status:** {family_risk.idxmax()}
- **Highest Risk Children Group:** {highest_child_risk} children
- **Highest Risk Family Size:** {highest_family_risk} members
""")