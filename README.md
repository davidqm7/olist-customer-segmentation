# Olist E-Commerce: Customer Segmentation & Revenue Analysis

## 📌 Executive Summary
**Objective:** Analyze the Olist E-commerce dataset (100k+ orders) to identify customer segments and recommend strategies to increase retention.

**Key Findings:**
1.  **Top 6% Driving Value:** The "Champions" segment makes up only ~6% of the customer base but spends **2x more per person** ($305 avg) than the general population.
2.  **Churn Risk:** There is a massive "At Risk" segment (15k customers) representing **$2.5M in past revenue** that is in danger of churning.
3.  **Revenue Concentration:** While casual buyers ("Others") drive volume, high-value segments drive profitability.

**Strategic Recommendations:**
* **For "At Risk" (High Spenders, Low Recency):** Launch an automated email campaign offering a 15% discount to re-engage them. Converting just 5% of this group would recover ~$125,000 in revenue.
* **For "Champions":** Do not discount. Instead, offer early access to new products to build community and exclusivity.

---

## 🛠️ Technical Approach
**Tools:** Python, SQLite, Pandas, Seaborn.

### 1. Data Engineering (ETL)
* Ingested 4 raw CSV files into a **SQLite database** to simulate a real-world data warehouse.
* Performed complex **SQL Joins** to merge `Customers`, `Orders`, and `Payments` into a single analytical view.
* Handled missing values and filtered out cancelled orders to ensure data integrity.

### 2. The RFM Model
I built a customer scorecard based on:
* **Recency:** Days since last purchase (simulated "today" as max date + 1).
* **Frequency:** Total number of completed orders.
* **Monetary:** Total value of payments (including shipping).

Customers were scored (1-5) and segmented into cohorts (Champions, Loyal, At Risk, etc.).

---

## 📊 Visualizations

### 1. Revenue Impact by Segment
*This chart highlights the massive financial potential of the "At Risk" group.*
![Revenue Chart](images/segment_revenue.png)

### 2. Segment Distribution
*A breakdown of our customer base size.*
![Distribution Chart](images/segment_distribution.png)

---

## 📂 Project Structure
* `src/setup_database.py`: ETL script to load CSVs into SQL.
* `src/extract_data.py`: SQL query to generate the analytical dataset.
* `src/rfm_analysis.py`: Python logic for RFM scoring and segmentation.
* `src/visualize_results.py`: Matplotlib/Seaborn code for dashboarding.