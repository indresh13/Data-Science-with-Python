"""
Student study habits analysis
Data: student_study_habits.csv
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Path to your CSV
CSV_PATH = r"C:\Users\HP\OneDrive\Desktop\Data science\student_study_habits.csv"

# study_hours_per_week in this file is scaled 0–1; multiply to get hours for 0–2 / 3–4 / 5+ bins
MAX_STUDY_HOURS_PER_WEEK = 20

# ---------------------------------------------------------------------------
# 1. Load and clean
# ---------------------------------------------------------------------------
study_habits = pd.read_csv(CSV_PATH)

study_habits = study_habits[
    [
        "study_hours_per_week",
        "sleep_hours_per_day",
        "attendance_percentage",
        "assignments_completed",
        "final_grade",
    ]
]
study_habits.dropna(inplace=True)

print("Shape after cleaning:", study_habits.shape)
print("\nSummary statistics:")
print(study_habits.describe())
print("\nCorrelation with final_grade:")
print(study_habits.corr()["final_grade"].sort_values(ascending=False))

# Hours for grouping (bar chart)
study_habits["study_hours"] = (
    study_habits["study_hours_per_week"] * MAX_STUDY_HOURS_PER_WEEK
)

# ---------------------------------------------------------------------------
# 2. Scatter plots — each habit vs final_grade
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle("Study Habits vs Final Grade", fontsize=14)

scatter_cols = [
    ("study_hours_per_week", "Study hours per week (scaled 0–1)"),
    ("sleep_hours_per_day", "Sleep hours per day (scaled 0–1)"),
    ("attendance_percentage", "Attendance (scaled 0–1)"),
    ("assignments_completed", "Assignments completed (scaled 0–1)"),
]

for ax, (col, xlabel) in zip(axes.flat, scatter_cols):
    ax.scatter(
        study_habits[col],
        study_habits["final_grade"],
        alpha=0.6,
        edgecolors="k",
        linewidths=0.3,
    )
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Final grade")
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("scatter_study_habits.png", dpi=150)
print("Saved: scatter_study_habits.png")
plt.close()

# ---------------------------------------------------------------------------
# 3. Bar chart — average final grade by study-hour group (0–2, 3–4, 5+)
# ---------------------------------------------------------------------------
bins = [0, 2, 4, np.inf]
labels = ["0–2", "3–4", "5+"]

study_habits["study_group"] = pd.cut(
    study_habits["study_hours"],
    bins=bins,
    labels=labels,
    right=True,
    include_lowest=True,
)

avg_grade = study_habits.groupby("study_group", observed=True)["final_grade"].mean()
counts = study_habits["study_group"].value_counts().reindex(labels)

print("\nAverage final grade by study-hour group:")
print(avg_grade)
print("\nNumber of students per group:")
print(counts)

plt.figure(figsize=(7, 5))
bars = plt.bar(
    avg_grade.index.astype(str),
    avg_grade.values,
    color=["#4C72B0", "#55A868", "#C44E52"],
    edgecolor="black",
)
plt.xlabel("Study hours per week")
plt.ylabel("Average final grade")
plt.title("Average final grade by study-hour group")
plt.grid(axis="y", alpha=0.3)

for bar, val, n in zip(bars, avg_grade.values, counts.values):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{val:.1f}\n(n={int(n)})",
        ha="center",
        va="bottom",
        fontsize=10,
    )

plt.tight_layout()
plt.savefig("bar_avg_grade_by_study_hours.png", dpi=150)
print("Saved: bar_avg_grade_by_study_hours.png")
plt.close()
