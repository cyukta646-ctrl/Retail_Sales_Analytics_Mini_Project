# Retail Sales Analytics Dashboard

A beginner-friendly Python mini project that explores retail sales data using interactive charts.

## Features
- KPI cards: revenue, profit, orders, units sold and average order value
- Monthly revenue trend (line chart)
- Revenue by category (bar chart)
- Regional revenue share (donut chart)
- Profit by category (bar chart)
- Top 10 products by revenue
- Interactive date, region and category filters
- Automatic business insights
- Filtered data preview and CSV download

## Tech stack
Python, Pandas, Streamlit, Plotly and CSV.

## Setup (Windows)
1. Extract the ZIP file.
2. Open the extracted `retail_sales_analytics` folder in VS Code.
3. Open the VS Code terminal.
4. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

7. Run the dashboard:

   ```powershell
   streamlit run app.py
   ```

8. Streamlit will open the dashboard in your browser (usually at `http://localhost:8501`).

## Dataset
`data/retail_sales.csv` contains 850 generated sample order records dated across 2024 and 2025. It is synthetic data, not real company data.

## Suggested viva explanation
"This project is a Retail Sales Analytics Dashboard developed using Python. Pandas is used to clean, filter and aggregate the data. Plotly creates interactive visualizations, and Streamlit provides the web interface. The dashboard helps users understand revenue trends, category performance, regional contribution and product performance."

## Folder structure
```text
retail_sales_analytics/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── retail_sales.csv
```
