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
    df = df.copy()

    fast_threshold = df["avg_monthly_sales"].quantile(fast_quantile)
    slow_threshold = df["avg_monthly_sales"].quantile(slow_quantile)

    def label_mover(avg_sales):
        if avg_sales >= fast_threshold:
            return "Fast Mover"
        elif avg_sales <= slow_threshold:
            return "Slow Mover"
        else:
            return "Medium Mover"

    df["mover_category"] = df["avg_monthly_sales"].apply(label_mover)

    return df
