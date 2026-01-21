RFM Analysis

How to run:

1. (Optional) Create and activate a Python environment and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the analysis script from the dataset folder:

```bash
python rfm_analysis.py
```

Outputs (saved in the same dataset folder):

- `rfm_table.csv` — full RFM table (customer_id, Recency, Frequency, Monetary)
- `rfm_table_head.png` — image screenshot of the first 20 rows of the RFM table
- `recency_hist.png`, `frequency_hist.png`, `monetary_hist.png` — distribution plots
- `rfm_describe.csv` — descriptive statistics for RFM
- `nulls_summary.csv` — null counts per column

Notes:
- The repository does not include transaction-level data. The script uses `bookstore_customers_expanded.csv` which contains `last_purchase_date`, `total_purchases`, and `total_spent`.
- Recency is calculated as days since `last_purchase_date` relative to the dataset's last date.
