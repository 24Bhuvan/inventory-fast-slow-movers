import pandas as pd


def clean_sales_inventory_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and validate sales and inventory data.

    Rules applied:
    - Drop rows with missing PRODUCT_ID or UNIT_SALES
    - Keep MONTH between 1 and 12
    - Remove rows with UNIT_SALES <= 0
    - Remove rows with QUANTITY_ON_HAND < 0
    - Standardize PRODUCT_NAME
    """

    # Create a copy to ensure the original raw data remains unchanged
    df = df.copy()

    # Remove rows where critical identifiers or sales values are missing
    # These records cannot be reliably analyzed
    df = df.dropna(subset=["PRODUCT_ID", "UNIT_SALES"])

    # Keep only valid month values (1 to 12)
    # Filters out incorrect or corrupted date entries
    df = df[df["MONTH"].between(1, 12)]

    # Remove records with zero or negative sales
    # Sales must be positive to represent real transactions
    df = df[df["UNIT_SALES"] > 0]

    # Remove records with negative inventory values
    # Stock quantities cannot be less than zero
    df = df[df["QUANTITY_ON_HAND"] >= 0]

    # Standardize product names for consistency
    # - Convert to string
    # - Remove leading/trailing spaces
    # - Apply title case (e.g., "product name" → "Product Name")
    df["PRODUCT_NAME"] = (
        df["PRODUCT_NAME"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Return the cleaned and validated dataset
    return df
