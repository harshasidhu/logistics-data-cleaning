
from pathlib import Path
import pandas as pd


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the raw data directory
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Dataset file paths
SUPPLY_CHAIN_FILE = RAW_DATA_DIR / "DataCoSupplyChainDataset.csv"
DESCRIPTION_FILE = RAW_DATA_DIR / "DescriptionDataCoSupplyChain.csv"
ACCESS_LOGS_FILE = RAW_DATA_DIR / "tokenized_access_logs.csv"


def load_dataset(file_path):
    """Load a CSV file into a pandas DataFrame."""

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    return pd.read_csv(file_path, encoding="latin-1")


def inspect_dataset(df, dataset_name):
    """Display basic information about a dataset."""

    print(f"\n--- {dataset_name} ---")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum()}")


def load_supply_chain_data():
    return load_dataset(SUPPLY_CHAIN_FILE)


def load_description_data():
    return load_dataset(DESCRIPTION_FILE)


def load_access_logs():
    return load_dataset(ACCESS_LOGS_FILE)


if __name__ == "__main__":

    supply_chain_df = load_supply_chain_data()
    inspect_dataset(supply_chain_df, "Supply Chain Dataset")

    logs_df = load_access_logs()
    inspect_dataset(logs_df, "Access Logs Dataset")








