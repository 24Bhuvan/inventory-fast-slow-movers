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

    Parameters:
        df (pd.DataFrame): Raw loaded dataset

    Returns:
        pd.DataFrame: Cleaned dataset
    """
    df = df.copy()

    # Drop critical nulls
    df = df.dropna(subset=["PRODUCT_ID", "UNIT_SALES"])

    # Validate month
    df = df[df["MONTH"].between(1, 12)]

    # Remove invalid sales and stock
    df = df[df["UNIT_SALES"] > 0]
    df = df[df["QUANTITY_ON_HAND"] >= 0]

    # Clean product names
    df["PRODUCT_NAME"] = (
        df["PRODUCT_NAME"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    return df
