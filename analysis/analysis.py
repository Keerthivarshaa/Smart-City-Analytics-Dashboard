# ==========================================================
# Smart City Initiative Impact Assessment and Citizen Quality of Life
# analysis.py
# ==========================================================

# -------------------------------
# Import Required Libraries
# -------------------------------

import os
import warnings

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import zscore

# Ignore warning messages
warnings.filterwarnings("ignore")

# -------------------------------
# Create Folder to Save Charts
# -------------------------------

os.makedirs("images", exist_ok=True)

# -------------------------------
# Set Plot Style
# -------------------------------

sns.set_style("whitegrid")

# -------------------------------
# Load Cleaned Dataset
# -------------------------------

df = pd.read_csv("smart_city_cleaned.csv")

# Convert Date Column into Date Format
df["date"] = pd.to_datetime(df["date"])

# -------------------------------
# Basic Dataset Information
# -------------------------------

print("="*60)
print("SMART CITY DATA ANALYSIS")
print("="*60)

print("\nDataset Shape")
print(df.shape)

print("\nFirst 5 Records")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nSummary Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

# -------------------------------
# Separate Numerical & Categorical Columns
# -------------------------------

numerical_columns = df.select_dtypes(include=np.number).columns

categorical_columns = df.select_dtypes(exclude=np.number).columns

print("\nNumber of Numerical Columns :", len(numerical_columns))
print("Number of Categorical Columns :", len(categorical_columns))

print("\nAnalysis Started Successfully...")
# ==========================================================
# PART 2 - EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================================

print("\n" + "="*60)
print("EXPLORATORY DATA ANALYSIS")
print("="*60)

# ----------------------------------------------------------
# 1. Distribution Plot (All Numerical Features)
# ----------------------------------------------------------

df[numerical_columns].hist(figsize=(16,12), bins=15)

plt.suptitle("Distribution of Numerical Features")

plt.tight_layout()

plt.savefig("images/01_distribution_plot.png")

plt.close()

# ----------------------------------------------------------
# 2. Correlation Heatmap
# ----------------------------------------------------------

plt.figure(figsize=(12,8))

sns.heatmap(
    df[numerical_columns].corr(),
    cmap="coolwarm",
    annot=True,
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("images/02_correlation_heatmap.png")

plt.close()

# ----------------------------------------------------------
# 3. Air Quality Index vs Health Score
# ----------------------------------------------------------

plt.figure(figsize=(7,5))

sns.scatterplot(
    data=df,
    x="air_quality_index",
    y="health_score"
)

plt.title("Air Quality Index vs Health Score")

plt.tight_layout()

plt.savefig("images/03_air_quality_vs_health.png")

plt.close()

# ----------------------------------------------------------
# 4. Health Score vs Quality of Life
# ----------------------------------------------------------

plt.figure(figsize=(7,5))

sns.scatterplot(
    data=df,
    x="health_score",
    y="quality_of_life_index"
)

plt.title("Health Score vs Quality of Life")

plt.tight_layout()

plt.savefig("images/04_health_vs_qol.png")

plt.close()

# ----------------------------------------------------------
# 5. Traffic Congestion vs Commute Time
# ----------------------------------------------------------

plt.figure(figsize=(7,5))

sns.boxplot(
    data=df,
    x="traffic_congestion",
    y="avg_commute_time",
    order=["Low","Medium","High","Severe"]
)

plt.title("Traffic Congestion vs Average Commute Time")

plt.tight_layout()

plt.savefig("images/05_traffic_vs_commute_time.png")

plt.close()

# ----------------------------------------------------------
# 6. Zone vs Quality of Life
# ----------------------------------------------------------

plt.figure(figsize=(7,5))

sns.boxplot(
    data=df,
    x="zone",
    y="quality_of_life_index"
)

plt.title("Zone-wise Quality of Life")

plt.tight_layout()

plt.savefig("images/06_zone_vs_quality_of_life.png")

plt.close()

# ----------------------------------------------------------
# 7. Commute Mode Distribution
# ----------------------------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="commute_mode",
    order=df["commute_mode"].value_counts().index
)

plt.xticks(rotation=20)

plt.title("Commute Mode Distribution")

plt.tight_layout()

plt.savefig("images/07_commute_mode_distribution.png")

plt.close()

# ----------------------------------------------------------
# 8. Citizen Engagement vs Smart City Effectiveness
# ----------------------------------------------------------

plt.figure(figsize=(7,5))

sns.scatterplot(
    data=df,
    x="citizen_engagement_score",
    y="smart_city_effectiveness_score"
)

plt.title("Citizen Engagement vs Smart City Effectiveness")

plt.tight_layout()

plt.savefig("images/08_engagement_vs_effectiveness.png")

plt.close()

# ----------------------------------------------------------
# 9. Correlation Ranking
# ----------------------------------------------------------

correlation = (
    df[numerical_columns]
    .corr()["quality_of_life_index"]
    .sort_values()
)

plt.figure(figsize=(8,6))

correlation.plot(kind="barh")

plt.title("Factors Affecting Quality of Life Index")

plt.xlabel("Correlation")

plt.tight_layout()

plt.savefig("images/09_correlation_ranking.png")

plt.close()

# ----------------------------------------------------------
# 10. Monthly Quality of Life Trend
# ----------------------------------------------------------

month_order = [
    "January","February","March","April",
    "May","June","July","August",
    "September","October","November","December"
]

monthly_qol = (
    df.groupby("month")["quality_of_life_index"]
    .mean()
    .reindex(month_order)
)

plt.figure(figsize=(10,5))

plt.plot(
    monthly_qol.index,
    monthly_qol.values,
    marker="o"
)

plt.xticks(rotation=45)

plt.title("Monthly Average Quality of Life")

plt.xlabel("Month")

plt.ylabel("Quality of Life Index")

plt.grid(True)

plt.tight_layout()

plt.savefig("images/10_monthly_qol_trend.png")

plt.close()

print("\nEDA Completed Successfully.")
# ==========================================================
# PART 3 - CITIZEN SEGMENTATION
# ==========================================================

print("\n" + "="*60)
print("CITIZEN SEGMENTATION")
print("="*60)

# ----------------------------------------------------------
# Create Citizen Segments based on Quality of Life
# ----------------------------------------------------------

df["citizen_segment"] = pd.qcut(
    df["quality_of_life_index"],
    q=3,
    labels=["Low", "Medium", "High"]
)

# ----------------------------------------------------------
# Segment Summary
# ----------------------------------------------------------

segment_summary = df.groupby("citizen_segment").agg({
    "health_score": "mean",
    "quality_of_life_index": "mean",
    "citizen_engagement_score": "mean",
    "smart_city_effectiveness_score": "mean"
}).round(2)

print("\nCitizen Segment Summary")
print(segment_summary)

# ----------------------------------------------------------
# Citizen Segment Distribution
# ----------------------------------------------------------

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="citizen_segment",
    order=["Low","Medium","High"]
)

plt.title("Citizen Segmentation based on Quality of Life")

plt.xlabel("Citizen Segment")

plt.ylabel("Number of Citizens")

plt.tight_layout()

plt.savefig("images/11_citizen_segmentation.png")

plt.close()

print("\nCitizen Segmentation Completed.")
# ==========================================================
# PART 4 - PERFORMANCE ANALYSIS
# ==========================================================

print("\n" + "="*60)
print("PERFORMANCE ANALYSIS")
print("="*60)

# ----------------------------------------------------------
# Zone-wise Performance Summary
# ----------------------------------------------------------

performance_summary = df.groupby("zone").agg({
    "quality_of_life_index": "mean",
    "health_score": "mean",
    "air_quality_index": "mean",
    "avg_commute_time": "mean",
    "smart_city_effectiveness_score": "mean"
}).round(2)

print("\nZone-wise Performance Summary")
print(performance_summary)

# ----------------------------------------------------------
# Best and Lowest Performing Zone
# ----------------------------------------------------------

best_zone = performance_summary["smart_city_effectiveness_score"].idxmax()
worst_zone = performance_summary["smart_city_effectiveness_score"].idxmin()

print(f"\nBest Performing Zone : {best_zone}")
print(f"Lowest Performing Zone : {worst_zone}")

# ----------------------------------------------------------
# Visualization
# ----------------------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(
    data=df,
    x="zone",
    y="smart_city_effectiveness_score",
    estimator="mean",
    errorbar=None
)

plt.title("Average Smart City Effectiveness Score by Zone")

plt.xlabel("Zone")

plt.ylabel("Average Effectiveness Score")

plt.tight_layout()

plt.savefig("images/12_performance_analysis.png")

plt.close()

print("\nPerformance Analysis Completed.")
# ==========================================================
# PART 5 - ANOMALY DETECTION
# ==========================================================

print("\n" + "="*60)
print("ANOMALY DETECTION")
print("="*60)

# ----------------------------------------------------------
# Rule-Based Anomaly Detection
# ----------------------------------------------------------

df["anomaly"] = (
    (df["air_quality_index"] > 180) |
    (df["health_score"] < 50) |
    (df["quality_of_life_index"] < 50) |
    (df["avg_commute_time"] > 90)
)

# ----------------------------------------------------------
# Anomaly Summary
# ----------------------------------------------------------

print("\nAnomaly Count")

print(df["anomaly"].value_counts())

print("\nSample Anomalies")

print(
    df[df["anomaly"]][
        [
            "citizen_id",
            "zone",
            "air_quality_index",
            "health_score",
            "avg_commute_time",
            "quality_of_life_index"
        ]
    ].head(10)
)

# ----------------------------------------------------------
# Visualization
# ----------------------------------------------------------

plt.figure(figsize=(8,5))

sns.scatterplot(
    data=df,
    x="health_score",
    y="quality_of_life_index",
    hue="anomaly"
)

plt.title("Anomaly Detection")

plt.xlabel("Health Score")

plt.ylabel("Quality of Life Index")

plt.tight_layout()

plt.savefig("images/13_anomaly_detection.png")

plt.close()

# ----------------------------------------------------------
# Save Final Dataset
# ----------------------------------------------------------

df.to_csv("smart_city_analysis_output.csv", index=False)

print("\nAnalysis Output File Saved Successfully.")

# ==========================================================
# PROJECT COMPLETED
# ==========================================================

print("\n" + "="*60)
print("SMART CITY PROJECT COMPLETED")
print("="*60)

print("Dataset Overview Completed")
print("EDA Completed")
print("Citizen Segmentation Completed")
print("Performance Analysis Completed")
print("Anomaly Detection Completed")

print("\nOutput Files Generated")
print("------------------------------")
print("1. smart_city_analysis_output.csv")
print("2. images folder (13 charts)")
print("------------------------------")