import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="External Credit Scores",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

scores = [
    "EXT_SOURCE_1",
    "EXT_SOURCE_2",
    "EXT_SOURCE_3"
]

# Average External Score
df["AVG_EXTERNAL_SCORE"] = df[scores].mean(axis=1)

st.title("📊 External Credit Score Analysis")
st.caption("Analyze external credit scores and their relationship with default risk.")

# KPIs
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Avg EXT_SOURCE_1",
    f"{df['EXT_SOURCE_1'].mean():.2f}"
)

c2.metric(
    "Avg EXT_SOURCE_2",
    f"{df['EXT_SOURCE_2'].mean():.2f}"
)

c3.metric(
    "Avg EXT_SOURCE_3",
    f"{df['EXT_SOURCE_3'].mean():.2f}"
)

c4.metric(
    "Missing Score Records",
    f"{df[scores].isna().any(axis=1).sum():,}"
)

st.divider()

# Score Distributions
st.subheader("📈 External Score Distributions")

c1, c2, c3 = st.columns(3)

for col, source in zip(
    [c1, c2, c3],
    scores
):
    with col:
        fig = px.histogram(
            df,
            x=source,
            nbins=30,
            title=source,
            labels={
                source: "External Credit Score",
                "count": "Number of Customers"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# Scores by TARGET
st.subheader("⚠️ External Scores by Default Status")

score_data = df.copy()

score_data["TARGET"] = score_data["TARGET"].map({
    0: "Non-Default",
    1: "Default"
})

fig = px.box(
    score_data,
    x="TARGET",
    y="AVG_EXTERNAL_SCORE",
    color="TARGET",
    title="Average External Score by TARGET",
    labels={
        "TARGET": "Default Status",
        "AVG_EXTERNAL_SCORE": "Average External Credit Score"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Score Relationships
c1, c2 = st.columns(2)

with c1:

    fig = px.scatter(
        df.sample(min(10000, len(df))),
        x="EXT_SOURCE_1",
        y="EXT_SOURCE_2",
        color="TARGET",
        title="EXT_SOURCE_1 vs EXT_SOURCE_2",
        labels={
            "EXT_SOURCE_1": "External Score 1",
            "EXT_SOURCE_2": "External Score 2",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with c2:

    fig = px.scatter(
        df.sample(min(10000, len(df))),
        x="EXT_SOURCE_2",
        y="EXT_SOURCE_3",
        color="TARGET",
        title="EXT_SOURCE_2 vs EXT_SOURCE_3",
        labels={
            "EXT_SOURCE_2": "External Score 2",
            "EXT_SOURCE_3": "External Score 3",
            "TARGET": "Default Status"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Default Rate by Score Group
st.subheader("🎯 Default Rate by External Score")

df["SCORE_GROUP"] = pd.qcut(
    df["AVG_EXTERNAL_SCORE"],
    4,
    labels=[
        "Low Score",
        "Medium-Low",
        "Medium-High",
        "High Score"
    ],
    duplicates="drop"
)

score_risk = (
    df.groupby("SCORE_GROUP", observed=True)["TARGET"]
    .mean()
    .mul(100)
    .reset_index()
)

score_risk.columns = [
    "Score Group",
    "Default Rate"
]

fig = px.bar(
    score_risk,
    x="Score Group",
    y="Default Rate",
    color="Score Group",
    text="Default Rate",
    title="Default Rate by Average External Score",
    labels={
        "Score Group": "External Score Group",
        "Default Rate": "Default Rate (%)"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}%"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Comparison Table
st.subheader("📋 External Score Comparison")

comparison = df.groupby("TARGET")[scores].mean().reset_index()

comparison["TARGET"] = comparison["TARGET"].map({
    0: "Non-Default",
    1: "Default"
})

st.dataframe(
    comparison.style.format({
        "EXT_SOURCE_1": "{:.2f}",
        "EXT_SOURCE_2": "{:.2f}",
        "EXT_SOURCE_3": "{:.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

# Insights
st.divider()

st.subheader("💡 Key Insights")

highest_risk_group = score_risk.loc[
    score_risk["Default Rate"].idxmax(),
    "Score Group"
]

lowest_risk_group = score_risk.loc[
    score_risk["Default Rate"].idxmin(),
    "Score Group"
]

st.markdown(f"""
- **Average External Score:** {df["AVG_EXTERNAL_SCORE"].mean():.2f}
- **Highest Risk Score Group:** {highest_risk_group}
- **Lowest Risk Score Group:** {lowest_risk_group}
- **Missing External Score Records:** {df[scores].isna().any(axis=1).sum():,}
""")