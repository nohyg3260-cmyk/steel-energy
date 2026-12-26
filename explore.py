import pandas as pd


df = pd.read_csv("Steel_industry_data.csv")

print(df.shape)
print(df.head())
df.info()
print(df.describe())
print(df["Load_Type"].value_counts())
print(df["WeekStatus"].value_counts())

#df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y %H:%M")
#df["hour"] = df["date"].dt.hour
#df["month"] = df["date"].dt.month
#midnight = (df["date"].dt.hour == 0) & (dt["date"].dt.minitue == 0)
#df.loc[midnight, "date"] += pd.Timedelta(days=1)
#df["date"] -= pd.Timedelta(mintues=15)

#print(df["date"].is_monotonic_increasing)
#print(df["date"].duplicated().sum())
#print(df[df["Usage_kWh"] == 0])
#print(df.head())
#print(df["date"].iloc[90:100])