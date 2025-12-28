# ================================
# Burnout & Routine Analysis System
#================================
"""RoutineMind
 A data-driven Python project that analyzes daily routines of working students and
 professionals to identify burnout risk using behavioral analytics and visualizations."""

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
#  LOAD DATA
# -------------------------------

df = pd.read_csv("data/mental_health_data.csv")

print("\n===== RAW DATA =====")
print(df)


# -------------------------------
#  DATA CLEANING
# --------------------------------

df.fillna(df.mean(numeric_only=True), inplace=True)

print("\n===== CLEANED DATA =====")
print(df)


# -------------------------------
#: BURNOUT SCORE CALCULATION
# -------------------------------
# Burnout logic:
# + Work hours
# + Stress
# + Screen time
# - Sleep
# - Exercise
# - Breaks

df["Burnout_Score"] = (
    df["Work_Hours"] * 0.3 +
    df["Stress_Level"] * 0.3 +
    df["Screen_Time"] * 0.1 +
    (8 - df["Sleep_Hours"]) * 0.2 -
    df["Exercise_Hours"] * 0.05 -
    df["Breaks_Per_Day"] * 0.05
)

print("\n===== WITH BURNOUT SCORE =====")
print(df[["Name", "Burnout_Score"]])


# -------------------------------
# BURNOUT STATUS
# -------------------------------

def burnout_status(score):
    if score <= 5:
        return "Healthy"
    elif score <= 7:
        return "Overworked"
    else:
        return "Burnout Risk"

df["Burnout_Status"] = df["Burnout_Score"].apply(burnout_status)

print("\n===== FINAL RESULTS =====")
print(df[["Name", "Burnout_Score", "Burnout_Status"]])


# -------------------------------
# BAR CHART (Burnout Score)
# -------------------------------

plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Burnout_Score"])
plt.title("Burnout Score by Individual")
plt.xlabel("Individual")
plt.ylabel("Burnout Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visuals/burnout_bar_chart.png")
plt.show()


# -------------------------------
# PIE CHART (Burnout Status)
# -------------------------------

status_counts = df["Burnout_Status"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(status_counts, labels=status_counts.index, autopct="%1.1f%%")
plt.title("Burnout Status Distribution")
plt.tight_layout()
plt.savefig("visuals/burnout_pie_chart.png")
plt.show()


# -------------------------------
# LINE GRAPH COMPARISON
# Manageable vs Overstressed
# -------------------------------

manageable = df[df["Name"] == "Hassan"].iloc[0]
overstressed = df[df["Name"] == "Ahmed"].iloc[0]

factors = [
    "Work_Hours",
    "Stress_Level",
    "Screen_Time",
    "Sleep_Hours",
    "Exercise_Hours",
    "Breaks_Per_Day"
]

manageable_values = [manageable[f] for f in factors]
overstressed_values = [overstressed[f] for f in factors]

plt.figure(figsize=(9,5))
plt.plot(factors, manageable_values, marker="o", label="Manageable Routine")
plt.plot(factors, overstressed_values, marker="o", label="Overstressed Routine")

plt.title("Routine Comparison: Balanced vs Overstressed Individual")
plt.xlabel("Routine Factors")
plt.ylabel("Hours / Level")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("visuals/routine_comparison_line.png")
plt.show()


# -------------------------------
#SAVE FINAL REPORT
# -------------------------------

df.to_csv("report/burnout_report.csv", index=False)

print("\n===== REPORT SAVED SUCCESSFULLY =====")
