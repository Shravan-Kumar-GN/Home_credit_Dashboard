def clean_data(df):
    df = df.copy()
    df["DAYS_EMPLOYED"] = df["DAYS_EMPLOYED"].replace(365243, float("nan"))
    return df


def add_features(df):
    df = df.copy()

    df["AGE"] = df["DAYS_BIRTH"].abs() / 365.25
    df["EMPLOYMENT_YEARS"] = df["DAYS_EMPLOYED"].abs() / 365.25

    return df