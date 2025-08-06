# 📊 Customer Churn Analysis using Python

## 🎯 Objective
Analyze telecom customer data to identify key factors contributing to customer churn (i.e., customers leaving the service).

---

## 🧰 Tools & Technologies
- Python (Pandas, Matplotlib, Seaborn)
- VS Code / Jupyter Notebook
- Dataset: `Cleaned_Telco_Churn.csv`

---

## 🔍 Key EDA Steps

### 1. Churn Count
Shows the number of customers who left vs those who stayed.
> ✅ Most customers did **not churn**.

### 2. Churn by Gender
Analyzes churn distribution across gender.
> ✅ Churn rate is almost the **same** for male and female customers.

### 3. Churn by Senior Citizen
Checks if senior citizens are more likely to churn.
> ⚠️ Senior citizens show a **slightly higher** churn rate.

### 4. Monthly Charges Distribution
Analyzes how much customers are charged per month.
> ✅ Most pay between **₹20–₹80**. A few pay very high.

### 5. Boxplot: Monthly Charges vs Churn
Compares bills of customers who churned vs those who stayed.
> ⚠️ Customers who churn often have **higher bills**.

---

## 📈 Insights
- High-spending customers are more likely to leave.
- Senior citizens have a slightly higher churn tendency.
- Gender does **not** strongly impact churn.

---

## 📌 Future Work
- Build a **churn prediction model** (classification)
- Create **business recommendations** to reduce churn (e.g., loyalty programs for high spenders)

---

## 📂 Folder Structure
Customer_Churn_Analysis/
├── churn_cleaning.py
├── churn_eda.py
├── Cleaned_Telco_Churn.csv
└── README.md
---

## 👩‍💻 Author
**Minakshi Kumari** — MCA Student, Aspiring Data Analyst, and GitHub Learner

---

## ✅ Status
Project complete (EDA level) and ready for showcasing.
