
# ==========================================================
# PERSON 4 - AI TOOL POPULARITY AND USAGE ANALYSIS
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ----------------------------------------------------------
# STEP 1: LOAD DATASET
# ----------------------------------------------------------

# Automatically find the cleaned CSV file
project_folder = Path(__file__).resolve().parent

files = list(project_folder.rglob("cleaned_ai_tool_adoption.csv"))

if not files:
    raise FileNotFoundError(
        "cleaned_ai_tool_adoption.csv not found. "
        "Please check the dataset folder."
    )

df = pd.read_csv(files[0])

print("\n========== DATASET INFORMATION ==========")
print("Dataset loaded successfully!")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])
print("\nColumn names:")
print(df.columns.tolist())

# Create output folder
output_folder = project_folder / "person4_results"
output_folder.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# ----------------------------------------------------------
# DATA PREPARATION
# ----------------------------------------------------------

# Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Standardize AI tool names
tool_names = {
    "chatgpt": "ChatGPT",
    "chat gpt": "ChatGPT",
    "google gemini": "Google Gemini",
    "gemini": "Google Gemini",
    "copilot": "Microsoft Copilot",
    "microsoft copilot": "Microsoft Copilot",
    "claude": "Claude"
}

df["AI_Tool"] = (
    df["AI_Tool"]
    .str.lower()
    .replace(tool_names)
)

# Convert monthly cost into numeric values
df["Monthly_AI_Cost"] = pd.to_numeric(
    df["Monthly_AI_Cost"].astype(str).str.replace(
        r"[^0-9.]", "", regex=True
    ),
    errors="coerce"
)

# Convert daily AI usage hours into numeric values
df["AI_Usage_Hours_Per_Day"] = pd.to_numeric(
    df["AI_Usage_Hours_Per_Day"].astype(str).str.replace(
        "hrs", "", regex=False
    ).str.strip(),
    errors="coerce"
)

print("\nData preparation completed!")


# ----------------------------------------------------------
# STEP 2: MOST POPULAR AI TOOLS
# ----------------------------------------------------------

print("\n========== STEP 2: POPULAR AI TOOLS ==========")

tool_counts = df["AI_Tool"].value_counts()

print(tool_counts)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=tool_counts.values,
    y=tool_counts.index
)

plt.title("Most Popular AI Tools")
plt.xlabel("Number of Users")
plt.ylabel("AI Tools")
plt.tight_layout()

plt.savefig(
    output_folder / "step2_popular_ai_tools.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 3: PURPOSE OF AI USAGE
# ----------------------------------------------------------

print("\n========== STEP 3: PURPOSE OF AI USAGE ==========")

purpose_counts = df["AI_Purpose"].value_counts()

print(purpose_counts)

plt.figure(figsize=(9, 7))

plt.pie(
    purpose_counts.values,
    labels=purpose_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Purpose of AI Tool Usage")
plt.tight_layout()

plt.savefig(
    output_folder / "step3_ai_usage_purpose.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 4: USAGE FREQUENCY / INTENSITY ANALYSIS
# ----------------------------------------------------------

print("\n========== STEP 4: USAGE ANALYSIS ==========")

# The dataset has hours per day, not Daily/Weekly/Monthly.
# Therefore, create clearly labelled daily usage-intensity groups.

df["Usage_Intensity"] = pd.cut(
    df["AI_Usage_Hours_Per_Day"],
    bins=[-np.inf, 1, 3, np.inf],
    labels=["Low (up to 1 hour)",
            "Medium (1-3 hours)",
            "High (above 3 hours)"]
)

intensity_counts = df["Usage_Intensity"].value_counts(
    sort=False
)

print(intensity_counts)

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Usage_Intensity",
    order=[
        "Low (up to 1 hour)",
        "Medium (1-3 hours)",
        "High (above 3 hours)"
    ]
)

plt.title("Daily AI Usage Intensity")
plt.xlabel("Usage Intensity")
plt.ylabel("Number of Users")
plt.xticks(rotation=15)

plt.tight_layout()

plt.savefig(
    output_folder / "step4_usage_intensity.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 5: FREE VERSUS PAID USERS
# ----------------------------------------------------------

print("\n========== STEP 5: FREE VS PAID USERS ==========")

# Zero cost = Free
# Greater than zero = Paid
# Missing cost = Unknown

df["Subscription_Type"] = np.select(
    [
        df["Monthly_AI_Cost"].isna(),
        df["Monthly_AI_Cost"] == 0,
        df["Monthly_AI_Cost"] > 0
    ],
    [
        "Unknown",
        "Free",
        "Paid"
    ],
    default="Unknown"
)

subscription_counts = df["Subscription_Type"].value_counts()

print(subscription_counts)

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Subscription_Type",
    order=["Free", "Paid", "Unknown"]
)

plt.title("Free vs Paid AI Tool Users")
plt.xlabel("Subscription Type")
plt.ylabel("Number of Users")

plt.tight_layout()

plt.savefig(
    output_folder / "step5_free_vs_paid.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 6: OCCUPATION VERSUS AI TOOL PREFERENCE
# ----------------------------------------------------------

print("\n========== STEP 6: OCCUPATION PREFERENCE ==========")

tool_occupation = pd.crosstab(
    df["Profession"],
    df["AI_Tool"]
)

# Display the 10 most represented professions
top_occupations = df["Profession"].value_counts().head(10).index

top_occupation_data = tool_occupation.loc[top_occupations]

print(top_occupation_data)

plt.figure(figsize=(14, 7))

top_occupation_data.plot(
    kind="bar",
    stacked=True,
    figsize=(14, 7)
)

plt.title("AI Tool Preference Across Top 10 Occupations")
plt.xlabel("Occupation")
plt.ylabel("Number of Users")
plt.xticks(rotation=45, ha="right")
plt.legend(
    title="AI Tool",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    output_folder / "step6_occupation_preference.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 7: MOST COMMON AI APPLICATIONS
# ----------------------------------------------------------

print("\n========== STEP 7: COMMON AI APPLICATIONS ==========")

application_counts = df["AI_Purpose"].value_counts()

print("Most common AI applications:")
print(application_counts)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=application_counts.values,
    y=application_counts.index
)

plt.title("Most Common AI Applications")
plt.xlabel("Number of Users")
plt.ylabel("AI Application")

plt.tight_layout()

plt.savefig(
    output_folder / "step7_common_applications.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 8: ADDITIONAL ANALYSIS
# AVERAGE DAILY AI USAGE BY TOOL
# ----------------------------------------------------------

print("\n========== ADDITIONAL ANALYSIS ==========")

average_usage = (
    df.groupby("AI_Tool")["AI_Usage_Hours_Per_Day"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage daily usage hours by AI tool:")
print(average_usage)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=average_usage.values,
    y=average_usage.index
)

plt.title("Average Daily Usage of AI Tools")
plt.xlabel("Average Hours Per Day")
plt.ylabel("AI Tools")

plt.tight_layout()

plt.savefig(
    output_folder / "average_usage_by_tool.png"
)

plt.show()


# ----------------------------------------------------------
# STEP 9: SAVE ANALYSIS RESULTS
# ----------------------------------------------------------

tool_counts.to_csv(
    output_folder / "popular_ai_tools.csv"
)

purpose_counts.to_csv(
    output_folder / "ai_usage_purposes.csv"
)

intensity_counts.to_csv(
    output_folder / "usage_intensity.csv"
)

subscription_counts.to_csv(
    output_folder / "subscription_analysis.csv"
)

top_occupation_data.to_csv(
    output_folder / "occupation_preferences.csv"
)

application_counts.to_csv(
    output_folder / "common_applications.csv"
)

average_usage.to_csv(
    output_folder / "average_usage_by_tool.csv"
)

# Save the prepared dataset
df.to_csv(
    output_folder / "person4_processed_dataset.csv",
    index=False
)


# ----------------------------------------------------------
# STEP 10: FINAL SUMMARY
# ----------------------------------------------------------

print("\n========== PERSON 4 FINAL SUMMARY ==========")

print("\nMost popular AI tool:")
print(tool_counts.idxmax())

print("\nMost common purpose:")
print(purpose_counts.idxmax())

print("\nMost common usage intensity:")
print(intensity_counts.idxmax())

print("\nMost common subscription type:")
print(subscription_counts.idxmax())

print("\nMost common AI application:")
print(application_counts.idxmax())

print("\nAll graphs and analysis files saved successfully!")

print("Output folder:", output_folder)
