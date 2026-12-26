import pandas as pd


def load_data(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y %H:%M")
    midnight = (df["date"].dt.hour == 0) & (df["date"].dt.minute == 0)
    df.loc[midnight, "date"] += pd.Timedelta(days=1)
    df["date"] -= pd.Timedelta(minutes=15)
    df["hour"] = df["date"].dt.hour
    df["month"] = df["date"].dt.month
    return df
    

if __name__ == "__main__":
    df = load_data("Steel_industry_data.csv")
    assert df["date"].is_monotonic_increasing
    assert df.shape[0] == 35040
    assert df["date"].min() == pd.Timestamp("2018-01-01 00:00")
    assert sorted(df["hour"].value_counts().tolist()) == [1460 for _ in range(24)]
    assert (df["date"].dt.day_name() == df["Day_of_week"]).all() 