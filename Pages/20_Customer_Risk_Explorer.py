import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Customer Risk Explorer",
    page_icon="🔍",
    layout="wide"
)

df = pd.read_csv("data/application_train.csv", encoding="latin1")

# Derived features
df["AGE"] = df["DAYS_BIRTH"].abs() / 365
df["EMPLOYMENT_YEARS"] = (
    df["DAYS_EMPLOYED"].replace(365243, float("nan")).abs() / 365
)

df["CREDIT_INCOME_RATIO"] = (
    df["AMT_CREDIT"] /
    df["AMT_INCOME_TOTAL"].replace(0, float("nan"))
)

df["ANNUITY_INCOME_RATIO"] = (
    df["AMT_ANNUITY"] /
    df["AMT_INCOME_TOTAL"].replace(0, float("nan"))
)

df["CREDIT_GOODS_RATIO"] = (
    df["AMT_CREDIT"] /
    df["AMT_GOODS_PRICE"].replace(0, float("nan"))
)

df["AVG_EXTERNAL_SCORE"] = df[
    ["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]
].mean(axis=1)

st.title("🔍 Customer Risk Explorer")
st.caption("Search and explore individual customer risk profiles.")

# Search
customer_id = st.text_input(
    "🔎 Search Customer ID",
    placeholder="Enter SK_ID_CURR"
)

# Filters
c1, c2, c3, c4 = st.columns(4)

with c1:
    target = st.selectbox(
        "TARGET",
        ["All", "Non-Default", "Default"]
    )

with c2:
    gender = st.selectbox(
        "Gender",
        ["All"] + sorted(df["CODE_GENDER"].dropna().unique().tolist())
    )

with c3:
    income_type = st.selectbox(
        "Income Type",
        ["All"] + sorted(df["NAME_INCOME_TYPE"].dropna().unique().tolist())
    )

with c4:
    contract = st.selectbox(
        "Contract Type",
        ["All"] + sorted(df["NAME_CONTRACT_TYPE"].dropna().unique().tolist())
    )

# Apply filters
filtered = df.copy()

if target != "All":
    filtered = filtered[
        filtered["TARGET"] == (1 if target == "Default" else 0)
    ]

if gender != "All":
    filtered = filtered[filtered["CODE_GENDER"] == gender]

if income_type != "All":
    filtered = filtered[
        filtered["NAME_INCOME_TYPE"] == income_type
    ]

if contract != "All":
    filtered = filtered[
        filtered["NAME_CONTRACT_TYPE"] == contract
    ]

# Customer search
if customer_id:
    try:
        filtered = filtered[
            filtered["SK_ID_CURR"] == int(customer_id)
        ]
    except ValueError:
        st.warning("Please enter a valid Customer ID.")

st.divider()

st.metric(
    "Customers Found",
    f"{len(filtered):,}"
)

# Customer profile
if len(filtered) == 1:

    customer = filtered.iloc[0]

    st.subheader("👤 Customer Risk Profile")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Customer ID", int(customer["SK_ID_CURR"]))

    c2.metric(
        "Risk Status",
        "🔴 Default" if customer["TARGET"] == 1 else "🟢 Non-Default"
    )

    c3.metric("Age", f"{customer['AGE']:.1f} Years")

    c4.metric(
        "Gender",
        customer["CODE_GENDER"]
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 💰 Financial")
        st.write(
            f"**Income:** {customer['AMT_INCOME_TOTAL']:,.0f}"
        )
        st.write(
            f"**Credit:** {customer['AMT_CREDIT']:,.0f}"
        )
        st.write(
            f"**Annuity:** {customer['AMT_ANNUITY']:,.0f}"
        )

    with c2:
        st.markdown("### 👨‍👩‍👧 Personal")
        st.write(
            f"**Education:** {customer['NAME_EDUCATION_TYPE']}"
        )
        st.write(
            f"**Occupation:** {customer['OCCUPATION_TYPE']}"
        )
        st.write(
            f"**Family Status:** {customer['NAME_FAMILY_STATUS']}"
        )
        st.write(
            f"**Children:** {customer['CNT_CHILDREN']}"
        )

    with c3:
        st.markdown("### 🏠 Other Details")
        st.write(
            f"**Housing:** {customer['NAME_HOUSING_TYPE']}"
        )
        st.write(
            f"**Car:** {customer['FLAG_OWN_CAR']}"
        )
        st.write(
            f"**Property:** {customer['FLAG_OWN_REALTY']}"
        )
        st.write(
            f"**Employment:** {customer['EMPLOYMENT_YEARS']:.1f} Years"
        )

    st.divider()

    st.subheader("⚠️ Calculated Risk Indicators")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Credit / Income",
        f"{customer['CREDIT_INCOME_RATIO']:.2f}"
    )

    c2.metric(
        "Annuity / Income",
        f"{customer['ANNUITY_INCOME_RATIO']:.2f}"
    )

    c3.metric(
        "Credit / Goods",
        f"{customer['CREDIT_GOODS_RATIO']:.2f}"
    )

    c4.metric(
        "Avg External Score",
        f"{customer['AVG_EXTERNAL_SCORE']:.2f}"
    )

elif len(filtered) > 1:

    st.subheader("📋 Matching Customers")

    display_columns = [
        "SK_ID_CURR",
        "TARGET",
        "CODE_GENDER",
        "AGE",
        "AMT_INCOME_TOTAL",
        "AMT_CREDIT",
        "AMT_ANNUITY",
        "NAME_EDUCATION_TYPE",
        "NAME_INCOME_TYPE",
        "NAME_CONTRACT_TYPE"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No customers match the selected filters.")