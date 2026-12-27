from load_data import load_data
import matplotlib.pyplot as plt

df = load_data("Steel_industry_data.csv")

"""by_hour = df.groupby("hour")["Usage_kWh"].mean().round(1)
by_load = df.groupby("Load_Type")["Usage_kWh"].agg(["sum", "mean", "count"])
by_load["share"] = (by_load["sum"] / by_load["sum"].sum() * 100).round(1)
table = df.groupby(["hour", "WeekStatus"])["Usage_kWh"].mean().unstack().round(1)
by_month = df.groupby("month")["Usage_kWh"].mean().round(1)


fig, ax = plt.subplots()

ax.plot(table.index, table["Weekday"], label="Weekday")
ax.plot(table.index, table["Weekend"], label="Weekend")
ax.legend()      # plot을 다 부른 뒤에
ax.set_title("Average Steel Industry Energy Usage Weekday vs Weekend")
ax.set_xlabel("Hour")
ax.set_ylabel("Average usage (kWh per 15 min)")
fig.savefig("daily_pattern.png", dpi=150)
plt.show()


fig, ax = plt.subplots()
ax.bar(by_month.index, by_month)
ax.set_xticks(range(1, 13))
ax.set_xlabel("Month")
ax.set_ylabel("Average Usage (kWh)")
ax.set_title("Average Steel Industry Energy Usage by Month")
fig.tight_layout()
fig.savefig("Month_pattern.png", dpi=150)
plt.show()

"""
daily = df.groupby(["month", df["date"].dt.date])["Usage_kWh"].sum().reset_index()
daily["running"] = daily["Usage_kWh"] > 1000

print(daily.groupby("month")["running"].sum())
print(daily[daily["running"]].groupby("month")["Usage_kWh"].mean().round(0))

weekend = df.groupby(["hour", "Day_of_week"])["Usage_kWh"].mean().unstack().round(0)
print(weekend)

fig, ax = plt.subplots()

ax.plot(weekend.index, weekend["Saturday"], label="Saturday")
ax.plot(weekend.index, weekend["Sunday"], label="Sunday")

ax.legend()      # plot을 다 부른 뒤에
ax.set_title("Average Steel Industry Energy Usage Weekday vs Weekend")
ax.set_xlabel("Hour")
ax.set_ylabel("Average usage (kWh per 15 min)")
fig.savefig("Saturday_vs_Sunday.png", dpi = 150)
plt.show()


late = df[(df["WeekStatus"] == "Weekday") & df["hour"].between(21, 23)]
print(late["Usage_kWh"].describe().round(1))


base = 4.5
excess = (late["Usage_kWh"] - base).clip(lower=0).sum()
total = df["Usage_kWh"].sum()
print(round(excess), round(excess / total * 100, 1))

print(df[df["hour"].between(2, 5)].groupby("month")["Usage_kWh"].mean())