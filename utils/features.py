import pandas as pd
import numpy as np


def create_age(df):
    df = df.copy()

    if "DAYS_BIRTH" in df.columns:
        df["AGE_YEARS"] = (
            df["DAYS_BIRTH"].abs() / 365.25
        ).round(1)

    return df


def create_employment_years(df):
    df = df.copy()

    if "DAYS_EMPLOYED" in df.columns:
        valid_employment = df["DAYS_EMPLOYED"].abs()

        df["EMPLOYMENT_YEARS"] = (
            valid_employment / 365.25
        ).round(1)

    return df


def create_credit_income_ratio(df):
    df = df.copy()

    if (
        "AMT_CREDIT" in df.columns
        and "AMT_INCOME_TOTAL" in df.columns
    ):
        income = df["AMT_INCOME_TOTAL"].replace(
            0,
            np.nan
        )

        df["CREDIT_INCOME_RATIO"] = (
            df["AMT_CREDIT"] / income
        )

        df["CREDIT_INCOME_RATIO"] = (
            df["CREDIT_INCOME_RATIO"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(3)
        )

    return df


def create_annuity_income_ratio(df):
    df = df.copy()

    if (
        "AMT_ANNUITY" in df.columns
        and "AMT_INCOME_TOTAL" in df.columns
    ):
        income = df["AMT_INCOME_TOTAL"].replace(
            0,
            np.nan
        )

        df["ANNUITY_INCOME_RATIO"] = (
            df["AMT_ANNUITY"] / income
        )

        df["ANNUITY_INCOME_RATIO"] = (
            df["ANNUITY_INCOME_RATIO"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(3)
        )

    return df


def create_credit_goods_ratio(df):
    df = df.copy()

    if (
        "AMT_CREDIT" in df.columns
        and "AMT_GOODS_PRICE" in df.columns
    ):
        goods_price = df[
            "AMT_GOODS_PRICE"
        ].replace(
            0,
            np.nan
        )

        df["CREDIT_GOODS_RATIO"] = (
            df["AMT_CREDIT"] / goods_price
        )

        df["CREDIT_GOODS_RATIO"] = (
            df["CREDIT_GOODS_RATIO"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(3)
        )

    return df


def create_average_external_score(df):
    df = df.copy()

    score_columns = [
        "EXT_SOURCE_1",
        "EXT_SOURCE_2",
        "EXT_SOURCE_3"
    ]

    existing_columns = [
        column
        for column in score_columns
        if column in df.columns
    ]

    if existing_columns:
        df["AVERAGE_EXTERNAL_SCORE"] = (
            df[existing_columns]
            .mean(axis=1)
            .round(3)
        )

    return df


def create_age_group(df):
    df = df.copy()

    if "AGE_YEARS" not in df.columns:
        return df

    bins = [
        0,
        25,
        30,
        35,
        40,
        45,
        50,
        55,
        60,
        np.inf
    ]

    labels = [
        "18-25",
        "26-30",
        "31-35",
        "36-40",
        "41-45",
        "46-50",
        "51-55",
        "56-60",
        "61+"
    ]

    df["AGE_GROUP"] = pd.cut(
        df["AGE_YEARS"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    return df


def create_income_group(df):
    df = df.copy()

    if "AMT_INCOME_TOTAL" not in df.columns:
        return df

    bins = [
        0,
        50000,
        100000,
        150000,
        200000,
        300000,
        500000,
        np.inf
    ]

    labels = [
        "Below 50K",
        "50K-100K",
        "100K-150K",
        "150K-200K",
        "200K-300K",
        "300K-500K",
        "Above 500K"
    ]

    df["INCOME_GROUP"] = pd.cut(
        df["AMT_INCOME_TOTAL"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    return df


def create_credit_group(df):
    df = df.copy()

    if "AMT_CREDIT" not in df.columns:
        return df

    bins = [
        0,
        100000,
        300000,
        500000,
        700000,
        1000000,
        np.inf
    ]

    labels = [
        "Below 100K",
        "100K-300K",
        "300K-500K",
        "500K-700K",
        "700K-1M",
        "Above 1M"
    ]

    df["CREDIT_GROUP"] = pd.cut(
        df["AMT_CREDIT"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    return df


def create_credit_income_risk_group(df):
    df = df.copy()

    if "CREDIT_INCOME_RATIO" not in df.columns:
        return df

    conditions = [
        df["CREDIT_INCOME_RATIO"] < 2,
        (
            (df["CREDIT_INCOME_RATIO"] >= 2)
            & (df["CREDIT_INCOME_RATIO"] < 4)
        ),
        (
            (df["CREDIT_INCOME_RATIO"] >= 4)
            & (df["CREDIT_INCOME_RATIO"] < 6)
        ),
        df["CREDIT_INCOME_RATIO"] >= 6
    ]

    choices = [
        "Low",
        "Moderate",
        "High",
        "Very High"
    ]

    df["CREDIT_INCOME_RISK"] = np.select(
        conditions,
        choices,
        default="Unknown"
    )

    return df


def create_annuity_burden_group(df):
    df = df.copy()

    if "ANNUITY_INCOME_RATIO" not in df.columns:
        return df

    conditions = [
        df["ANNUITY_INCOME_RATIO"] < 0.20,
        (
            (df["ANNUITY_INCOME_RATIO"] >= 0.20)
            & (df["ANNUITY_INCOME_RATIO"] < 0.30)
        ),
        (
            (df["ANNUITY_INCOME_RATIO"] >= 0.30)
            & (df["ANNUITY_INCOME_RATIO"] < 0.40)
        ),
        df["ANNUITY_INCOME_RATIO"] >= 0.40
    ]

    choices = [
        "Low Repayment Burden",
        "Medium Repayment Burden",
        "High Repayment Burden",
        "Very High Repayment Burden"
    ]

    df["ANNUITY_BURDEN_GROUP"] = np.select(
        conditions,
        choices,
        default="Unknown"
    )

    return df


def create_external_score_group(df):
    df = df.copy()

    if "AVERAGE_EXTERNAL_SCORE" not in df.columns:
        return df

    conditions = [
        df["AVERAGE_EXTERNAL_SCORE"] < 0.30,
        (
            (df["AVERAGE_EXTERNAL_SCORE"] >= 0.30)
            & (df["AVERAGE_EXTERNAL_SCORE"] < 0.50)
        ),
        (
            (df["AVERAGE_EXTERNAL_SCORE"] >= 0.50)
            & (df["AVERAGE_EXTERNAL_SCORE"] < 0.70)
        ),
        df["AVERAGE_EXTERNAL_SCORE"] >= 0.70
    ]

    choices = [
        "Very Low",
        "Low",
        "Medium",
        "High"
    ]

    df["EXTERNAL_SCORE_GROUP"] = np.select(
        conditions,
        choices,
        default="Unknown"
    )

    return df


def create_employment_group(df):
    df = df.copy()

    if "EMPLOYMENT_YEARS" not in df.columns:
        return df

    bins = [
        -np.inf,
        1,
        5,
        10,
        20,
        np.inf
    ]

    labels = [
        "Less than 1 Year",
        "1-5 Years",
        "5-10 Years",
        "10-20 Years",
        "20+ Years"
    ]

    df["EMPLOYMENT_GROUP"] = pd.cut(
        df["EMPLOYMENT_YEARS"],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    return df


def create_income_per_family_member(df):
    df = df.copy()

    if (
        "AMT_INCOME_TOTAL" in df.columns
        and "CNT_FAM_MEMBERS" in df.columns
    ):
        family = df["CNT_FAM_MEMBERS"].replace(
            0,
            np.nan
        )

        df["INCOME_PER_FAMILY_MEMBER"] = (
            df["AMT_INCOME_TOTAL"] / family
        )

        df["INCOME_PER_FAMILY_MEMBER"] = (
            df["INCOME_PER_FAMILY_MEMBER"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(2)
        )

    return df


def create_income_per_child(df):
    df = df.copy()

    if (
        "AMT_INCOME_TOTAL" in df.columns
        and "CNT_CHILDREN" in df.columns
    ):
        children = df["CNT_CHILDREN"].replace(
            0,
            np.nan
        )

        df["INCOME_PER_CHILD"] = (
            df["AMT_INCOME_TOTAL"] / children
        )

        df["INCOME_PER_CHILD"] = (
            df["INCOME_PER_CHILD"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(2)
        )

    return df


def create_credit_per_family_member(df):
    df = df.copy()

    if (
        "AMT_CREDIT" in df.columns
        and "CNT_FAM_MEMBERS" in df.columns
    ):
        family = df["CNT_FAM_MEMBERS"].replace(
            0,
            np.nan
        )

        df["CREDIT_PER_FAMILY_MEMBER"] = (
            df["AMT_CREDIT"] / family
        )

        df["CREDIT_PER_FAMILY_MEMBER"] = (
            df["CREDIT_PER_FAMILY_MEMBER"]
            .replace(
                [np.inf, -np.inf],
                np.nan
            )
            .round(2)
        )

    return df


def create_all_features(df):
    if df is None:
        return pd.DataFrame()

    if df.empty:
        return df.copy()

    df = df.copy()

    df = create_age(df)
    df = create_employment_years(df)
    df = create_credit_income_ratio(df)
    df = create_annuity_income_ratio(df)
    df = create_credit_goods_ratio(df)
    df = create_average_external_score(df)
    df = create_age_group(df)
    df = create_income_group(df)
    df = create_credit_group(df)
    df = create_credit_income_risk_group(df)
    df = create_annuity_burden_group(df)
    df = create_external_score_group(df)
    df = create_employment_group(df)
    df = create_income_per_family_member(df)
    df = create_income_per_child(df)
    df = create_credit_per_family_member(df)

    return df