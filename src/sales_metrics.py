import pandas as pd


def calculate_sales_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total sales, average monthly sales,
    and months sold per product.

    Parameters:
        df (pd.DataFrame): Cleaned sales inventory data

    Returns:
        pd.DataFrame: Product-level sales metrics
    """
    metrics_df = (
        df.groupby(["PRODUCT_ID", "PRODUCT_NAME"], as_index=False)
        .agg(
            total_unit_sales=("UNIT_SALES", "sum"),
            avg_monthly_sales=("UNIT_SALES", "mean"),
            months_sold=("MONTH", "nunique"),
            supply_time=("SUPPLY_TIME", "first"),
            quantity_on_hand=("QUANTITY_ON_HAND", "mean"),
        )
    )

    return metrics_df
