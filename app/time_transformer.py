
import json
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from dateutil import parser


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

INPUT_FILE = DATA_DIR / "flattened_records.json"
TEST_FILE = DATA_DIR / "time_test_records.json"
OUTPUT_FILE = DATA_DIR / "timestamp_transformed.json"

# Legacy timestamps without timezone information
# are assumed to represent Indian Standard Time.
LOCAL_TIMEZONE = ZoneInfo("Asia/Kolkata")


def parse_timestamp(value):
    """Parse ISO, Unix seconds/milliseconds and legacy date strings."""

    if value is None or str(value).strip() == "":
        raise ValueError("Timestamp is empty")

    # Handle Unix timestamps.
    if isinstance(value, (int, float)):
        number = float(value)

        if abs(number) >= 100_000_000_000:
            number /= 1000

        return datetime.fromtimestamp(number, tz=timezone.utc)

    value = str(value).strip()

    # Handle numeric Unix timestamps stored as strings.
    try:
        number = float(value)

        if value.replace(".", "", 1).isdigit():
            if abs(number) >= 100_000_000_000:
                number /= 1000

            return datetime.fromtimestamp(
                number,
                tz=timezone.utc
            )
    except ValueError:
        pass

    # Parse ISO and other legacy date formats.
    parsed = parser.parse(value, dayfirst=True)

    # Assume IST when the original timestamp has no timezone.
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=LOCAL_TIMEZONE)

    return parsed


def transform_timestamp(value):
    """Convert timestamp into UTC ISO-8601 format."""

    parsed = parse_timestamp(value)

    original_offset = parsed.utcoffset()

    offset_hours = (
        original_offset.total_seconds() / 3600
        if original_offset is not None
        else 0
    )

    utc_timestamp = parsed.astimezone(timezone.utc)

    return {
        "timestamp_utc": (
            utc_timestamp.isoformat().replace("+00:00", "Z")
        ),
        "utc_offset_hours": round(offset_hours, 2)
    }


def process_records(records):
    """Transform timestamps in all records."""

    transformed_records = []

    for record in records:
        updated_record = record.copy()

        try:
            result = transform_timestamp(
                record.get("created_at")
            )

            updated_record["created_at_utc"] = (
                result["timestamp_utc"]
            )

            updated_record["utc_offset_hours"] = (
                result["utc_offset_hours"]
            )

            updated_record["transformation_status"] = "SUCCESS"

        except (ValueError, TypeError, OverflowError, OSError) as error:
            updated_record["transformation_status"] = "FAILED"
            updated_record["transformation_error"] = str(error)

        transformed_records.append(updated_record)

    return transformed_records


def main():
    print("\nStarting Step 5: Date and Time Transformation")
    print("----------------------------------------------")

    # Use the actual Step 4 output when available.
    # Otherwise use the dedicated test records.
    input_file = (
        INPUT_FILE if INPUT_FILE.exists() else TEST_FILE
    )

    if not input_file.exists():
        raise FileNotFoundError(
            "Neither flattened_records.json nor "
            "time_test_records.json was found."
        )

    with input_file.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("Input must contain a JSON list.")

    print(f"Input file: {input_file.name}")
    print(f"Records loaded: {len(records)}")

    transformed_records = process_records(records)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            transformed_records,
            file,
            indent=4,
            ensure_ascii=False
        )

    successful = sum(
        record["transformation_status"] == "SUCCESS"
        for record in transformed_records
    )

    failed = len(transformed_records) - successful

    print(f"Successful transformations: {successful}")
    print(f"Failed transformations: {failed}")
    print(f"Output saved: {OUTPUT_FILE}")

    print("\nDate and time transformation completed!")


if __name__ == "__main__":
    main()
