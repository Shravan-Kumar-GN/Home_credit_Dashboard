import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Age Analysis",
    page_icon="🎂",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Age calculation
df["AGE"] = abs(df["DAYS_BIRTH"]) / 365

# Age groups
bins = [18, 25, 30, 35, 40, 45, 50, 55, 60, 100]
labels = [
    "18–25", "26–30", "31–35", "36–40", "41–45",
    "46–50", "51–55", "56–60", "61+"
]

df["AGE_GROUP"] = pd.cut(
    df["AGE"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

# Sidebar
st.sidebar.header("🎂 Age Filters")

age_range = st.sidebar.slider(
    "Age Range",
    int(df["AGE"].min()),
    int(df["AGE"].max()),
    (18, int(df["AGE"].max()))
)

filtered = df[df["AGE"].between(*age_range)]

# Header
st.title("🎂 Age & Credit Risk Analysis")
st.caption("Analyze applicant age patterns and their relationship with default risk.")

# KPI
age_risk = (
    filtered.groupby("AGE_GROUP", observed=True)["TARGET"]
    .mean()
    .mul(100)
)

highest_risk_group = age_risk.idxmax()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Average Age", f"{filtered['AGE'].mean():.1f} Years")
c2.metric("Youngest Customer", f"{filtered['AGE'].min():.0f} Years")
c3.metric("Oldest Customer", f"{filtered['AGE'].max():.0f} Years")
c4.metric("Highest Risk Group", highest_risk_group)

st.divider()

# Age Distribution
st.subheader("📊 Age Distribution")

fig = px.histogram(
    filtered,
    x="AGE",
    nbins=40,
    title="Applicant Age Distribution",
    labels={"AGE": "Age (Years)", "count": "Number of Customers"}
)

fig.update_layout(
    xaxis_title="Age (Years)",
    yaxis_title="Number of Customers"
)

st.plotly_chart(fig, use_container_width=True)

# Age Group + Default Rate
c1, c2 = st.columns(2)

with c1:
    age_group = (
        filtered["AGE_GROUP"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    age_group.columns = ["Age Group", "Applications"]

    fig = px.bar(
        age_group,
        x="Age Group",
        y="Applications",
        color="Age Group",
        text="Applications",
        title="Applications by Age Group",
        labels={
            "Age Group": "Age Group",
            "Applications": "Number of Applications"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    risk = (
        filtered.groupby("AGE_GROUP", observed=True)["TARGET"]
        .mean()
        .mul(100)
        .reset_index()
    )

    risk.columns = ["Age Group", "Default Rate"]

    fig = px.bar(
        risk,
        x="Age Group",
        y="Default Rate",
        color="Age Group",
        text="Default Rate",
        title="Default Rate by Age Group",
        labels={
            "Age Group": "Age Group",
            "Default Rate": "Default Rate (%)"
        }
    )

    fig.update_traces(texttemplate="%{text:.2f}%")

    st.plotly_chart(fig, use_container_width=True)

# Default Rate by Age
st.subheader("📈 Default Rate by Age")

age_risk = (
    filtered.groupby("AGE")["TARGET"]
    .mean()
    .mul(100)
    .reset_index()
)

fig = px.line(
    age_risk,
    x="AGE",
    y="TARGET",
    title="Default Rate by Age",
    labels={
        "AGE": "Age (Years)",
        "TARGET": "Default Rate (%)"
    }
)

fig.update_layout(
    xaxis_title="Age (Years)",
    yaxis_title="Default Rate (%)"
)

st.plotly_chart(fig, use_container_width=True)

# Credit & Income by Age
c1, c2 = st.columns(2)

with c1:
    fig = px.scatter(
        filtered,
        x="AGE",
        y="AMT_CREDIT",
        color="TARGET",
        title="Credit Amount by Age",
        labels={
            "AGE": "Age (Years)",
            "AMT_CREDIT": "Credit Amount",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.scatter(
        filtered,
        x="AGE",
        y="AMT_INCOME_TOTAL",
        color="TARGET",
        title="Income by Age",
        labels={
            "AGE": "Age (Years)",
            "AMT_INCOME_TOTAL": "Income",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk_rate = age_risk["TARGET"].max()

st.markdown(f"""
- **Average Applicant Age:** {filtered["AGE"].mean():.1f} years
- **Youngest Customer:** {filtered["AGE"].min():.0f} years
- **Oldest Customer:** {filtered["AGE"].max():.0f} years
- **Highest Risk Age Group:** {highest_risk_group}
- **Highest Risk Default Rate:** {highest_risk_rate:.2f}%
""")