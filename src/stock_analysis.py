import pandas as pd


def analyze_stock_status(
    df: pd.DataFrame,
    days_in_month: int = 30,
    risk_threshold_days: int = 15
) -> pd.DataFrame:
    """
    Analyze stock status based on sales velocity.

    Parameters:
        df (pd.DataFrame): Product-level sales metrics
        days_in_month (int): Days used to convert monthly to daily sales
        risk_threshold_days (int): Stock coverage threshold to flag risk

    Returns:
        pd.DataFrame: Stock status with coverage and risk flag
    """

    # Create a copy to avoid modifying the original metrics DataFrame
    df = df.copy()

    # Calculate average daily sales by converting monthly sales to daily rate
    # This represents how many units are sold per day on average
    df["daily_sales"] = df["avg_monthly_sales"] / days_in_month

    # Calculate how many days the current stock will last
    # based on the average daily sales rate
    df["stock_coverage_days"] = df["quantity_on_hand"] / df["daily_sales"]

    # Flag products that have stock coverage below the defined risk threshold
    # These products are at risk of stock-out
    df["stock_risk"] = df["stock_coverage_days"] < risk_threshold_days

    # Return the DataFrame with stock coverage and risk indicators
    return df
