# ==========================================================
# Smart City Initiative Impact Assessment and Citizen Quality of Life
# Dataset Generation and Data Cleaning
# ==========================================================

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# -----------------------------
# Reproducibility
# -----------------------------
random.seed(42)
np.random.seed(42)

# -----------------------------
# Number of Records
# -----------------------------
NUM_RECORDS = 5000

# -----------------------------
# Categorical Values
# -----------------------------
zones = ["North", "South", "East", "West", "Central"]

area_types = [
    "Residential",
    "Commercial",
    "Industrial"
]

genders = [
    "Male",
    "Female",
    "Other"
]

occupations = [
    "Student",
    "IT Employee",
    "Government Employee",
    "Business",
    "Healthcare",
    "Teacher",
    "Worker",
    "Retired",
    "Unemployed"
]

income_levels = [
    "Low",
    "Medium",
    "High"
]

commute_modes = [
    "Bus",
    "Metro",
    "Bike",
    "Car",
    "Walk"
]

traffic_levels = [
    "Low",
    "Medium",
    "High",
    "Severe"
]

road_quality_levels = [
    "Poor",
    "Average",
    "Good"
]

public_transport_levels = [
    "Low",
    "Medium",
    "High"
]

crime_levels = [
    "Low",
    "Medium",
    "High"
]

internet_levels = [
    "Poor",
    "Average",
    "Good",
    "Excellent"
]

digital_usage_levels = [
    "Low",
    "Medium",
    "High"
]

lighting_levels = [
    "Poor",
    "Average",
    "Good"
]

yes_no = [
    "Yes",
    "No"
]

service_request_types = [
    "Road Repair",
    "Street Light",
    "Water Supply",
    "Garbage Collection",
    "Public Transport",
    "Drainage"
]

# --------------------------------------------------
# Date Range (2 Years)
# --------------------------------------------------
start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 12, 31)

total_days = (end_date - start_date).days

# --------------------------------------------------
# Helper Function
# --------------------------------------------------
def random_date():
    return start_date + timedelta(
        days=random.randint(0, total_days)
    )

# --------------------------------------------------
# Empty List
# --------------------------------------------------
records = []

print("Generating Smart City Dataset...")
# --------------------------------------------------
# Generate Records
# --------------------------------------------------

for i in range(NUM_RECORDS):

    # -----------------------------
    # Basic Information
    # -----------------------------
    citizen_id = f"C{i+1:05d}"

    current_date = random_date()

    age = random.randint(18, 75)

    gender = random.choice(genders)

    occupation = random.choice(occupations)

    zone = random.choice(zones)

    area_type = random.choice(area_types)

    income_level = random.choices(
        income_levels,
        weights=[30, 45, 25]
    )[0]

    # -----------------------------
    # Lifestyle
    # -----------------------------
    daily_steps = random.randint(2000, 15000)

    sleep_hours = round(random.uniform(4.5, 9.5), 1)

    screen_time = round(random.uniform(2, 12), 1)

    # -----------------------------
    # Transportation
    # -----------------------------
    commute_mode = random.choice(commute_modes)

    commute_distance = random.randint(1, 30)

    traffic = random.choices(
        traffic_levels,
        weights=[20, 40, 30, 10]
    )[0]

    if traffic == "Low":
        avg_commute_time = commute_distance * random.uniform(1.5, 2.0)

    elif traffic == "Medium":
        avg_commute_time = commute_distance * random.uniform(2.2, 2.8)

    elif traffic == "High":
        avg_commute_time = commute_distance * random.uniform(3.0, 3.8)

    else:
        avg_commute_time = commute_distance * random.uniform(4.0, 5.0)

    avg_commute_time = round(avg_commute_time, 1)

    road_quality = random.choices(
        road_quality_levels,
        weights=[20, 50, 30]
    )[0]

    public_transport = random.choices(
        public_transport_levels,
        weights=[25, 45, 30]
    )[0]

    # -----------------------------
    # Environment
    # -----------------------------
    air_quality_index = random.randint(40, 180)

    noise_level = random.randint(35, 90)

    green_space_access = random.randint(20, 100)

    water_usage = random.randint(80, 300)

    recycling = random.choice(yes_no)

    # -----------------------------
    # Smart City
    # -----------------------------
    internet_access = random.choice(internet_levels)

    digital_service_usage = random.choice(digital_usage_levels)

    mobile_app_usage = random.choice(yes_no)

    public_wifi = random.choice(yes_no)

    smart_parking = random.choice(yes_no)

    # -----------------------------
    # Public Safety
    # -----------------------------
    crime_exposure = random.choices(
        crime_levels,
        weights=[45, 35, 20]
    )[0]

    emergency_response_time = random.randint(3, 20)

    street_lighting = random.choice(lighting_levels)

    # -----------------------------
    # Citizen Engagement
    # -----------------------------
    citizen_engagement_score = random.randint(40, 100)

    feedback_rating = random.randint(2, 5)

    service_requests = random.choice(service_request_types)

    # ==========================================================
    # REALISTIC EXTREME CASES (Around 3%)
    # ==========================================================

    extreme_case = random.random() < 0.03

    if extreme_case:

        air_quality_index = random.randint(180, 220)

        avg_commute_time = random.randint(90, 120)

        crime_exposure = "High"

        emergency_response_time = random.randint(15, 25)

        noise_level = random.randint(80, 100)

        street_lighting = "Poor"

        public_transport = "Low"

    # ==========================================================
    # HEALTH SCORE
    # ==========================================================

    health_score = (
        50
        + (daily_steps / 500)
        + (sleep_hours * 3)
        - (screen_time * 2)
        - ((air_quality_index - 40) / 8)
        - ((noise_level - 35) / 6)
        + random.uniform(-5, 5)
    )

    health_score = max(20, min(100, round(health_score, 1)))

    # ==========================================================
    # QUALITY OF LIFE
    # ==========================================================

    quality_of_life_index = (
        health_score * 0.35
        + (100 - air_quality_index) * 0.20
        + citizen_engagement_score * 0.20
        + (feedback_rating * 20) * 0.15
        + green_space_access * 0.10
    )

    quality_of_life_index = max(
        20,
        min(100, round(quality_of_life_index, 1))
    )

    # ==========================================================
    # SMART CITY EFFECTIVENESS
    # ==========================================================

    smart_city_effectiveness_score = 40

    if internet_access in ["Good", "Excellent"]:
        smart_city_effectiveness_score += 10

    if digital_service_usage == "High":
        smart_city_effectiveness_score += 12

    if public_transport == "High":
        smart_city_effectiveness_score += 10

    if public_wifi == "Yes":
        smart_city_effectiveness_score += 8

    if smart_parking == "Yes":
        smart_city_effectiveness_score += 8

    if recycling == "Yes":
        smart_city_effectiveness_score += 6

    smart_city_effectiveness_score += citizen_engagement_score * 0.15

    smart_city_effectiveness_score += random.uniform(-4, 4)

    smart_city_effectiveness_score = round(
        max(20, min(100, smart_city_effectiveness_score)),
        1
    )

    # ==========================================================
    # STORE RECORD
    # ==========================================================

    records.append([
        citizen_id,
        current_date.date(),
        current_date.strftime("%B"),
        current_date.year,
        age,
        gender,
        occupation,
        income_level,
        zone,
        area_type,
        commute_mode,
        commute_distance,
        traffic,
        avg_commute_time,
        road_quality,
        public_transport,
        air_quality_index,
        noise_level,
        green_space_access,
        water_usage,
        recycling,
        internet_access,
        digital_service_usage,
        mobile_app_usage,
        public_wifi,
        smart_parking,
        crime_exposure,
        emergency_response_time,
        street_lighting,
        daily_steps,
        sleep_hours,
        screen_time,
        health_score,
        citizen_engagement_score,
        feedback_rating,
        service_requests,
        quality_of_life_index,
        smart_city_effectiveness_score
    ])

print("Records Generated Successfully!")
# ==========================================================
# CREATE DATAFRAME
# ==========================================================

columns = [
    "citizen_id",
    "date",
    "month",
    "year",
    "age",
    "gender",
    "occupation",
    "income_level",
    "zone",
    "area_type",
    "commute_mode",
    "commute_distance_km",
    "traffic_congestion",
    "avg_commute_time",
    "road_quality",
    "public_transport",
    "air_quality_index",
    "noise_level",
    "green_space_access",
    "water_usage",
    "recycling",
    "internet_access",
    "digital_service_usage",
    "mobile_app_usage",
    "public_wifi",
    "smart_parking",
    "crime_exposure",
    "emergency_response_time",
    "street_lighting",
    "daily_steps",
    "sleep_hours",
    "screen_time",
    "health_score",
    "citizen_engagement_score",
    "feedback_rating",
    "service_requests",
    "quality_of_life_index",
    "smart_city_effectiveness_score"
]

df = pd.DataFrame(records, columns=columns)

print("\nDataset Shape:", df.shape)

# ==========================================================
# CREATE UNCLEAN DATASET
# ==========================================================

df_unclean = df.copy()

# ==========================================================
# ADD MISSING VALUES (5%)
# ==========================================================

missing_columns = [
    "air_quality_index",
    "health_score",
    "traffic_congestion",
    "public_transport",
    "feedback_rating"
]

for col in missing_columns:

    random_index = df_unclean.sample(
        frac=0.05,
        random_state=random.randint(1,1000)
    ).index

    df_unclean.loc[random_index, col] = np.nan

print("Missing Values Added")

# ==========================================================
# ADD DUPLICATES
# ==========================================================

duplicates = df_unclean.sample(
    50,
    random_state=42
)

df_unclean = pd.concat(
    [df_unclean, duplicates],
    ignore_index=True
)

print("Duplicate Records Added")

# ==========================================================
# INCONSISTENT TEXT FORMATTING
# ==========================================================

df_unclean["gender"] = df_unclean["gender"].str.upper()

df_unclean["commute_mode"] = df_unclean["commute_mode"].str.lower()

df_unclean["zone"] = df_unclean["zone"].str.lower()

print("Text Inconsistencies Added")

# ==========================================================
# INVALID OUTLIERS
# (These are DATA ERRORS and should be removed later)
# ==========================================================

distance_index = df_unclean.sample(
    20,
    random_state=11
).index

aqi_index = df_unclean.sample(
    20,
    random_state=22
).index

response_index = df_unclean.sample(
    15,
    random_state=33
).index

df_unclean.loc[
    distance_index,
    "commute_distance_km"
] = 999

df_unclean.loc[
    aqi_index,
    "air_quality_index"
] = 999

df_unclean.loc[
    response_index,
    "emergency_response_time"
] = 999

print("Invalid Outliers Added")

# ==========================================================
# SAVE UNCLEAN DATASET
# ==========================================================

df_unclean.to_csv(
    "smart_city_uncleaned.csv",
    index=False
)

print("\nUnclean Dataset Saved Successfully")
# ==========================================================
# DATA CLEANING
# ==========================================================

print("\nStarting Data Cleaning...")

df_clean = df_unclean.copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

duplicates_before = df_clean.duplicated().sum()

df_clean = df_clean.drop_duplicates()

print(f"Duplicates Removed: {duplicates_before}")

# ==========================================================
# FIX TEXT FORMATTING
# ==========================================================

df_clean["gender"] = df_clean["gender"].str.title()

df_clean["commute_mode"] = df_clean["commute_mode"].str.title()

df_clean["zone"] = df_clean["zone"].str.title()

print("Text Formatting Standardized")

# ==========================================================
# HANDLE MISSING VALUES
# ==========================================================

# Numerical Columns → Mean
numeric_columns = [
    "air_quality_index",
    "health_score",
    "feedback_rating"
]

for col in numeric_columns:
    df_clean[col] = df_clean[col].fillna(df_clean[col].mean())

# Categorical Columns → Mode
categorical_columns = [
    "traffic_congestion",
    "public_transport"
]

for col in categorical_columns:
    df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])

print("Missing Values Handled")

# ==========================================================
# REMOVE ONLY INVALID OUTLIERS
# ==========================================================

before_rows = len(df_clean)

df_clean = df_clean[
    df_clean["commute_distance_km"] < 100
]

df_clean = df_clean[
    df_clean["air_quality_index"] < 300
]

df_clean = df_clean[
    df_clean["emergency_response_time"] < 60
]

after_rows = len(df_clean)

print(f"Invalid Records Removed: {before_rows - after_rows}")

# ==========================================================
# RESET INDEX
# ==========================================================

df_clean.reset_index(
    drop=True,
    inplace=True
)

# ==========================================================
# SAVE CLEAN DATASET
# ==========================================================

df_clean.to_csv(
    "smart_city_cleaned.csv",
    index=False
)

# ==========================================================
# FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 60)
print("SMART CITY DATASET GENERATION COMPLETED")
print("=" * 60)

print(f"Original Records       : {len(df)}")
print(f"Unclean Dataset Rows   : {len(df_unclean)}")
print(f"Clean Dataset Rows     : {len(df_clean)}")

print("\nFinal Dataset Shape:")
print(df_clean.shape)

print("\nMissing Values:")
print(df_clean.isnull().sum())

print("\nDuplicate Rows:")
print(df_clean.duplicated().sum())

print("\nSample Data:")
print(df_clean.head())

print("\nFiles Generated Successfully:")
print("✔ smart_city_uncleaned.csv")
print("✔ smart_city_cleaned.csv")

print("\nDataset Generation and Cleaning Completed Successfully!")