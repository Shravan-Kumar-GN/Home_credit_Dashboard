import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Demographic Analysis",
    page_icon="👥",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Age
df["AGE"] = (-df["DAYS_BIRTH"] / 365.25).round(0)

# Sidebar Filters
st.sidebar.header("🔎 Demographic Filters")

gender = st.sidebar.multiselect(
    "Gender",
    df["CODE_GENDER"].dropna().unique()
)

family = st.sidebar.multiselect(
    "Family Status",
    df["NAME_FAMILY_STATUS"].dropna().unique()
)

education = st.sidebar.multiselect(
    "Education",
    df["NAME_EDUCATION_TYPE"].dropna().unique()
)

housing = st.sidebar.multiselect(
    "Housing Type",
    df["NAME_HOUSING_TYPE"].dropna().unique()
)

age_range = st.sidebar.slider(
    "Age",
    int(df["AGE"].min()),
    int(df["AGE"].max()),
    (int(df["AGE"].min()), int(df["AGE"].max()))
)

# Apply Filters
filtered = df[df["AGE"].between(*age_range)]

if gender:
    filtered = filtered[filtered["CODE_GENDER"].isin(gender)]

if family:
    filtered = filtered[filtered["NAME_FAMILY_STATUS"].isin(family)]

if education:
    filtered = filtered[filtered["NAME_EDUCATION_TYPE"].isin(education)]

if housing:
    filtered = filtered[filtered["NAME_HOUSING_TYPE"].isin(housing)]


# Header
st.title("👥 Customer Demographic Analysis")
st.caption("Explore applicant demographics and their relationship with default risk.")


# KPI Cards
c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Customers", f"{len(filtered):,}")
c2.metric("Average Age", f"{filtered['AGE'].mean():.1f} Years")
c3.metric("Male Customers", f"{(filtered['CODE_GENDER'] == 'M').sum():,}")
c4.metric("Female Customers", f"{(filtered['CODE_GENDER'] == 'F').sum():,}")
c5.metric("Average Family Size", f"{filtered['CNT_FAM_MEMBERS'].mean():.1f}")


st.divider()


# Gender
c1, c2 = st.columns(2)

with c1:

    gender_data = (
        filtered["CODE_GENDER"]
        .value_counts()
        .reset_index()
    )

    gender_data.columns = ["Gender", "Customers"]

    fig = px.bar(
        gender_data,
        x="Gender",
        y="Customers",
        color="Gender",
        text="Customers",
        title="Customers by Gender",
        labels={
            "Gender": "Gender",
            "Customers": "Number of Customers"
        }
    )

    fig.update_layout(
        xaxis_title="Gender",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(fig, use_container_width=True)


# Age Group
with c2:

    filtered["AGE_GROUP"] = pd.cut(
        filtered["AGE"],
        bins=[0, 25, 35, 45, 55, 65, 100],
        labels=["<25", "25–35", "36–45", "46–55", "56–65", "65+"]
    )

    age_data = (
        filtered["AGE_GROUP"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    age_data.columns = ["Age Group", "Customers"]

    fig = px.bar(
        age_data,
        x="Age Group",
        y="Customers",
        color="Age Group",
        text="Customers",
        title="Customers by Age Group",
        labels={
            "Age Group": "Age Group",
            "Customers": "Number of Customers"
        }
    )

    fig.update_layout(
        xaxis_title="Age Group",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(fig, use_container_width=True)


# Family Status
c1, c2 = st.columns(2)

with c1:

    family_data = (
        filtered["NAME_FAMILY_STATUS"]
        .value_counts()
        .reset_index()
    )

    family_data.columns = ["Family Status", "Customers"]

    fig = px.bar(
        family_data,
        x="Customers",
        y="Family Status",
        color="Family Status",
        orientation="h",
        text="Customers",
        title="Customers by Family Status",
        labels={
            "Family Status": "Family Status",
            "Customers": "Number of Customers"
        }
    )

    fig.update_layout(
        xaxis_title="Number of Customers",
        yaxis_title="Family Status"
    )

    st.plotly_chart(fig, use_container_width=True)


# Education
with c2:

    education_data = (
        filtered["NAME_EDUCATION_TYPE"]
        .value_counts()
        .reset_index()
    )

    education_data.columns = ["Education", "Customers"]

    fig = px.bar(
        education_data,
        x="Customers",
        y="Education",
        color="Education",
        orientation="h",
        text="Customers",
        title="Customers by Education",
        labels={
            "Education": "Education Level",
            "Customers": "Number of Customers"
        }
    )

    fig.update_layout(
        xaxis_title="Number of Customers",
        yaxis_title="Education Level"
    )

    st.plotly_chart(fig, use_container_width=True)


# Housing
housing_data = (
    filtered["NAME_HOUSING_TYPE"]
    .value_counts()
    .reset_index()
)

housing_data.columns = ["Housing Type", "Customers"]

fig = px.bar(
    housing_data,
    x="Housing Type",
    y="Customers",
    color="Housing Type",
    text="Customers",
    title="Customers by Housing Type",
    labels={
        "Housing Type": "Housing Type",
        "Customers": "Number of Customers"
    }
)

fig.update_layout(
    xaxis_title="Housing Type",
    yaxis_title="Number of Customers"
)

st.plotly_chart(fig, use_container_width=True)


# Default Rate
risk = (
    filtered.groupby("CODE_GENDER")["TARGET"]
    .mean()
    .mul(100)
    .reset_index()
)

fig = px.bar(
    risk,
    x="CODE_GENDER",
    y="TARGET",
    color="CODE_GENDER",
    text="TARGET",
    title="Default Rate by Gender",
    labels={
        "CODE_GENDER": "Gender",
        "TARGET": "Default Rate (%)"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}%"
)

fig.update_layout(
    xaxis_title="Gender",
    yaxis_title="Default Rate (%)"
)

st.plotly_chart(fig, use_container_width=True)


# Insights
st.divider()

st.subheader("💡 Key Insights")

top_gender = filtered["CODE_GENDER"].value_counts().index[0]
top_education = filtered["NAME_EDUCATION_TYPE"].value_counts().index[0]
top_housing = filtered["NAME_HOUSING_TYPE"].value_counts().index[0]

st.markdown(f"""
- **Largest Gender Group:** {top_gender}
- **Average Applicant Age:** {filtered["AGE"].mean():.1f} years
- **Most Common Education:** {top_education}
- **Most Common Housing Type:** {top_housing}
- **Average Family Size:** {filtered["CNT_FAM_MEMBERS"].mean():.1f}
""")