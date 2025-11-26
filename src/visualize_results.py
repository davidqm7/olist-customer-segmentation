import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- CONFIGURATION ---
INPUT_FILE = 'data/rfm_analysis_results.csv' # Path to the RFM analysis results CSV file
IMG_DIR = 'images'  # Directory to save the generated images

def create_visualizations():
    print("🎨 Generating Visualizations...")

    # Create images folder if it doesn't exist
    if not os.path.exists(IMG_DIR):
        os.makedirs(IMG_DIR)  # Create directory for images

    # Load Data
    df = pd.read_csv(INPUT_FILE)

    # Set the visual style
    sns.set_style("whitegrid")

    # --- VISUAL 1: Customer Count by Segment ---
    plt.figure(figsize=(10, 6))
    # Order the segments for better readability
    order = ['Champions', 'Loyal Customers', 'New Customers', 'At Risk', 'Lost', 'Others']
    
    ax = sns.countplot(y='Customer_Segment', data=df, order=order, palette='viridis') # Horizontal bar plot
    plt.title('Distribution of Customer Segments', fontsize=16)
    plt.xlabel('Number of Customers')
    plt.ylabel('Segment')
    
    # Add count labels to the bars
    for container in ax.containers:
        ax.bar_label(container)
        
    plt.tight_layout() # Adjust layout to prevent clipping
    plt.savefig(f'{IMG_DIR}/segment_distribution.png', dpi=300)  # Save the figure
    print("   ✅ Saved: segment_distribution.png")

    # --- VISUAL 2: Revenue by Segment (The "Money" Chart) ---
    # We need to sum the 'Monetary' column for each segment
    segment_revenue = df.groupby('Customer_Segment')['Monetary'].sum().reset_index()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Monetary', y='Customer_Segment', data=segment_revenue, order=order, palette='magma')  # Horizontal bar plot
    plt.title('Total Revenue by Customer Segment', fontsize=16)
    plt.xlabel('Total Revenue (Currency)')
    plt.ylabel('Segment')
    
    # Format X-axis to show readable numbers (e.g., 1M, 2M)
    current_values = plt.gca().get_xticks()
    plt.gca().set_xticklabels(['{:,.0f}'.format(x) for x in current_values])  # Format with commas
    
    plt.tight_layout()   # Adjust layout to prevent clipping
    plt.savefig(f'{IMG_DIR}/segment_revenue.png', dpi=300)   # Save the figure
    print("   ✅ Saved: segment_revenue.png")

    # --- VISUAL 3: Recency vs Frequency (Scatter Plot) ---
    # This shows "The Clusters". We visualize only a sample to avoid overplotting.
    plt.figure(figsize=(10, 6))
    sample_df = df.sample(n=5000, random_state=42) # Take a sample of 5k points
    
    sns.scatterplot(  # Scatter plot
        x='Recency', 
        y='Frequency', 
        hue='Customer_Segment',   # Color by segment
        data=sample_df,   # Use the sampled data
        palette='deep',  # Color palette
        alpha=0.6  # Transparency for better visibility
    )
    plt.title('Recency vs Frequency (Sample of 5000 Customers)', fontsize=16)
    plt.xlabel('Days Since Last Purchase')
    plt.ylabel('Number of Purchases')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')  # Place legend outside the plot
    
    plt.tight_layout()     # Adjust layout to prevent clipping
    plt.savefig(f'{IMG_DIR}/rfm_scatter.png', dpi=300)     # Save the figure
    print("   ✅ Saved: rfm_scatter.png")
    
    print("\n🎉 All plots saved to the 'images/' folder!")

if __name__ == "__main__":
    create_visualizations()