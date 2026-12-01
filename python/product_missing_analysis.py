
import pandas as pd
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
products_path = base_path / "data" / "raw" / "olist_products_dataset.csv"

products = pd.read_csv(products_path)

print("Total products:", len(products))

missing_summary = products.isna().sum()
missing_summary = missing_summary[missing_summary > 0]

print("\nMissing values:")
print(missing_summary)

print("\nProducts missing category:")
print(products["product_category_name"].isna().sum())

print("\nProducts missing physical dimensions:")
dimension_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

print(products[dimension_columns].isna().any(axis=1).sum())

print("\nMissing value combinations:")
print(
    products[
        products.isna().any(axis=1)
    ][
        ["product_id", "product_category_name"] + dimension_columns
    ].to_string(index=False)
)


print("\nMissing value summary:")
print(products.isna().sum())

print("\nProducts with missing category:")
print(products["product_category_name"].isna().sum())

dimension_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

print("\nMissing physical dimensions:")
print(products[dimension_columns].isna().sum())

print("\nTotal products with any missing dimension:")
print(products[dimension_columns].isna().any(axis=1).sum())

print("\nProducts missing category but dimensions available:")
category_missing = products["product_category_name"].isna()
dimensions_available = products[dimension_columns].notna().all(axis=1)

print((category_missing & dimensions_available).sum())

print("\nSample of 10 products with missing values:")
print(
    products[products.isna().any(axis=1)]
    .head(10)
    .to_string(index=False)
)

dimension_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

dimension_missing = products[
    products[dimension_columns].isna().any(axis=1)
]

print("\nProducts with missing physical dimensions:")
print(dimension_missing.to_string(index=False))
