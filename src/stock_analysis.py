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
    df = df.copy()

    # Daily sales rate
    df["daily_sales"] = df["avg_monthly_sales"] / days_in_month

    # Days of stock left
    df["stock_coverage_days"] = df["quantity_on_hand"] / df["daily_sales"]

    # Risk flag
    df["stock_risk"] = df["stock_coverage_days"] < risk_threshold_days

    return df
