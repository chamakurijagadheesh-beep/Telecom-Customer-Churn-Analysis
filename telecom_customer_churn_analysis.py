"""
Telecom Customer Churn Analysis
Author: Jagadheesh C. Chamakuri
Email: chamakurijagadheesh@gmail.com

Run from the repository root:
    python src/telecom_customer_churn_analysis.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "telco_churn_cleaned.csv"


def load_data(path: Path) -> pd.DataFrame:
    """Load the cleaned customer churn dataset."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Keep the CSV in the repository's data/ folder."
        )
    return pd.read_csv(path)


def inspect_data(df: pd.DataFrame) -> None:
    """Print basic dataset information and data-quality checks."""
    print("Dataset shape:", df.shape)
    print("\nFirst five rows:\n", df.head())
    print("\nData types:\n", df.dtypes)
    print("\nMissing values:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())


def summarize_numeric_columns(df: pd.DataFrame) -> None:
    """Summarize and visualize numerical customer variables."""
    numeric_columns = ["tenure", "monthlycharges", "totalcharges"]
    print("\nDescriptive statistics:\n", df[numeric_columns].describe())

    for column in numeric_columns:
        print(
            f"{column}: mean={df[column].mean():.2f}, "
            f"median={df[column].median():.2f}, "
            f"mode={df[column].mode().iloc[0]:.2f}"
        )

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for axis, column in zip(axes, numeric_columns):
        sns.histplot(df[column], bins=30, kde=True, ax=axis)
        axis.set_title(f"Distribution of {column}")
    fig.tight_layout()
    plt.show()

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for axis, column in zip(axes, numeric_columns):
        sns.boxplot(y=df[column], ax=axis)
        axis.set_title(f"Box plot: {column}")
    fig.tight_layout()
    plt.show()


def analyze_churn(df: pd.DataFrame) -> None:
    """Display churn counts and percentages."""
    print("\nChurn counts:\n", df["churn"].value_counts())
    print("\nChurn percentage:\n", (df["churn"].value_counts(normalize=True) * 100).round(2))

    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x="churn")
    plt.title("Customer Churn Count")
    plt.xlabel("Churn")
    plt.ylabel("Number of Customers")
    plt.tight_layout()
    plt.show()


def analyze_tenure_groups(df: pd.DataFrame) -> None:
    """Compare customer tenure groups and monthly charges by churn status."""
    analysis_df = df.copy()
    analysis_df["tenure_group"] = pd.cut(
        analysis_df["tenure"],
        bins=[-1, 12, 36, 72],
        labels=["0-12 months", "13-36 months", "37+ months"],
    )

    counts = analysis_df["tenure_group"].value_counts().sort_index()
    print("\nCustomer count by tenure group:\n", counts)

    plt.figure(figsize=(7, 6))
    plt.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4},
    )
    plt.title("Customer Distribution by Tenure Group")
    plt.tight_layout()
    plt.show()

    average_charges = (
        analysis_df.groupby(["tenure_group", "churn"], observed=True)["monthlycharges"]
        .mean()
        .unstack()
    )
    print("\nAverage monthly charges by tenure group and churn:\n", average_charges.round(2))

    x_positions = np.arange(len(average_charges))
    bar_width = 0.38
    fig, axis = plt.subplots(figsize=(10, 6))

    if "No" in average_charges.columns:
        axis.bar(
            x_positions - bar_width / 2,
            average_charges["No"],
            bar_width,
            label="Stayed",
        )
    if "Yes" in average_charges.columns:
        axis.bar(
            x_positions + bar_width / 2,
            average_charges["Yes"],
            bar_width,
            label="Churned",
        )

    axis.set_xticks(x_positions)
    axis.set_xticklabels(average_charges.index)
    axis.set_ylabel("Average Monthly Charges")
    axis.set_title("Average Monthly Charges by Tenure Group and Churn")
    axis.legend()
    fig.tight_layout()
    plt.show()

    plot_data = average_charges.reset_index().melt(
        id_vars="tenure_group",
        var_name="churn",
        value_name="average_monthly_charges",
    )
    interactive_chart = px.bar(
        plot_data,
        x="tenure_group",
        y="average_monthly_charges",
        color="churn",
        barmode="group",
        title="Average Monthly Charges by Tenure Group and Churn",
        labels={
            "tenure_group": "Tenure Group",
            "average_monthly_charges": "Average Monthly Charges",
            "churn": "Churn",
        },
    )
    interactive_chart.show()


def main() -> None:
    sns.set_theme(style="whitegrid")
    df = load_data(DATA_PATH)
    inspect_data(df)
    summarize_numeric_columns(df)
    analyze_churn(df)
    analyze_tenure_groups(df)


if __name__ == "__main__":
    main()
