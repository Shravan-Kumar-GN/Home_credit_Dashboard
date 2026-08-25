def calculate_kpis(df):
    return {
        "customers": len(df),
        "default_rate": df["TARGET"].mean() * 100,
        "avg_income": df["AMT_INCOME_TOTAL"].mean(),
        "avg_credit": df["AMT_CREDIT"].mean(),
        "avg_annuity": df["AMT_ANNUITY"].mean(),
    }