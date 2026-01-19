import pandas as pd

files=["api_data_aadhar_enrolment_0_500000.csv",
       "api_data_aadhar_enrolment_500000_1000000.csv",
      "api_data_aadhar_enrolment_1000000_1006029.csv" ]

df=pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print("Total Records:", len(df))
print("unique Raw States:", df['state'].nunique())
print(df["state"].unique())
# step 2.1
df["state_clean"]= df["state"].str.lower().str.strip()
# step 2.2
print(sorted(df["state_clean"].unique()))



# step 2.3

fix_map = {
    "orissa": "odisha",
    "pondicherry": "puducherry",

    "west bangal": "west bengal",
    "westbengal": "west bengal",
    "west  bengal": "west bengal",

    "jammu & kashmir": "jammu and kashmir",

    "andaman & nicobar islands": "andaman and nicobar islands",

    "dadra & nagar haveli": "dadra and nagar haveli and daman and diu",
    "daman and diu": "dadra and nagar haveli and daman and diu",
    "daman & diu": "dadra and nagar haveli and daman and diu",
    "dadra and nagar haveli": "dadra and nagar haveli and daman and diu",
    "the dadra and nagar haveli and daman and diu": "dadra and nagar haveli and daman and diu",

    "100000": None
}

# step 2.4

df["state_clean"] = df["state_clean"].replace(fix_map)
df = df[df["state_clean"].notna()]

# step 2.5 final check
print("\nSTEP-2.4 Final Clean Result:")
print("Final Clean States & UTs:", df["state_clean"].nunique())
print(sorted(df["state_clean"].unique()))

# step 3.1

df["total_enrolment"] = (
    df["age_0_5"] + df["age_5_17"] + df["age_18_greater"]
)

# step 3.2

state_summary = (
    df.groupby("state_clean")["total_enrolment"]
      .sum()
      .reset_index()
      .sort_values(by="total_enrolment", ascending=False)
)
print(state_summary)

# step 3.3

print("\nTop 10 States by Aadhaar Enrolment:")
print(state_summary.head(10))

print("\nBottom 10 States by Aadhaar Enrolment:")
print(state_summary.tail(10))

# step 3.4
state_summary = state_summary.reset_index(drop=True)
state_summary["Overall_Rank"] = range(1, len(state_summary) + 1)

# step 3.5
top10 = state_summary.head(10).copy()
top10 = top10.reset_index(drop=True)
top10["Top10_Rank"] = range(1, len(top10) + 1)

print("\n🏆 Top-10 States (Clean Ranking 1–10):")
print(
    top10[["Top10_Rank", "state_clean", "total_enrolment"]]
    .to_string(index=False)
)

# ste 3.6
bottom10 = state_summary.tail(10).copy()
bottom10 = bottom10.reset_index(drop=True)
bottom10["Bottom10_Rank"] = range(1, len(bottom10) + 1)

print("\n🔻 Bottom-10 States (Clean Ranking 1–10):")
print(
    bottom10[["Bottom10_Rank", "state_clean", "total_enrolment"]]
    .to_string(index=False)
)

# step 4.1

import matplotlib.pyplot as plt
colors = ["#407ece", "#e44343", "#7bdf72"]

plt.figure(figsize=(10,5))
bars = plt.bar(
    top10["state_clean"],
    top10["total_enrolment"],
    color=colors * 4   # repeat colors automatically
)

plt.xticks(rotation=45, ha="right")
plt.title("Top 10 States by Aadhaar Enrolment")
plt.xlabel("State")
plt.ylabel("Total New Aadhaar Enrolments")
plt.ticklabel_format(style="plain", axis="y")

for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2, h, f"{int(h):,}",
             ha="center", va="bottom", fontsize=9)

plt.tight_layout()


# step 4.3


df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

df = df[df["date"].notna()]

daily_pulse = (
    df.groupby("date")["total_enrolment"]
      .sum()
      .reset_index()
)


# ===== NOW PLOT =====
plt.figure(figsize=(12,5))
plt.plot(
    daily_pulse["date"],
    daily_pulse["total_enrolment"],
    color=colors[1],   # pick any one
    marker="o",
    linewidth=2
)

plt.title("Aadhaar Enrolment Pulse Over Time")
plt.xlabel("Date")
plt.ylabel("Total New Aadhaar Enrolments")
plt.ticklabel_format(style="plain", axis="y")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()



#STEP-4.4 — Pie Chart
# ===== NOW PLOT =====
plt.figure(figsize=(12,5))
plt.plot(
    daily_pulse["date"],
    daily_pulse["total_enrolment"],
    color=colors[1],   # pick any one
    marker="o",
    linewidth=2
)

plt.title("Aadhaar Enrolment Pulse Over Time")
plt.xlabel("Date")
plt.ylabel("Total New Aadhaar Enrolments")
plt.ticklabel_format(style="plain", axis="y")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

# step 4.4 pie chart

plt.figure(figsize=(6,6))
plt.pie(
    [
        df["age_0_5"].sum(),
        df["age_5_17"].sum(),
        df["age_18_greater"].sum()
    ],
    labels=["0-5 years", "5-17 years", "18+ years"],
    autopct=lambda p: f"{p: .1f}%",
    startangle=90,
    colors=colors
)

plt.title("demographic Plus of Aadhaar Enrolment")
plt.tight_layout()
plt.show()

