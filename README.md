# Transaction Analytics Dashboard

## Project Overview

The Transaction Analytics Dashboard is a Business Intelligence (BI) application developed using Python, SQL, Plotly, and Streamlit.

The application extracts transaction data from a SQL database, performs data cleaning and transformation, calculates key performance indicators (KPIs), and presents insights through an interactive dashboard.

---

## Project Objective

The objective of this project is to monitor transaction performance and provide stakeholders with real-time insights into:

- Transaction volume
- Transaction value
- Success and failure rates
- Fraudulent activities
- Network performance metrics
- Transaction trends

---

## Technologies Used

- Python
- SQL
- Pandas
- Plotly
- Streamlit
- Git
- GitHub

---

## Features

### Data Engineering

- SQL Database Connection
- Data Cleaning Pipeline
- Data Transformation Process

### KPI Monitoring

- Total Transactions
- Total Transaction Amount
- Success Rate
- Failed Transactions
- Fraud Transactions
- Average Latency

### Interactive Dashboard

- Date Range Filter
- Transaction Type Filter
- Searchable Transaction Table
- Interactive Charts

---

## Project Structure

```plaintext
BI_Appli/
│
├── Config/
│   └── database.py
│
├── Dashboard/
│   ├── kpi_calculation.py
│   ├── charts.py
│   └── test_dashboard.py
│
├── ETL/
│   └── data_transformation.py
│
├── Pipeline/
│   └── run_pipeline.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Data Pipeline

```bash
python -m Pipeline.run_pipeline
```

### Launch Dashboard

```bash
streamlit run app.py
```

---

## Author

Name: Your Name

Role: Data Analyst / Data Scientist

GitHub: Your GitHub Profile