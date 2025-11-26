import pandas as pd
import datetime as dt

# --- CONFIGURATION ---
INPUT_FILE = 'data/rfm_data.csv'  # Path to the input CSV file containing RFM data 
OUTPUT_FILE = 'data/rfm_analysis_results.csv'  # Path to save the RFM analysis results

def run_rfm_analysis():
    print("Starting RFM Analysis...")

    #1. Load the RFM data
    df = pd.read_csv(INPUT_FILE)

    # 2. Data Preparation
    # Convert date column to datetime object
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp']) #

    # We use the max date in the dataset + 1 day
    snapshot_date = df['order_purchase_timestamp'].max() + dt.timedelta(days=1) 
    print(f"Snapshot Date set to: {snapshot_date.date()}")
    
    # 3. Calculate RFM Metrics
    # We group by the UNIQUE customer ID (the actual person)
    rfm = df.groupby('customer_unique_id').agg({  
        'order_purchase_timestamp': lambda x: (snapshot_date - x.max()).days, # Recency
        'order_id': 'count',                                                  # Frequency
        'payment_value': 'sum'                                                # Monetary
    })

     # Rename columns for clarity
    rfm.rename(columns={
        'order_purchase_timestamp': 'Recency',
        'order_id': 'Frequency',
        'payment_value': 'Monetary'
    }, inplace=True)

    print("\n📊 Raw RFM Metrics (First 5 rows):")
    print(rfm.head())

    # 4. Calculate RFM Scores (1-5 Scale)
    # We use pd.qcut() to divide the data into 5 equal buckets (quintiles).
    
    # Recency Score: Lower days = Better (Score 5). 
    # We swap labels=[5,4,3,2,1] so low days get high score.
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])

    # Frequency Score: Higher count = Better (Score 5).
    # NOTE: Since many customers only buy once, qcut might fail due to duplicate edges.
    # We use .rank(method='first') to break ties for Frequency.
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])

    # Monetary Score: Higher value = Better (Score 5).
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])

    # 5. Create "RFM Segment" String
    # Concatenate the scores (e.g., 5 + 5 + 5 = "555")
    rfm['RFM_Segment'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
    
    # 6. Create "RFM Score" (Sum)
    # Useful for general grouping (Max score is 15, Min is 3)
    rfm['RFM_Score'] = rfm[['R_Score', 'F_Score', 'M_Score']].sum(axis=1)

    # 7. Define Human-Readable Segments (The "Marketing" Logic)
    # This is a simplified regex logic to categorize users
    def segment_customer(row):
        r = int(row['R_Score'])
        f = int(row['F_Score'])
        m = int(row['M_Score'])
        
        if r >= 4 and f >= 4 and m >= 4:
            return 'Champions'
        elif r >= 3 and f >= 3 and m >= 3:
            return 'Loyal Customers'
        elif r >= 4 and f == 1:
            return 'New Customers'
        elif r <= 2 and f >= 4:
            return 'At Risk' # Used to buy often, but not recently
        elif r <= 2 and f <= 2 and m <= 2:
            return 'Lost'
        else:
            return 'Others'

    rfm['Customer_Segment'] = rfm.apply(segment_customer, axis=1)

    print("\n🏷️ Segment Distribution:")
    print(rfm['Customer_Segment'].value_counts())

    # 8. Export
    rfm.reset_index().to_csv(OUTPUT_FILE, index=False)
    print(f"\n✅ Analysis Complete. Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    run_rfm_analysis()


