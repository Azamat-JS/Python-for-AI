import os

# Check if we're in the right place
print("Current directory:", os.getcwd())

# Build the path from this script's location, so it works from any folder
script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "data", "sales.csv")

# Check if our data file exists
if os.path.exists(data_path):
    print(f"✅ Found {data_path}")
else:
    print(f"❌ Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder!")