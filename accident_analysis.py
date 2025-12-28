import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv("road_accident_dataset.csv")

print("\nColumns in dataset:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# STANDARDIZE COLUMN NAMES
# -------------------------------
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# -------------------------------
# Drop missing values
# -------------------------------
df.dropna(inplace=True)

# -------------------------------
# VISUALIZATIONS
# -------------------------------

# 1. Accidents by Weather Condition
if 'weather' in df.columns:
    sns.countplot(y='weather', data=df)
    plt.title("Accidents by Weather Condition")
    plt.show()

# 2. Accidents by Road Condition
if 'road_condition' in df.columns:
    sns.countplot(y='road_condition', data=df)
    plt.title("Accidents by Road Condition")
    plt.show()

# 3. Accidents by Time of Day
if 'time_of_day' in df.columns:
    sns.countplot(x='time_of_day', data=df)
    plt.title("Accidents by Time of Day")
    plt.show()

# 4. Accident Severity
if 'accident_severity' in df.columns:
    sns.countplot(x='accident_severity', data=df)
    plt.title("Accident Severity Distribution")
    plt.show()

# 5. Accident Hotspots
if 'location' in df.columns:
    top_locations = df['location'].value_counts().head(10)
    top_locations.plot(kind='bar')
    plt.title("Top 10 Accident Hotspots")
    plt.show()

# Save cleaned dataset
df.to_csv("cleaned_road_accident_data.csv", index=False)

print("\n✅ Traffic Accident Analysis Completed Successfully")
