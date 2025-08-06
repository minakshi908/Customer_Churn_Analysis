import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("Cleaned_Telco_Churn.csv")  # Your file name

# 👉 FIX the wrong column name (important!)
df.rename(columns={'gender=IF(A2="", "Unknown", A2)': 'gender'}, inplace=True)

# Step 2: Display first few rows
print("🔹 First 5 rows of the dataset:")
print(df.head())

# Step 3: Check for missing values
print("\n🔸 Missing values per column:")
print(df.isnull().sum())

# Step 4: Check for blanks (empty text)
print("\n🔸 Blank values per column:")
for column in df.columns:
    if df[column].dtype == 'object':
        blank_count = (df[column] == '').sum()
        print(f"{column}: {blank_count} blanks")

# Step 5: Clean 'gender' column
df['gender'] = df['gender'].replace('', 'Unknown')  # If blank, mark as Unknown
df['gender'] = df['gender'].fillna('Unknown')       # If missing, mark as Unknown

# Step 6: Show result
print("\n✅ Cleaned 'gender' column:")
print(df['gender'].value_counts())


# Step 7: Clean 'TotalCharges' column

# First, show rows with missing TotalCharges
missing_tc = df[df['TotalCharges'].isnull()]
print("\n🔍 Rows with missing TotalCharges:")
print(missing_tc)

# Option 1: Drop rows with missing TotalCharges (recommended since only 11 rows)
df = df.dropna(subset=['TotalCharges'])

# Optional: Convert TotalCharges from string to float (very important for analysis)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Step 8: Show updated info
print("\n✅ Cleaned 'TotalCharges' column. Now missing values:")
print(df['TotalCharges'].isnull().sum())
