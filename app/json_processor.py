
import json
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "legacy_records.json"
OUTPUT_FILE = BASE_DIR / "data" / "flattened_records.json"

def load_json_data(file_path):
    """Read nested JSON records from a file."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Input JSON file not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("JSON input must contain a list of records.")

    print(f"Loaded {len(records)} JSON records.")

    return records

def flatten_json_data(records):
    """Flatten nested JSON objects into tabular columns."""

    if not records:
        return pd.DataFrame()

    dataframe = pd.json_normalize(records, sep="_")

    print("JSON flattening completed.")

    return dataframe

def filter_records(dataframe):
    """Remove invalid and duplicate records."""

    if dataframe.empty:
        return dataframe

    required_columns = [
        "id",
        "customer_name",
        "customer_email",
        "order_order_id"
    ]

    missing = [
        column for column in required_columns
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"Required columns are missing: {missing}"
        )

    dataframe = dataframe.dropna(
        subset=required_columns
    )

    dataframe = dataframe[
        dataframe["id"].astype(str).str.strip() != ""
    ]

    dataframe = dataframe[
        dataframe["customer_name"].astype(str).str.strip() != ""
    ]

    dataframe = dataframe.drop_duplicates(
        subset=["id"]
    )

    dataframe["order_amount"] = pd.to_numeric(
        dataframe["order_amount"],
        errors="coerce"
    )

    dataframe = dataframe.dropna(
        subset=["order_amount"]
    )

    dataframe = dataframe[
        dataframe["order_amount"] >= 0
    ]

    dataframe = dataframe.reset_index(drop=True)

    print(f"Valid records after filtering: {len(dataframe)}")

    return dataframe

def save_processed_data(dataframe):
    """Save flattened records as JSON."""

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    dataframe.to_json(
        OUTPUT_FILE,
        orient="records",
        indent=4
    )

    print(f"Processed data saved to: {OUTPUT_FILE}")

def main():
    print("\nStarting JSON Processing")
    print("------------------------")

    records = load_json_data(INPUT_FILE)

    flattened_data = flatten_json_data(records)

    filtered_data = filter_records(flattened_data)

    save_processed_data(filtered_data)

    print("\nJSON processing completed successfully!")

    print("\nFinal processed data:")
    print(filtered_data.to_string(index=False))

if __name__ == "__main__":
    main()