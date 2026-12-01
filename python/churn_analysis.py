import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv(
    "../dataset/TC Dt.csv"
)

print(df.head())

print("Dataset Shape:",df.shape)

print("Columns:",df.columns.tolist())

print("\nDataset INformation:")
df.info()

print("\nStatistical summary: ")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nChurn Distirbution:")
print(df["Churn"].value_counts())

print("\nContract Types:")
print(df["Contract"].value_counts())

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print("Missing values before cleaning:")
print(df.isnull().sum())

df["TotalCharges"] = df["TotalCharges"].fillna(0)

for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())

df.to_csv(
    "../dataset/cleaned_TC.csv",
    index=False
)
print("Cleaned dataset saved successfully!")


total_customers = len(df)

churned_customers = (df["Churn"] == "Yes").sum()

active_customers = (df["Churn"] == "No").sum()

churn_rate = (churned_customers / total_customers) * 100

print("\n--- Customer Churn Analysis ---")

print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Active Customers:", active_customers)
print("Churn Rate:", round(churn_rate, 2), "%")

avg_charges = df["MonthlyCharges"].mean()

highest_charge = df["MonthlyCharges"].max()

highest_customers = df[
    df["MonthlyCharges"] == highest_charge
]

print("\n--- Monthly Charges Analysis ---")

print("Average Monthly Charges:", round(avg_charges, 2))

print("Highest Monthly Charge:", highest_charge)

print("\nCustomers with Highest Charges:")
print(highest_customers[
    ["customerID", "MonthlyCharges", "Contract", "Churn"]
])

top_customers = df.nlargest(
    10, "MonthlyCharges"
)

print("\nTop 10 Customers:")
print(top_customers[
    ["customerID", "MonthlyCharges", "Contract", "Churn"]
])

contract_churn = df.groupby("Contract").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=("Churn", lambda x: (x == "Yes").sum())
)

contract_churn["Churn_Rate"] = (
    contract_churn["Churned_Customers"]
    / contract_churn["Total_Customers"]
) * 100

print("\n--- Contract-wise Churn Analysis ---")
print(contract_churn.round(2))

internet_count = df["InternetService"].value_counts()

print("\n--- Internet Service Analysis ---")
print(internet_count)

internet_churn = df.groupby("InternetService").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

internet_churn["Churn_Rate"] = (
    internet_churn["Churned_Customers"]
    / internet_churn["Total_Customers"]
) * 100

print("\n--- Internet Service-wise Churn ---")
print(internet_churn.round(2))

payment_count = df["PaymentMethod"].value_counts()

print("\n--- Payment Method Distribution ---")
print(payment_count)

payment_churn = df.groupby("PaymentMethod").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

payment_churn["Churn_Rate"] = (
    payment_churn["Churned_Customers"]
    / payment_churn["Total_Customers"]
) * 100

print("\n--- Payment Method-wise Churn ---")
print(payment_churn.round(2))


avg_tenure = df["tenure"].mean()

print("Average Customer Tenure:", round(avg_tenure, 2), "months")


df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 48, 72],
    labels=["New", "Medium-term", "Long-term"]
)

tenure_churn = df.groupby(
    "TenureGroup",
    observed=False
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

tenure_churn["Churn_Rate"] = (
    tenure_churn["Churned_Customers"]
    / tenure_churn["Total_Customers"]
) * 100

print("\n--- Tenure-wise Churn Analysis ---")
print(tenure_churn.round(2))


contract_tenure = df.groupby("Contract")["tenure"].mean()

print("\n--- Average Tenure by Contract ---")
print(contract_tenure.round(2))



import matplotlib.pyplot as plt

churn_count = df["Churn"].value_counts()

plt.figure(figsize=(6, 6))

plt.pie(
    churn_count,
    labels=churn_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Telecom Customer Churn Distribution")

plt.savefig(
    "../visualizations/customer_churn_pie.png"
)

plt.show()


plt.figure(figsize=(8, 5))

plt.hist(df["MonthlyCharges"], bins=20, edgecolor="black")

plt.title("Distribution of Monthly Charges")
plt.xlabel("Monthly Charges")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("../visualizations/monthly_charges_histogram.png")
plt.show()

os.makedirs("../visualizations", exist_ok=True)

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Contract")

plt.title("Customer Count by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("../visualizations/contract_count.png")
plt.close()

plt.figure(figsize=(8, 5))

df["InternetService"].value_counts().plot(
    kind="bar"
)

plt.title("Internet Service Distribution")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("../visualizations/internet_service.png")
plt.close()


plt.figure(figsize=(9, 5))

df["PaymentMethod"].value_counts().plot(
    kind="bar"
)

plt.title("Payment Method Distribution")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30, ha="right")

plt.tight_layout()
plt.savefig("../visualizations/payment_method.png")
plt.close()


plt.figure(figsize=(8, 5))

plt.hist(df["tenure"], bins=20, edgecolor="black")

plt.title("Customer Tenure Distribution")
plt.xlabel("Tenure in Months")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("../visualizations/tenure_histogram.png")
plt.close()


plt.figure(figsize=(8, 5))

sns.boxplot(x=df["MonthlyCharges"])

plt.title("Monthly Charges Box Plot")
plt.xlabel("Monthly Charges")

plt.tight_layout()
plt.savefig("../visualizations/monthly_charges_boxplot.png")
plt.close()


plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="tenure",
    y="MonthlyCharges",
    hue="Churn"
)

plt.title("Tenure vs Monthly Charges")
plt.xlabel("Tenure in Months")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig("../visualizations/tenure_vs_charges.png")
plt.close()


numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(10, 7))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("../visualizations/correlation_heatmap.png")
plt.close()


pair_df = df[
    ["tenure", "MonthlyCharges", "TotalCharges", "Churn"]
].copy()

sns.pairplot(
    pair_df,
    hue="Churn",
    diag_kind="hist"
)

plt.savefig("../visualizations/pair_plot.png")
plt.close()


print("All remaining visualizations created successfully!")

#  BUSINESS INSIGHTS

# Statistical summary
statistics = df.describe()

statistics.to_csv("../reports/statistical_summary.csv")

# Churn by contract
contract_churn = df.groupby("Contract").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

contract_churn["Churn_Rate"] = (
    contract_churn["Churned_Customers"]
    / contract_churn["Total_Customers"]
) * 100

# Churn by payment method
payment_churn = df.groupby("PaymentMethod").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

payment_churn["Churn_Rate"] = (
    payment_churn["Churned_Customers"]
    / payment_churn["Total_Customers"]
) * 100

# Churn by internet service
internet_churn = df.groupby("InternetService").agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

internet_churn["Churn_Rate"] = (
    internet_churn["Churned_Customers"]
    / internet_churn["Total_Customers"]
) * 100

# Find highest churn categories
highest_contract = contract_churn["Churn_Rate"].idxmax()
highest_payment = payment_churn["Churn_Rate"].idxmax()
highest_internet = internet_churn["Churn_Rate"].idxmax()

# Generate insights
insights = f"""
TELECOM CUSTOMER CHURN BUSINESS INSIGHTS

Total Customers: {len(df)}

Churned Customers: {(df["Churn"] == "Yes").sum()}

Active Customers: {(df["Churn"] == "No").sum()}

Churn Rate: {(df["Churn"] == "Yes").mean() * 100:.2f}%

Average Monthly Charges: {df["MonthlyCharges"].mean():.2f}

Average Customer Tenure: {df["tenure"].mean():.2f} months

Highest Churn Contract: {highest_contract}

Highest Churn Payment Method: {highest_payment}

Highest Churn Internet Service: {highest_internet}

Average Total Charges: {df["TotalCharges"].mean():.2f}
"""

# Save insights
with open("../reports/business_insights.txt", "w") as file:
    file.write(insights)

print(insights)

#  AUTOMATIC PDF REPORT

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

# Create PDF
pdf = SimpleDocTemplate(
    "../reports/Telecom_Churn_Report.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
content = []

# Executive Summary
content.append(
    Paragraph("Telecom Customer Churn Analysis", styles["Title"])
)

content.append(Spacer(1, 20))

content.append(
    Paragraph("Executive Summary", styles["Heading1"])
)

content.append(
    Paragraph(
        f"""
        This report analyzes {len(df)} telecom customers to understand
        customer churn, contract preferences, payment methods,
        monthly charges, and customer tenure.
        The overall churn rate is
        {(df["Churn"] == "Yes").mean() * 100:.2f}%.
        The analysis identifies customer groups that may require
        improved retention strategies.
        """,
        styles["BodyText"]
    )
)

content.append(Spacer(1, 20))

# KPI Table
content.append(
    Paragraph("Key Performance Indicators", styles["Heading1"])
)

kpi_data = [
    ["KPI", "Value"],
    ["Total Customers", len(df)],
    ["Churned Customers", (df["Churn"] == "Yes").sum()],
    ["Active Customers", (df["Churn"] == "No").sum()],
    ["Churn Rate", f"{(df['Churn'] == 'Yes').mean() * 100:.2f}%"],
    ["Average Monthly Charges", f"{df['MonthlyCharges'].mean():.2f}"],
    ["Average Tenure", f"{df['tenure'].mean():.2f} months"]
]

table = Table(kpi_data)

table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("ALIGN", (0, 0), (-1, -1), "LEFT")
]))

content.append(table)
content.append(Spacer(1, 20))

# Business Insights
content.append(
    Paragraph("Business Insights", styles["Heading1"])
)

content.append(
    Paragraph(
        f"""
        Highest churn contract: {highest_contract}<br/>
        Highest churn payment method: {highest_payment}<br/>
        Highest churn internet service: {highest_internet}
        """,
        styles["BodyText"]
    )
)

# Add charts
content.append(Spacer(1, 20))

content.append(
    Paragraph("Data Visualizations", styles["Heading1"])
)

chart_files = [
    "../visualizations/customer_churn_pie.png",
    "../visualizations/monthly_charges_histogram.png",
    "../visualizations/contract_count.png",
    "../visualizations/internet_service.png",
    "../visualizations/payment_method.png",
    "../visualizations/tenure_histogram.png",
    "../visualizations/monthly_charges_boxplot.png",
    "../visualizations/tenure_vs_charges.png",
    "../visualizations/correlation_heatmap.png",
    "../visualizations/pair_plot.png"
]

for chart in chart_files:
    content.append(Image(chart, width=400, height=250))
    content.append(Spacer(1, 15))

# Generate PDF
pdf.build(content)

print("PDF report generated successfully!")


