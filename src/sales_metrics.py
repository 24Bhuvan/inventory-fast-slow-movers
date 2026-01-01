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

    # Group data by product to calculate metrics at product level
    metrics_df = (
        df.groupby(["PRODUCT_ID", "PRODUCT_NAME"], as_index=False)

        # Aggregate sales and inventory information using business-relevant metrics
        .agg(
            # Total units sold across all available months
            total_unit_sales=("UNIT_SALES", "sum"),

            # Average monthly sales per product
            avg_monthly_sales=("UNIT_SALES", "mean"),

            # Number of unique months in which the product was sold
            months_sold=("MONTH", "nunique"),

            # Supply lead time (assumed constant per product)
            supply_time=("SUPPLY_TIME", "first"),

            # Average stock level available for the product
            quantity_on_hand=("QUANTITY_ON_HAND", "mean"),
        )
    )

    # Return the calculated sales metrics DataFrame
    return metrics_df
