import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv("Cleaned_Telco_Churn.csv")

# ✅ Rename the wrongly named column
df.rename(columns={'gender=IF(A2="", "Unknown", A2)': 'gender'}, inplace=True)

# Optional: Set Seaborn style
sns.set(style="whitegrid")

# Step 1: Churn Count
plt.figure(figsize=(6,4))
sns.countplot(x='Churn', data=df)
plt.title("Churn Count")
plt.xlabel("Churn")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Step 2: Churn by Gender
plt.figure(figsize=(6,4))
sns.countplot(x='gender', hue='Churn', data=df)
plt.title("Churn by Gender")
plt.tight_layout()
plt.show()

# Step 3: Churn by SeniorCitizen
plt.figure(figsize=(6,4))
sns.countplot(x='SeniorCitizen', hue='Churn', data=df)
plt.title("Churn by Senior Citizen")
plt.xticks([0, 1], ['No', 'Yes'])
plt.tight_layout()
plt.show()

# Step 4: Distribution of Monthly Charges
plt.figure(figsize=(6,4))
sns.histplot(df['MonthlyCharges'], bins=30, kde=True)
plt.title("Distribution of Monthly Charges")
plt.tight_layout()
plt.show()

# Step 5: Boxplot - Monthly Charges vs Churn
plt.figure(figsize=(6,4))
sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title("Monthly Charges by Churn Status")
plt.tight_layout()
plt.show()
