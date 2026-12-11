import pandas as pd

file_path = "data/raw/olist_order_reviews_dataset.csv"
reviews = pd.read_csv(file_path)

print("=" * 50)
print("REVIEW DATASET OVERVIEW")
print("=" * 50)

print("Total Rows:", reviews.shape[0])
print("Total Columns:", reviews.shape[1])

print("\nColumn Names:")
print(reviews.columns.tolist())

print("\nMissing Values:")
print(reviews.isnull().sum())

print("\nDuplicate Rows:")
print(reviews.duplicated().sum())

print("\nReview Score Distribution:")
print(reviews["review_score"].value_counts().sort_index())

print("\nReview Score Statistics:")
print(reviews["review_score"].describe())

print("\nMissing Review Titles:")
print(reviews["review_comment_title"].isnull().sum())

print("\nMissing Review Messages:")
print(reviews["review_comment_message"].isnull().sum())

print("\nDuplicate Review IDs:")
print(reviews["review_id"].duplicated().sum())

print("\nDuplicate Order IDs:")
print(reviews["order_id"].duplicated().sum())

print("\nUnique Review and Order Combinations:")
print(
    reviews[["review_id", "order_id"]]
    .drop_duplicates()
    .shape[0]
)

duplicate_review_ids = reviews[
    reviews["review_id"].duplicated(keep=False)
]

print("\nDuplicate Review ID Records:")
print(
    duplicate_review_ids.sort_values(
        "review_id"
    ).to_string(index=False)
)

print("\nDuplicate Review ID Summary:")
print(
    duplicate_review_ids.groupby("review_id").agg(
        record_count=("order_id", "count"),
        unique_orders=("order_id", "nunique"),
        review_scores=("review_score", "nunique")
    ).sort_values(
        "record_count",
        ascending=False
    ).to_string()
)

print("\nDuplicate Order Review Summary:")
print(
    reviews.groupby("order_id").size()
    .value_counts()
    .sort_index()
)

print("\nReview ID Relationship:")
print(
    reviews.groupby("review_id").agg(
        record_count=("order_id", "count"),
        unique_orders=("order_id", "nunique"),
        unique_scores=("review_score", "nunique")
    ).query(
        "record_count > 1"
    ).value_counts(
        ["unique_orders", "unique_scores"]
    ).sort_index()
)

print("\nOrders With Multiple Reviews:")
print(
    reviews.groupby("order_id").agg(
        review_count=("review_id", "count"),
        unique_review_ids=("review_id", "nunique"),
        unique_scores=("review_score", "nunique")
    ).query(
        "review_count > 1"
    ).to_string()
)

review_id_summary = reviews.groupby("review_id").agg(
    record_count=("order_id", "count"),
    unique_orders=("order_id", "nunique"),
    unique_scores=("review_score", "nunique")
)

print("\nReview ID Relationship Summary:")
print(
    review_id_summary.query("record_count > 1")
    .groupby(["record_count", "unique_orders", "unique_scores"])
    .size()
    .to_string()
)

order_review_summary = reviews.groupby("order_id").agg(
    review_count=("review_id", "count"),
    unique_review_ids=("review_id", "nunique"),
    unique_scores=("review_score", "nunique")
)

print("\nOrders With Multiple Reviews Summary:")
print(
    order_review_summary.query("review_count > 1")
    .groupby(["review_count", "unique_review_ids", "unique_scores"])
    .size()
    .to_string()
)