import numpy as np
import pandas as pd
import mongoDbConnection

# ==========================================
# 1. SETUP MONGODB CONNECTION
# ==========================================
# (Replace with your actual Atlas connection string if you aren't using localhost)
client = mongoDbConnection.create_connection()
db = client['practice_db']

# Define TWO collections now
sales_col = db['sales_data']
products_col = db['product_details']

# Clear them for a clean run
sales_col.delete_many({})
products_col.delete_many({})

# ==========================================
# 2. GENERATE AND INSERT DATA (Table 1: Sales)
# ==========================================
print("Generating and inserting Sales Data...")
np.random.seed(42)
num_records = 200

sales_data = {
    'product_id': np.arange(1, num_records + 1),
    'category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys'], num_records),
    'price': np.round(np.random.uniform(10.0, 500.0, num_records), 2),
    'quantity': np.random.randint(1, 50, num_records)
}
sales_col.insert_many(pd.DataFrame(sales_data).to_dict(orient='records'))

# ==========================================
# 3. GENERATE AND INSERT DATA (Table 2: Products)
# ==========================================
print("Generating and inserting Product Details...")
np.random.seed(99) # Different seed for different random data

product_details_data = {
    'product_id': np.arange(1, num_records + 1), # Same IDs so we can join!
    'manufacturer': np.random.choice(['TechCorp', 'Acme', 'Global Goods', 'Stark Ind.'], num_records),
    'user_rating': np.round(np.random.uniform(1.0, 5.0, num_records), 1)
}
products_col.insert_many(pd.DataFrame(product_details_data).to_dict(orient='records'))

print("All data successfully stored in two separate MongoDB collections!")

# ==========================================
# 4. FETCH DATA FROM BOTH COLLECTIONS
# ==========================================
print("\n--- Pulling to Pandas & Joining ---")

# Pull both collections into RAM as DataFrames (excluding the MongoDB '_id')
df_sales = pd.DataFrame(list(sales_col.find({}, {"_id": 0})))
df_products = pd.DataFrame(list(products_col.find({}, {"_id": 0})))



# ==========================================
# 5. THE PANDAS JOIN (Merge)
# ==========================================
# This is your in-memory SQL INNER JOIN!


#df_merged = pd.merge(df_sales, df_products, on='product_id', how='inner')
df_merged = df_sales.merge(df_products, on='product_id', how='inner')

# Let's prove it worked by doing some group math:
# "What is the average price and average rating for each Manufacturer?"
print("\nAverage Price and Rating by Manufacturer:")

# Group by Manufacturer, grab the Price and Rating columns, get the mean, and round to 2 decimals
summary = df_merged.groupby('manufacturer')[['price', 'user_rating']].mean().round(2).reset_index()

print(summary.to_string(index=False))