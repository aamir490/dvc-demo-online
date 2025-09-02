import pandas as pd
import numpy as np
import os

# -----------------------------
# Set absolute paths
# -----------------------------
project_dir = '/content/drive/MyDrive/MLOPS/dvc-demo'  # Project folder
data_dir = os.path.join(project_dir, 'data')          # Data folder inside project

# Ensure project folder exists
os.makedirs(project_dir, exist_ok=True)

# Create 'data' folder if it does not exist
os.makedirs(data_dir, exist_ok=True)

# -----------------------------
# Read dataset from GitHub
# -----------------------------
df = pd.read_csv(
    'https://raw.githubusercontent.com/araj2/customer-database/master/Ecommerce%20Customers.csv'
)

print("First 5 rows of the dataset:")
print(df.head(5))

# -----------------------------
# Data cleaning
# -----------------------------
df = df.iloc[:, 3:]                        # Keep only columns from index 3 onwards
df = df[df['Length of Membership'] > 1]    # Filter rows with membership length > 1
df.drop(columns=['Avg. Session Length', 'Yearly Amount Spent'], inplace=True)  # Drop unnecessary column

# -----------------------------
# Save cleaned dataset
# -----------------------------
csv_path = os.path.join(data_dir, 'customer.csv')
df.to_csv(csv_path, index=False)

# -----------------------------
# Success message and verification
# -----------------------------
if os.path.exists(csv_path):
    print(f"✅ Data ingestion completed successfully! CSV saved at: {csv_path}")
    print("Current files in 'data' folder:", os.listdir(data_dir))
else:
    print("❌ CSV not created. Check paths and permissions.")

