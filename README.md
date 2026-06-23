# 📦 Supply Chain Analytics Dashboard

## End-to-End Supply Chain Analytics Project using Python, MySQL, SQL & Power BI

---

## Project Overview

This project is a complete end-to-end Supply Chain Analytics solution developed using industry-standard data analytics tools and techniques. It demonstrates the complete analytics lifecycle, starting from raw data collection and cleaning to business intelligence dashboard development and actionable business recommendations.

The project simulates the work of a Data Analyst in a retail and supply chain organization such as Amazon, Walmart, Flipkart, Blinkit, Nestlé, or Unilever.

The objective is to transform raw transactional supply chain data into meaningful business insights that support strategic decision-making.

---

## Business Problem

Supply chain organizations generate millions of transactional records every day.

Business leaders need answers to questions such as:

* Which products generate the highest revenue?
* Which customer segments contribute the most revenue?
* Which regions perform the best?
* How efficient is the shipping process?
* Which products should receive priority inventory planning?
* How can delivery performance be improved?

Raw transactional data alone cannot answer these questions.

This project converts raw operational data into executive dashboards and business insights.

---

## Business Objectives

The primary objectives of this project are:

* Improve supply chain visibility
* Analyze customer purchasing behavior
* Evaluate product performance
* Identify regional revenue trends
* Monitor delivery performance
* Measure profitability
* Perform inventory prioritization using ABC Analysis
* Analyze demand variability using XYZ Analysis
* Build executive dashboards for business decision-making

---

## Technology Stack

| Tool       | Purpose                             |
| ---------- | ----------------------------------- |
| Python     | Data Cleaning & Feature Engineering |
| Pandas     | Data Manipulation                   |
| NumPy      | Numerical Analysis                  |
| Matplotlib | Data Visualization                  |
| Seaborn    | Exploratory Data Analysis           |
| MySQL      | Relational Database                 |
| SQL        | Business Analysis                   |
| Power BI   | Dashboard Development               |
| Excel      | Initial Data Validation             |
| Git        | Version Control                     |
| GitHub     | Project Hosting                     |

---

## Dataset

Dataset Used:

DataCo Supply Chain Dataset

The dataset contains real-world inspired transactional supply chain data including:

* Customers
* Products
* Categories
* Orders
* Sales
* Shipping Information
* Markets
* Regions
* Profit
* Delivery Status

Dataset Size

* Rows: 180,519
* Original Columns: 53
* Final Cleaned Columns: 57 (including engineered features)

---

## Analytics Workflow

Business Understanding

↓

Data Collection

↓

Data Cleaning

↓

Feature Engineering

↓

Exploratory Data Analysis

↓

SQL Database Design

↓

Business Analysis

↓

Power BI Dashboard

↓

Business Recommendations

↓

Documentation

---

## Project Structure

```
SupplyChainAnalytics/

├── data/
│   ├── raw/
│   ├── cleaned/
│   └── processed/
│
├── dashboard/
│   └── SupplyChainDashboard.pbix
│
├── notebooks/
│
├── reports/
│
├── scripts/
│
├── sql/
│
├── images/
│
├── README.md
│
└── requirements.txt
```

---

## Data Cleaning

The following preprocessing steps were performed:

* Removed unnecessary columns
* Converted date columns into datetime format
* Standardized column names
* Renamed columns using snake_case convention
* Removed duplicate records
* Validated missing values
* Preserved business-critical missing values for investigation
* Performed data quality checks
* Exported normalized datasets for SQL

---

## Feature Engineering

The following business metrics were created:

* Profit Margin
* Shipping Delay
* Monthly Revenue
* Revenue per Customer
* Average Order Value
* ABC Inventory Classification
* XYZ Demand Classification
* Revenue Contribution
* Profitability Analysis
