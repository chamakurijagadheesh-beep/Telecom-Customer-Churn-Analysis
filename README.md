# Telecom Customer Churn Analysis

**Author:** Jagadheesh Chamakuri  
**Email:** [chamakurijagadheesh@gmail.com](mailto:chamakurijagadheesh@gmail.com)  
**Project Type:** Personal Data Analysis Project  
**Domain:** Telecommunications  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly

## Project Overview

This project explores customer churn in a telecommunications dataset. It uses Python to inspect and clean customer data, summarize important numerical variables, and visualize customer churn patterns.

The analysis focuses on customer tenure, monthly charges, total charges, and churn status. It also compares average monthly charges for customers who stayed with the company and customers who churned across different tenure groups.

## Objectives

- Inspect the dataset structure, column data types, missing values, and duplicate records.
- Convert `TotalCharges` to a numeric data type.
- Handle blank `TotalCharges` values for customers with zero tenure.
- Standardize column names and export a cleaned dataset.
- Explore distributions of tenure, monthly charges, and total charges.
- Examine the overall churn distribution.
- Group customers by tenure and compare monthly charges by churn status.
- Create static and interactive visualizations.

## Dataset

The supplied dataset contains **7,043 customer records and 21 columns**.

The data includes customer attributes such as:
- Demographics: gender, senior-citizen status, partner, and dependents.
- Services: phone service, internet service, online security, backup, device protection, tech support, and streaming services.
- Account details: tenure, contract, paperless billing, and payment method.
- Charges and outcome: monthly charges, total charges, and churn status.

Two dataset files are included:
- `data/telco_customer_churn_raw.csv` – original supplied dataset.
- `data/telco_churn_cleaned.csv` – cleaned dataset supplied with the project.

## Data Cleaning

The cleaning workflow in the supplied Python analysis includes:
1. Convert `TotalCharges` from text to numeric using `pandas.to_numeric(..., errors="coerce")`.
2. Treat blank `TotalCharges` values for customers with `tenure = 0` as zero, as described in the original script.
3. Check and remove duplicate rows.
4. Standardize column names to lowercase with underscores.
5. Export the cleaned data to CSV.

The supplied cleaned dataset has 7,043 rows, 21 columns, and no missing values or duplicate rows.

## Analysis & Visualizations

The Python analysis covers:
- Summary statistics (mean, median, mode, and descriptive statistics) for tenure, monthly charges, and total charges.
- Histograms to inspect numerical distributions.
- Box plots to examine spread and potential outliers.
- Churn counts and churn percentages.
- Customer distribution across tenure groups: `0–12 months`, `13–36 months`, and `37+ months`.
- Average monthly charges by tenure group, split by customers who stayed and customers who churned.
- Static charts using Matplotlib and Seaborn.
- Interactive charts using Plotly Express.

## Key Python Libraries

- **Pandas** – data loading, cleaning, transformation, and grouping.
- **NumPy** – numerical operations for chart positioning.
- **Matplotlib** – chart creation.
- **Seaborn** – statistical visualizations.
- **Plotly Express** – interactive charts.

## Repository Structure

```text
Telecom-Customer-Churn-Analysis/
├── README.md
├── requirements.txt
├── data/
│   ├── telco_customer_churn_raw.csv
│   └── telco_churn_cleaned.csv
└── src/
    └── telecom_customer_churn_analysis.py
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Telecom-Customer-Churn-Analysis.git
cd Telecom-Customer-Churn-Analysis
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python src/telecom_customer_churn_analysis.py
```

The script reads the cleaned CSV from the `data/` folder and displays summary outputs and visualizations. Matplotlib charts are shown during execution; Plotly charts open in the configured browser or notebook environment.

## Key Skills

Python, Data Cleaning, Data Preprocessing, Exploratory Data Analysis (EDA), Pandas, NumPy, Matplotlib, Seaborn, Plotly, Data Visualization, Customer Churn Analysis, Statistical Analysis.

## Author

**Jagadheesh Chamakuri**  
Email: [chamakurijagadheesh@gmail.com](mailto:chamakurijagadheesh@gmail.com)

---

*This is a portfolio and learning project based on the supplied telecommunications customer churn dataset. The analysis describes patterns in the dataset and does not establish that any factor causes churn.*
