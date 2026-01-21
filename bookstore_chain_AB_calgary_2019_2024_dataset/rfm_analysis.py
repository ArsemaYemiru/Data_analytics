import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

DATA_DIR = os.path.dirname(__file__)
INPUT = os.path.join(DATA_DIR, 'bookstore_customers_expanded.csv')
OUTPUT_DIR = DATA_DIR

def main():
    df = pd.read_csv(INPUT)

    # Step 3: Data cleaning
    df = df.drop_duplicates()

    # Convert date fields
    for col in ['signup_date', 'first_purchase_date', 'last_purchase_date']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    # Monetary fields
    if 'total_spent' in df.columns:
        df['total_spent'] = pd.to_numeric(df['total_spent'], errors='coerce')

    # Null summary
    nulls = df.isnull().sum()
    print("Nulls per column:\n", nulls)
    nulls.to_csv(os.path.join(OUTPUT_DIR, 'nulls_summary.csv'))

    # Prepare data for RFM
    # Use available aggregated fields: last_purchase_date, total_purchases, total_spent
    rfm_source = df.copy()

    if 'last_purchase_date' not in rfm_source.columns:
        raise SystemExit('Required column last_purchase_date not found')

    reference_date = rfm_source['last_purchase_date'].max()
    if pd.isnull(reference_date):
        reference_date = pd.to_datetime(datetime.today())

    rfm = rfm_source[['customer_id', 'last_purchase_date']].copy()
    # Recency: days since last purchase
    rfm['Recency'] = (reference_date - rfm['last_purchase_date']).dt.days

    # Frequency and Monetary
    if 'total_purchases' in rfm_source.columns:
        rfm['Frequency'] = pd.to_numeric(rfm_source['total_purchases'], errors='coerce')
    else:
        rfm['Frequency'] = 0

    if 'total_spent' in rfm_source.columns:
        rfm['Monetary'] = pd.to_numeric(rfm_source['total_spent'], errors='coerce')
    else:
        rfm['Monetary'] = 0.0

    rfm = rfm[['customer_id', 'Recency', 'Frequency', 'Monetary']]
    rfm.to_csv(os.path.join(OUTPUT_DIR, 'rfm_table.csv'), index=False)

    # Save a screenshot (image) of the first 20 rows of RFM
    save_table_image(rfm.head(20), os.path.join(OUTPUT_DIR, 'rfm_table_head.png'))

    # Objective 2: Descriptive summary
    desc = rfm[['Recency', 'Frequency', 'Monetary']].describe()
    desc.to_csv(os.path.join(OUTPUT_DIR, 'rfm_describe.csv'))

    # Plots
    sns.set(style='whitegrid')

    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Recency'].dropna(), bins=30)
    plt.title('Distribution of Customer Recency')
    plt.xlabel('Days Since Last Purchase')
    plt.ylabel('Number of Customers')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'recency_hist.png'))
    plt.close()

    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Frequency'].dropna(), bins=30)
    plt.title('Distribution of Purchase Frequency')
    plt.xlabel('Number of Purchases')
    plt.ylabel('Number of Customers')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'frequency_hist.png'))
    plt.close()

    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Monetary'].dropna(), bins=30)
    plt.title('Distribution of Customer Spending')
    plt.xlabel('Total Spending')
    plt.ylabel('Number of Customers')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'monetary_hist.png'))
    plt.close()

    print('RFM analysis completed. Outputs: rfm_table.csv, rfm_table_head.png, recency_hist.png, frequency_hist.png, monetary_hist.png, rfm_describe.csv')


def save_table_image(df, path):
    # Render dataframe as matplotlib table and save as image
    from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
    fig, ax = plt.subplots(figsize=(10, 0.5 + 0.3 * len(df)))
    ax.axis('off')
    table = ax.table(cellText=df.values, colLabels=df.columns, cellLoc='center', loc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.2)
    plt.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)

if __name__ == '__main__':
    main()
