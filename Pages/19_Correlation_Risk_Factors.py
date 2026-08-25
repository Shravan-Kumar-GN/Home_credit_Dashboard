import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Correlation & Risk Factors",
    page_icon="📈",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

st.title("📈 Correlation & Risk Factor Analysis")
st.caption("Explore numerical relationships and factors associated with loan default.")

# Important numerical features
features = [
    "TARGET",
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AMT_GOODS_PRICE",
    "DAYS_BIRTH",
    "DAYS_EMPLOYED",
    "EXT_SOURCE_1",
    "EXT_SOURCE_2",
    "EXT_SOURCE_3",
    "CNT_CHILDREN",
    "CNT_FAM_MEMBERS"
]

data = df[features].apply(pd.to_numeric, errors="coerce")

# Correlation
corr = data.corr()

target_corr = (
    corr["TARGET"]
    .drop("TARGET")
    .sort_values()
)

# KPIs
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Strongest Positive Risk Factor",
    target_corr.idxmax()
)

c2.metric(
    "Strongest Negative Risk Factor",
    target_corr.idxmin()
)

c3.metric(
    "Positive Correlation",
    f"{target_corr.max():.3f}"
)

c4.metric(
    "Negative Correlation",
    f"{target_corr.min():.3f}"
)

st.divider()

# Correlation Heatmap
st.subheader("🔥 Correlation Heatmap")

fig = px.imshow(
    corr,
    text_auto=".2f",
    aspect="auto",
    title="Correlation Between Key Numerical Features",
    labels={
        "x": "Features",
        "y": "Features",
        "color": "Correlation"
    }
)

st.plotly_chart(fig, use_container_width=True)

# TARGET Correlation
st.subheader("🎯 Correlation with TARGET")

target_data = (
    target_corr
    .reset_index()
)

target_data.columns = [
    "Feature",
    "Correlation"
]

fig = px.bar(
    target_data,
    x="Correlation",
    y="Feature",
    color="Correlation",
    orientation="h",
    text="Correlation",
    title="Feature Correlation with Default TARGET",
    labels={
        "Feature": "Feature",
        "Correlation": "Correlation with TARGET"
    }
)

fig.update_traces(
    texttemplate="%{text:.3f}"
)

st.plotly_chart(fig, use_container_width=True)

# Top correlations
c1, c2 = st.columns(2)

with c1:

    positive = (
        target_corr
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    positive.columns = [
        "Feature",
        "Correlation"
    ]

    fig = px.bar(
        positive,
        x="Feature",
        y="Correlation",
        color="Feature",
        text="Correlation",
        title="Top Positive Correlations",
        labels={
            "Feature": "Feature",
            "Correlation": "Correlation"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.3f}"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    negative = (
        target_corr
        .sort_values()
        .head(5)
        .reset_index()
    )

    negative.columns = [
        "Feature",
        "Correlation"
    ]

    fig = px.bar(
        negative,
        x="Feature",
        y="Correlation",
        color="Feature",
        text="Correlation",
        title="Top Negative Correlations",
        labels={
            "Feature": "Feature",
            "Correlation": "Correlation"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.3f}"
    )

    st.plotly_chart(fig, use_container_width=True)

# Credit vs Income
st.subheader("💰 Credit vs Income")

sample = df.sample(
    min(10000, len(df)),
    random_state=42
)

fig = px.scatter(
    sample,
    x="AMT_INCOME_TOTAL",
    y="AMT_CREDIT",
    color="TARGET",
    opacity=0.6,
    title="Credit Amount vs Customer Income",
    labels={
        "AMT_INCOME_TOTAL": "Total Income",
        "AMT_CREDIT": "Credit Amount",
        "TARGET": "Default Status"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# External Score vs TARGET
st.subheader("📊 External Score vs TARGET")

score_data = (
    df.groupby("TARGET")[
        ["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]
    ]
    .mean()
    .reset_index()
)

score_data["TARGET"] = score_data["TARGET"].map({
    0: "Non-Default",
    1: "Default"
})

score_long = score_data.melt(
    id_vars="TARGET",
    var_name="External Score",
    value_name="Average Score"
)

fig = px.bar(
    score_long,
    x="External Score",
    y="Average Score",
    color="TARGET",
    barmode="group",
    text="Average Score",
    title="Average External Scores by TARGET",
    labels={
        "External Score": "External Credit Score",
        "Average Score": "Average Score",
        "TARGET": "Customer Type"
    }
)

fig.update_traces(
    texttemplate="%{text:.2f}"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Risk Factors
st.divider()

st.subheader("⚠️ Important Risk Factors")

st.markdown("""
- **External Credit Scores:** Lower scores are generally associated with higher default risk.
- **Credit-to-Income Ratio:** Higher loan amounts relative to income may indicate greater repayment pressure.
- **Annuity-to-Income Ratio:** Higher repayment burden can indicate increased financial risk.
- **Age:** Age-related patterns can be explored through the correlation and demographic pages.
- **Employment:** Employment history can provide additional information about customer stability.
""")

# Insights
st.divider()

st.subheader("💡 Key Insights")

st.markdown(f"""
- **Strongest Positive Correlation with TARGET:** {target_corr.idxmax()} ({target_corr.max():.3f})
- **Strongest Negative Correlation with TARGET:** {target_corr.idxmin()} ({target_corr.min():.3f})
- **Most Relevant External Score:** Compare EXT_SOURCE_1, EXT_SOURCE_2 and EXT_SOURCE_3 above.
- **Correlation indicates association, not causation.**
""")