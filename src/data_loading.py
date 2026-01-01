import pandas as pd
from pathlib import Path


def load_sales_inventory_data(
    file_path: str | Path
) -> pd.DataFrame:
    """
    Loads sales and inventory data from a CSV file.

    This function reads a raw sales and inventory dataset from the given file
    path, validates that the file exists, and ensures consistent data types
    for reliable downstream analysis.
    """

    # Convert the input file path to a Path object for safe file handling
    file_path = Path(file_path)

    # Check whether the file exists before attempting to load it
    if not file_path.exists():
        # Raise a clear error if the file is missing
        raise FileNotFoundError(f"File not found: {file_path}")

    # Read the CSV file into a pandas DataFrame
    # Explicit data types are defined to avoid incorrect automatic type inference
    df = pd.read_csv(
        file_path,
        dtype={
            "PRODUCT_ID": int,        # Unique identifier for each product
            "MONTH": int,             # Month number (e.g., 1 to 12)
            "UNIT_SALES": float,      # Number of units sold
            "PRODUCT_NAME": str,      # Name of the product
            "SUPPLY_TIME": int,       # Supplier lead time in days
            "QUANTITY_ON_HAND": int,  # Current available stock quantity
        }
    )

    # Return the loaded and validated DataFrame
    return df
