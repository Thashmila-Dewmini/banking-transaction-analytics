# Banking Transaction Analytics & Dashboard

An end-to-end data analytics and business intelligence project built using Python, SQL, Google Sheets and Microsoft Power BI. The project analyses synthetic banking transaction data to identify transaction patterns, monitor customer activity, examine unusual transaction indicators and present business insights through an interactive dashboard.

## Project Overview

Financial institutions generate large volumes of transaction data. Analyzing this information can help organizations understand customer behavior, monitor transaction activity and identify transactions that may require further investigation.

This project demonstrates an end-to-end analytics workflow from synthetic data generation and exploratory data analysis to SQL-based analysis, spreadsheet reporting and interactive Power BI dashboard development.

**Dataset:** 20,000 synthetic transactions from 1,000 customers, covering January–November 2026.


## Dashboard Preview

![Banking Transaction Analytics Dashboard](reports/images/dashboard.png)


## Project Objectives

- Analyze banking transaction patterns and trends.
- Perform exploratory data analysis (EDA) using Python.
- Store and query transaction data using SQLite.
- Identify high-value transactions and unusual transaction patterns using rule-based indicators.
- Analyze customer transaction activity and transaction values.
- Develop an interactive dashboard for monitoring key banking metrics.

## Technology Stack

| Technology           | Purpose                                   |
| -------------------- | ----------------------------------------- |
| Python               | Data generation, cleaning and analysis    |
| Pandas & NumPy       | Data manipulation and preprocessing       |
| Matplotlib & Seaborn | Exploratory data visualisation            |
| SQLite               | Relational data storage                   |
| SQL                  | Transaction analysis and aggregation      |
| Google Sheets        | Spreadsheet analysis and reporting        |
| Power Query          | Data preparation and transformation       |
| Microsoft Power BI   | Interactive dashboard development         |
| DAX                  | Analytical measures and calculations      |
| Git & GitHub         | Version control and project documentation |

## Project Workflow

### 1. Synthetic Data Generation

Generated a synthetic banking transaction dataset using Python.

- 20,000 transaction records.
- 1,000 unique customers.
- Transaction dates from January to November 2026.
- Multiple transaction types, payment methods, merchant categories and locations.
- Transaction statuses including Completed, Pending and Failed.

The dataset includes transaction amounts, account balances, customer identifiers, transaction status and rule-based flag indicators.

### 2. Exploratory Data Analysis (EDA)

Used Python, Pandas and visualisation libraries to:

- Inspect dataset structure and statistical summaries.
- Check missing values and duplicate records.
- Analyse transaction amount distributions.
- Examine transaction types and locations.
- Investigate flagged transactions.
- Identify customer transaction patterns.
- Prepare an analysed dataset for downstream reporting.

### 3. SQL Analysis with SQLite

Created a relational SQLite database containing customer and transaction tables.

Developed 13 SQL analytical queries covering:

- Overall transaction statistics.
- Transaction type and location analysis.
- High-value transaction identification.
- Top customers by transaction value.
- Customer transaction frequency.
- Monthly transaction trends.
- Flagged transaction analysis.
- Customer-level aggregations using JOIN, GROUP BY, WHERE and HAVING.

### 4. Spreadsheet Analysis with Google Sheets

Created a summary report using spreadsheet formulas and analysis techniques.

- Overall transaction KPIs.
- Transaction type summaries.
- Transaction status analysis.
- Flagged versus non-flagged transaction counts.
- Customer-level transaction summaries.
- Top 10 customers by transaction count and transaction value.
- Monthly transaction summaries and trend visualisation.

### 5. Power BI Dashboard Development

Prepared and transformed the dataset using Power Query and developed DAX measures for key analytical metrics.

The interactive dashboard includes:

**Key Performance Indicators**

- Total Transactions
- Unique Customers
- Total Transaction Value
- Average Transaction Value
- Flagged Transactions

**Analytical Visualisations**

- Monthly transaction trends.
- Transaction count by transaction type.
- Transaction value by transaction type.
- Transaction value by location.
- Flagged transactions by reason.
- Top 10 customers by transaction value.
- Flagged transaction details table.

**Interactive Filters**

- Transaction date.
- Transaction status.
- Transaction type.
- Location.

## Key Analytical Findings

| Metric                    |            Result |
| ------------------------- | ----------------: |
| Total Transactions        |            20,000 |
| Unique Customers          |             1,000 |
| Total Transaction Value   | LKR 88,866,260.14 |
| Average Transaction Value |      LKR 4,443.31 |
| Maximum Transaction Value |    LKR 231,387.80 |
| Flagged Transactions      |               349 |

Additional findings:

- 18,854 transactions were completed.
- 774 transactions were pending.
- 372 transactions failed.
- 199 transactions were flagged as unusually large amounts.
- 150 transactions were flagged for repeated transaction patterns.
- May 2026 recorded the highest monthly transaction count, with 1,878 transactions.
- January 2026 recorded the highest monthly transaction value, approximately Rs. 8.58 million.

## Project Structure

```text
Banking-Transaction-Analytics/
│
├── data/
│   ├── raw/
│   │   └── banking_transactions.csv
│   └── processed/
│       └── banking_transactions_analysis.csv
│
├── database/
│   └── banking_analytics.db
│
├── notebooks/
│   └── 01_exploratory_data_analysis.ipynb
│
├── src/
│   ├── generate_data.py
│   └── create_database.py
│
├── sql/
│   └── 01_banking_analysis.sql
│
├── reports/
│
├── dashboard/
│   └── Power BI dashboard (.pbix)
│
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Thashmila-Dewmini/banking-transaction-analytics.git
cd Banking-Transaction-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Generate synthetic data

```bash
python src/generate_data.py
```

### 5. Create the SQLite database

```bash
python src/create_database.py
```

### 6. Explore and analyze the data

Open the exploratory data analysis notebook:

```text
notebooks/01_exploratory_data_analysis.ipynb
```

Run the notebook to explore the generated dataset and perform the analytical workflow.

### 7. Explore SQL queries

Open:

```text
sql/01_banking_analysis.sql
```

Execute the queries against the SQLite database.

### 8. Open the Power BI dashboard

Open the `.pbix` file in Microsoft Power BI Desktop to explore the interactive dashboard.

## Skills Demonstrated

- Data cleaning and preprocessing.
- Exploratory data analysis.
- SQL querying and relational database management.
- Data aggregation and analytical reporting.
- Business intelligence and dashboard development.
- Data visualization and interpretation.
- DAX measures and Power Query transformations.
- Customer and transaction behavior analysis.
- Data quality validation.

## Disclaimer

This project uses entirely synthetic banking transaction data created for educational and portfolio purposes. It does not contain real customer banking information.

Transaction flags are generated using predefined rules and represent indicators for further review, not confirmed fraudulent activities.

---

**Developed as a personal data analytics and business intelligence portfolio project.**
