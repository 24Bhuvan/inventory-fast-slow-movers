import pandas as pd
from pathlib import Path


def load_sales_inventory_data(
    file_path: str | Path
) -> pd.DataFrame:
    """
    Load sales and inventory CSV data into a pandas DataFrame.

    Parameters:
        file_path (str | Path): Path to the raw CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(
        file_path,
        dtype={
            "PRODUCT_ID": int,
            "MONTH": int,
            "UNIT_SALES": float,
            "PRODUCT_NAME": str,
            "SUPPLY_TIME": int,
            "QUANTITY_ON_HAND": int,
        }
    )

    return df
