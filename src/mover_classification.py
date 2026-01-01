import pandas as pd


def classify_product_movers(
    df: pd.DataFrame,
    fast_quantile: float = 0.66,
    slow_quantile: float = 0.33
) -> pd.DataFrame:
    """
    Classify products as Fast, Medium, or Slow movers
    based on average monthly sales.

    Parameters:
        df (pd.DataFrame): Stock status dataframe
        fast_quantile (float): Upper quantile threshold
        slow_quantile (float): Lower quantile threshold

    Returns:
        pd.DataFrame: Data with mover_category column
    """

    # Create a copy of the input DataFrame to avoid modifying the original data
    df = df.copy()

    # Calculate the sales threshold above which products are considered fast movers
    fast_threshold = df["avg_monthly_sales"].quantile(fast_quantile)

    # Calculate the sales threshold below which products are considered slow movers
    slow_threshold = df["avg_monthly_sales"].quantile(slow_quantile)

    # Define a helper function to assign mover category based on sales value
    def label_mover(avg_sales):
        # Products with sales greater than or equal to the fast threshold
        # are classified as Fast Movers
        if avg_sales >= fast_threshold:
            return "Fast Mover"

        # Products with sales less than or equal to the slow threshold
        # are classified as Slow Movers
        elif avg_sales <= slow_threshold:
            return "Slow Mover"

        # All remaining products fall into the Medium Mover category
        else:
            return "Medium Mover"

    # Apply the classification logic to each product
    df["mover_category"] = df["avg_monthly_sales"].apply(label_mover)

    # Return the DataFrame with the new mover_category column
    return df
