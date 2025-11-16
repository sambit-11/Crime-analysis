import pandas as pd
import os

# Define file paths
raw_data_path = r"E:\Projects\Data analyst\Crime analysis Project\data\Crime_Data_from_2020_to_Present.csv"
cleaned_data_path = r"E:\Projects\Data analyst\Crime analysis Project\data\Crime_Data_from_2020_to_Present_cleaned.csv"

def clean_crime_data(file_path):
    print("📥 Loading raw dataset...")
    df = pd.read_csv(file_path)
    print(f"✅ Loaded {len(df)} rows and {len(df.columns)} columns")

    print("🧹 Removing duplicates...")
    df.drop_duplicates(inplace=True)

    print("🚮 Dropping columns with >40% missing values...")
    threshold = len(df) * 0.6
    df.dropna(thresh=threshold, axis=1, inplace=True)

    print("🧾 Cleaning column names...")
    df.columns = df.columns.str.strip()

    print("📊 Filling missing categorical values with mode...")
    for col in df.select_dtypes(include='object'):
        mode_value = df[col].mode()[0]
        df[col] = df[col].fillna(mode_value)

    print("📈 Filling missing numeric values with median...")
    for col in df.select_dtypes(include=['float64', 'int64']):
        median_value = df[col].median()
        df[col] = df[col].fillna(median_value)

    print("🕒 Converting date columns...")
    date_columns = [col for col in df.columns if 'DATE' in col.upper()]
    for col in date_columns:
        try:
            df[col] = pd.to_datetime(df[col], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')
        except:
            df[col] = pd.to
