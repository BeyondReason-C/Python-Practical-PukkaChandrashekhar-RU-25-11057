# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question  : 5.2 - Multi-Chart Student Performance Report
"""
Builds a 24-student x 5-subject DataFrame, computes subject averages, totals,
percentages and grades (A/B/C/D/F) and saves three styled charts (300 DPI PNG):
  (a) bar_subject_averages.png   (b) pie_grade_distribution.png   (c) hist_percentage_distribution.png
Run with `--show` to also open the chart windows.
"""

import os
import sys

import matplotlib

if "--show" not in sys.argv:
    matplotlib.use("Agg")                         # save-only mode, works on any machine
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Python", "Mathematics", "Statistics", "Data Structures", "Machine Learning"]
GRADE_COLORS = {"A": "#2ecc71", "B": "#3498db", "C": "#f1c40f", "D": "#e67e22", "F": "#e74c3c"}


def grade_of(pct):
    if pct >= 80:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 50:
        return "D"
    return "F"


def build_dataframe():
    rng = np.random.default_rng(105)
    names = ["Aarav", "Diya", "Rohan", "Ananya", "Kabir", "Ishita", "Vihaan", "Meera", "Arjun", "Saanvi", "Yash",
             "Priya", "Aditya", "Kavya", "Nikhil", "Pooja", "Rahul", "Sneha", "Tanmay", "Riya", "Harsh", "Neha",
             "Sahil", "Tanvi"]
    marks = np.clip(rng.normal(66, 17, size=(len(names), len(SUBJECTS))).round(), 22, 100).astype(int)
    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", names)
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (100 * len(SUBJECTS)) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(grade_of)
    return df


def bar_chart(df, path):
    averages = df[SUBJECTS].mean().round(2)
    colors = plt.cm.viridis(np.linspace(0.15, 0.85, len(SUBJECTS)))
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(averages.index, averages.values, color=colors, edgecolor="black", label="Class average")
    for bar, value in zip(bars, averages.values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 0.8, f"{value:.1f}", ha="center", fontweight="bold")
    ax.axhline(averages.mean(), color="red", linestyle="--", linewidth=1.5,
               label=f"Overall average ({averages.mean():.1f})")
    ax.set_title("Average Marks per Subject", fontsize=16, fontweight="bold")
    ax.set_xlabel("Subjects", fontsize=12)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=12)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    plt.setp(ax.get_xticklabels(), rotation=15)
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    return fig


def pie_chart(df, path):
    counts = df["Grade"].value_counts().reindex(list("ABCDF")).dropna().astype(int)
    explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]     # explode the top slice
    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(
        counts.values, labels=[f"Grade {g}" for g in counts.index], explode=explode,
        colors=[GRADE_COLORS[g] for g in counts.index], autopct="%1.1f%%", startangle=90,
        shadow=True, wedgeprops={"edgecolor": "white"}, textprops={"fontsize": 12})
    for t in autotexts:
        t.set_fontweight("bold")
    ax.set_title("Grade Distribution (% of students)", fontsize=16, fontweight="bold")
    ax.legend(wedges, [f"Grade {g}: {c} student(s)" for g, c in counts.items()], title="Grades",
              loc="center left", bbox_to_anchor=(1.18, 0.5))
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    return fig


def histogram(df, path):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(df["Percentage"], bins=range(20, 101, 10), color="#8e44ad", edgecolor="black", alpha=0.85,
            label=f"Students (n={len(df)})")
    mean_pct = df["Percentage"].mean()
    ax.axvline(mean_pct, color="orange", linestyle="--", linewidth=2, label=f"Mean = {mean_pct:.1f}%")
    ax.set_title("Distribution of Overall Percentage", fontsize=16, fontweight="bold")
    ax.set_xlabel("Overall Percentage", fontsize=12)
    ax.set_ylabel("Number of Students", fontsize=12)
    ax.set_xticks(range(20, 101, 10))
    ax.grid(linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    return fig


def main():
    df = build_dataframe()
    pd.set_option("display.width", 140)
    print(df.to_string(index=False))
    print("\nSubject averages:\n", df[SUBJECTS].mean().round(2).to_string())
    print("\nGrade counts:\n", df["Grade"].value_counts().reindex(list("ABCDF")).fillna(0).astype(int).to_string())
    df.to_csv(os.path.join(BASE_DIR, "student_results.csv"), index=False)

    bar_chart(df, os.path.join(BASE_DIR, "bar_subject_averages.png"))
    pie_chart(df, os.path.join(BASE_DIR, "pie_grade_distribution.png"))
    histogram(df, os.path.join(BASE_DIR, "hist_percentage_distribution.png"))
    print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png (300 DPI)")
    if "--show" in sys.argv:
        plt.show()


if __name__ == "__main__":
    main()
