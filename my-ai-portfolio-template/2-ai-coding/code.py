
import pandas as pd

# Required columns for the commits dataset
required_columns = [
    "commit_hash",
    "author",
    "date",
    "message",
    "files_changed",
    "release_tag"
]

def validate_csv(file_path):
    try:
        # Read CSV using Pandas
        df = pd.read_csv(file_path)

        # Check whether the file is empty
        if df.empty:
            print("Error: CSV file is empty.")
            return

        # Check required columns
        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            print("Missing columns:", missing_columns)
            return

        # Check missing values
        print("Missing values:")
        print(df[required_columns].isnull().sum())

        # Check files_changed values
        df["files_changed"] = pd.to_numeric(
            df["files_changed"], errors="coerce"
        )

        if df["files_changed"].isnull().any():
            print("Warning: Invalid files_changed values found.")

        print("\nCSV validation completed.")
        print("Total commits:", len(df))
        print("\nFirst five records:")
        print(df.head())

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except pd.errors.EmptyDataError:
        print("Error: CSV contains no data.")

    except Exception as e:
        print("Unexpected error:", e)


# Run validation
validate_csv("commits.csv")
