# 📦 Inventory Fast / Slow Movers Dashboard

An end-to-end **inventory analytics solution** that transforms raw sales and stock data into **actionable inventory decisions** through automated data cleaning, sales velocity analysis, mover classification, stock risk detection, and business-ready reorder recommendations.

---

## Overview

This project implements a complete analytics pipeline designed for retail and inventory-driven businesses to **understand product movement**, **prevent stock-outs**, and **reduce excess inventory**.

The system ingests raw monthly sales and inventory data, processes it reliably, and produces **decision-ready outputs** including product classifications, stock risk indicators, reorder actions, and visual summaries.

---

## Key Capabilities

- Automated data cleaning and validation  
- Product-level sales aggregation and metrics  
- Sales velocity and stock coverage analysis  
- Fast / Medium / Slow mover classification  
- Rule-based reorder decision and quantity calculation  
- Business-friendly text reports  
- Professional visualizations for management review  

---

## Project Structure

inventory-fast-slow-movers/
│
├── data/
│ ├── raw/
│ │ └── sales_inventory_data.csv
│ └── processed/
│ ├── cleaned_sales_inventory_data.csv
│ ├── monthly_product_sales.csv
│ ├── product_stock_status.csv
│ └── fast_slow_movers.csv
│
├── notebooks/
│ └── inventory_fast_slow_analysis.ipynb
│
├── src/
│ ├── data_loading.py
│ ├── preprocessing.py
│ ├── sales_metrics.py
│ ├── stock_analysis.py
│ ├── mover_classification.py
│ └── reorder_suggestions.py
│
├── outputs/
│ ├── charts/
│ │ ├── monthly_sales_trend.png
│ │ ├── fast_vs_slow_products.png
│ │ └── stock_risk_products.png
│ └── reports/
│ └── inventory_reorder_insights.txt
│
├── requirements.txt
├── pipeline.txt
├── structure.txt
└── README.md


---

## Analytics Workflow

1. Data ingestion and validation  
2. Data cleaning and standardization  
3. Product-level sales metric calculation  
4. Stock coverage and risk analysis  
5. Fast / Medium / Slow mover classification  
6. Reorder decision and quantity estimation  
7. Visualization and business reporting  

---

## Deliverables

- **Charts**  
  - Monthly sales trend  
  - Fast vs Medium vs Slow movers  
  - Products at stock risk  

- **Business Report**  
  - Clear reorder actions and quantities (TXT)

- **Processed Datasets**  
  - Cleaned and enriched inventory data (CSV)

---

## Technology Stack

- Python  
- pandas  
- matplotlib  
- Rule-based business logic  

---

## Business Value

- Prevents stock-outs for fast-moving products  
- Reduces overstocking of slow movers  
- Improves reorder timing using supplier lead time  
- Converts raw data into **clear, explainable decisions**  
- Suitable for both technical and non-technical stakeholders  

---

## Use Cases

- Inventory planning and replenishment  
- Retail stock optimization  
- Operations and supply chain analysis  
- Beginner-to-intermediate analytics portfolio project  

---

## How to Run

1. Install dependencies:
pip install -r requirements.txt
2. Run the notebook:
notebooks/inventory_fast_slow_analysis.ipynb


## Status
Production-ready analytical workflow
Designed for clarity, reliability, and business usability


