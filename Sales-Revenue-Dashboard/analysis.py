import pandas as pd
from pathlib import Path

base_dir = Path(__file__).resolve().parent
source_file = base_dir / "data" / "sales_data.csv"
if not source_file.exists():
    source_file = base_dir / "sales_data.csv"

if not source_file.exists():
    raise FileNotFoundError(
        f"Could not find sales_data.csv. Place it in {base_dir} or {base_dir / 'data'}"
    )
if source_file.stat().st_size == 0:
    raise ValueError(
        f"The file {source_file} exists but is empty. Please populate it with sales data."
    )

# Load dataset
df = pd.read_csv(source_file)

# Show first rows
print(df.head())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove null values
df.dropna(inplace=True)

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Create Month column
df['Month'] = df['Date'].dt.strftime('%B')

# Total Revenue
total_revenue = df['Sales'].sum()

print("\nTotal Revenue:", total_revenue)

# Top Products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

print("\nTop Performing Products:")
print(top_products.head())

# Save cleaned data
output_dir = source_file.parent if source_file.parent.name == "data" else base_dir
output_dir.mkdir(parents=True, exist_ok=True)
cleaned_file = output_dir / "cleaned_sales_data.csv"
df.to_csv(cleaned_file, index=False)

print(f"\nCleaned dataset saved to: {cleaned_file}")