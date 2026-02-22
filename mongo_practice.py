import numpy as np
import pandas as pd
from pymongo import MongoClient
import certifi
import os

# ==========================================
# 1. GENERATE DATA (NumPy & Pandas)
# ==========================================
print("Generating synthetic data...")
np.random.seed(42) # For reproducible results
num_records = 200

# Using NumPy to generate random prices, quantities, and pick categories
data = {
    'product_id': np.arange(1, num_records + 1),
    'category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys'], num_records),
    'price': np.round(np.random.uniform(10.0, 500.0, num_records), 2),
    'quantity': np.random.randint(1, 50, num_records)
}


# Load into a Pandas DataFrame
df = pd.DataFrame(data)

# ==========================================
# 2. GENERATE FILE DATA
# ==========================================
file_path = 'synthetic_sales_data.csv'
df.to_csv(file_path, index=False)
print(f"Data saved to {file_path}")

# ==========================================
# 3. MONGODB SETUP
# ==========================================
# Connect to MongoDB (Default localhost port)
# If using MongoDB Atlas, paste your connection string here instead
client = MongoClient('mongodb+srv://cseresnyesferenc_db_user:5PunLwEEsXyGHKhK@cluster0.3x5d97c.mongodb.net/?appName=Cluster0'
, tlsCAFile=certifi.where())
# Create (or connect to) a database called 'practice_db'
db = client['practice_db']

# Create (or connect to) a collection called 'sales_data'
# (Collections in Mongo are like Tables in SQL)
collection = db['sales_data']

# Clear the collection so you can run this script multiple times cleanly
collection.delete_many({})

# ==========================================
# 4. LOAD FILE AND INSERT INTO MONGODB
# ==========================================
print("Reading file and inserting to MongoDB...")
# Read the CSV back into Pandas
df_from_file = pd.read_csv(file_path)

# CRITICAL STEP: MongoDB stores data as BSON (similar to JSON/Python Dictionaries).
# We must convert the Pandas DataFrame to a list of dictionaries.
records = df_from_file.to_dict(orient='records')
print(records)

# Insert the data into MongoDB
collection.insert_many(records)
print(f"Successfully inserted {len(records)} records into MongoDB.")

# ==========================================
# 5. QUERY MONGODB (To prove it worked)
# ==========================================
print("\n--- Query Results: Expensive Electronics ---")
# Let's find Electronics that cost more than $300
query = {
    "category": "Electronics",
    "price": {"$gt": 300} # $gt is MongoDB syntax for "Greater Than"
}

# Execute query and limit to top 3 results
results = collection.find(query).limit(3)

for doc in results:
    # Notice MongoDB automatically added an '_id' field to your data
    print(f"ID: {doc['_id']} | Product: {doc['product_id']} | Price: ${doc['price']}")