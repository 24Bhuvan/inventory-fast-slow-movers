import pandas as pd
import math


def generate_reorder_suggestions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate reorder decisions based on sales speed,
    stock coverage, supply time, and mover category.

    Parameters:
        df (pd.DataFrame): Data after mover classification

    Returns:
        pd.DataFrame: Data with reorder decision and quantity
    """
    df = df.copy()

    # Required stock during supply time
    df["required_stock"] = df["daily_sales"] * df["supply_time"]

    def reorder_logic(row):
        if row["mover_category"] == "Fast Mover":
            if row["quantity_on_hand"] < row["required_stock"]:
                reorder_qty = math.ceil(
                    row["required_stock"] - row["quantity_on_hand"]
                )
                return "Reorder Now", reorder_qty
            else:
                return "Sufficient Stock", 0

        if row["mover_category"] == "Medium Mover":
            return "Monitor Stock", 0

        # Slow mover
        return "Do Not Reorder", 0

    decisions = df.apply(reorder_logic, axis=1)
    df["reorder_action"] = decisions.apply(lambda x: x[0])
    df["reorder_quantity"] = decisions.apply(lambda x: x[1])

    return df
