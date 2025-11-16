import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ✅ Set up correct dataset path
file_path = r"E:\Projects\Data analyst\Crime analysis Project\data\crime_data.csv"

print("📊 Starting Exploratory Data Analysis (EDA)...")

# ✅ Load the cleaned dataset
df = pd.read_csv(file_path)
print(f"✅ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns\n")

# ✅ Preview dataset
print("🔍 Dataset Preview:")
print(df.head(3))
print("\n🧾 Columns:")
print(df.columns.tolist(), "\n")

# ✅ Crime hotspots
if 'area_name' in df.columns:
    plt.figure(figsize=(10, 5))
    sns.countplot(y='area_name', data=df, order=df['area_name'].value_counts().head(10).index, palette='viridis')
    plt.title("Top 10 Crime-Prone Areas")
    plt.xlabel("Number of Crimes")
    plt.ylabel("Area Name")
    plt.tight_layout()
    plt.show()

# ✅ Trend of crimes over time
if 'date_occ' in df.columns:
    df['date_occ'] = pd.to_datetime(df['date_occ'], errors='coerce')
    monthly_trend = df['date_occ'].dt.to_period('M').value_counts().sort_index()
    monthly_trend.plot(kind='line', figsize=(10, 5), title="Crime Trend Over Time", marker='o')
    plt.xlabel("Month")
    plt.ylabel("Crime Count")
    plt.tight_layout()
    plt.show()

# ✅ Victim demographics
if 'vict_sex' in df.columns:
    plt.figure(figsize=(6, 4))
    sns.countplot(x='vict_sex', data=df, palette='pastel')
    plt.title("Victim Gender Distribution")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

if 'vict_age' in df.columns:
    plt.figure(figsize=(8, 4))
    sns.histplot(df['vict_age'], bins=30, kde=True, color='skyblue')
    plt.title("Victim Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

print("✅ EDA completed successfully.")
