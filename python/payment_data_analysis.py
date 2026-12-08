import pandas as pd

file_path = "data/raw/olist_order_payments_dataset.csv"
payments = pd.read_csv(file_path)

print("=" * 50)
print("PAYMENT DATASET OVERVIEW")
print("=" * 50)

print("Total Rows:", payments.shape[0])
print("Total Columns:", payments.shape[1])

print("\nColumn Names:")
print(payments.columns.tolist())

print("\nMissing Values:")
print(payments.isnull().sum())

print("\nDuplicate Rows:")
print(payments.duplicated().sum())

print("\nPayment Type Distribution:")
print(payments["payment_type"].value_counts(dropna=False))

print("\nPayment Value Statistics:")
print(payments["payment_value"].describe())

print("\nPayment Installment Statistics:")
print(payments["payment_installments"].describe())

print("\nZero or Negative Payment Values:")
print(payments[payments["payment_value"] <= 0].shape[0])

print("\nOrders with Multiple Payment Records:")
payment_counts = payments.groupby("order_id").size()
print((payment_counts > 1).sum())

print("\nDuplicate Order and Payment Sequence:")
print(
    payments.duplicated(
        subset=["order_id", "payment_sequential"]
    ).sum()
)

print("\nZero or Negative Payment Records:")
print(payments[payments["payment_value"] <= 0].to_string(index=False))

print("\nUndefined Payment Type Records:")
print(
    payments[
        payments["payment_type"] == "not_defined"
    ].to_string(index=False)
)

print("\nZero Installment Records:")
print(
    payments[
        payments["payment_installments"] == 0
    ].to_string(index=False)
)

print("\nPayment Value by Payment Type:")
print(
    payments.groupby("payment_type")["payment_value"]
    .agg(["count", "sum", "mean", "min", "max"])
)

print("\nZero Value Payment Records:")
print(payments[payments["payment_value"] == 0])

print("\nZero Value Records by Payment Type:")
print(
    payments[payments["payment_value"] == 0]
    ["payment_type"]
    .value_counts()
)

print("\nNegative Payment Records:")
print(payments[payments["payment_value"] < 0])