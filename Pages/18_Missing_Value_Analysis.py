import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Missing Value Analysis",
    page_icon="🔎",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("🔎 Missing Value Analysis")
st.caption("Identify missing data and assess overall dataset quality.")

# Missing value calculations
missing = df.isna().sum()
missing_pct = (missing / len(df) * 100)

missing_df = pd.DataFrame({
    "Column": missing.index,
    "Missing Count": missing.values,
    "Missing %": missing_pct.values,
    "Data Type": df.dtypes.astype(str).values
})

missing_df = missing_df[
    missing_df["Missing Count"] > 0
].sort_values(
    "Missing Count",
    ascending=False
)

# KPIs
c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Rows", f"{len(df):,}")
c2.metric("Total Columns", f"{df.shape[1]:,}")
c3.metric("Missing Values", f"{missing.sum():,}")
c4.metric("Columns with Missing", f"{(missing > 0).sum():,}")
c5.metric(
    "Columns >50% Missing",
    f"{(missing_pct > 50).sum():,}"
)

st.divider()

# Top Missing Columns
st.subheader("📊 Top 20 Columns with Missing Values")

top_missing = missing_df.head(20)

fig = px.bar(
    top_missing,
    x="Missing Count",
    y="Column",
    color="Missing %",
    orientation="h",
    text="Missing Count",
    title="Top 20 Columns by Missing Values",
    labels={
        "Column": "Column Name",
        "Missing Count": "Number of Missing Values",
        "Missing %": "Missing Percentage (%)"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Missing Percentage
st.subheader("📈 Missing Percentage by Column")

top_pct = missing_df.sort_values(
    "Missing %",
    ascending=False
).head(20)

fig = px.bar(
    top_pct,
    x="Missing %",
    y="Column",
    color="Missing %",
    orientation="h",
    text="Missing %",
    title="Top 20 Columns by Missing Percentage",
    labels={
        "Column": "Column Name",
        "Missing %": "Missing Percentage (%)"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}%"
)

st.plotly_chart(fig, use_container_width=True)

# Data Type Analysis
st.subheader("🧩 Missing Values by Data Type")

dtype_missing = (
    missing_df.groupby("Data Type")["Missing Count"]
    .sum()
    .reset_index()
)

fig = px.bar(
    dtype_missing,
    x="Data Type",
    y="Missing Count",
    color="Data Type",
    text="Missing Count",
    title="Missing Values by Data Type",
    labels={
        "Data Type": "Data Type",
        "Missing Count": "Missing Values"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Table
st.subheader("📋 Missing Value Details")

st.dataframe(
    missing_df.style.format({
        "Missing Count": "{:,}",
        "Missing %": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

# Insights
st.divider()

st.subheader("💡 Key Insights")

if not missing_df.empty:

    highest_missing = missing_df.iloc[0]["Column"]

    highest_missing_pct = missing_df.iloc[0]["Missing %"]

    st.markdown(f"""
    - **Total Missing Values:** {missing.sum():,}
    - **Columns with Missing Data:** {(missing > 0).sum():,}
    - **Highest Missing Column:** {highest_missing}
    - **Highest Missing Percentage:** {highest_missing_pct:.2f}%
    - **Columns with More Than 50% Missing:** {(missing_pct > 50).sum():,}
    """)

else:
    st.success("No missing values found in the dataset.")