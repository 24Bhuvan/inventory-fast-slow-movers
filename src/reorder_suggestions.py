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

    # Create a copy to prevent changes to the original DataFrame
    df = df.copy()

    # Calculate the minimum stock required to cover demand
    # during the supplier lead (supply) time
    df["required_stock"] = df["daily_sales"] * df["supply_time"]

    # Define row-level logic to decide reorder action and quantity
    def reorder_logic(row):

        # Fast-moving products require immediate attention
        if row["mover_category"] == "Fast Mover":

            # If available stock is less than required stock,
            # trigger an immediate reorder
            if row["quantity_on_hand"] < row["required_stock"]:

                # Calculate reorder quantity and round up
                # to avoid under-ordering
                reorder_qty = math.ceil(
                    row["required_stock"] - row["quantity_on_hand"]
                )
                return "Reorder Now", reorder_qty

            # If stock is sufficient, no reorder is required
            else:
                return "Sufficient Stock", 0

        # Medium-moving products are monitored but not reordered immediately
        if row["mover_category"] == "Medium Mover":
            return "Monitor Stock", 0

        # Slow-moving products do not require reordering
        return "Do Not Reorder", 0

    # Apply reorder logic to each row of the DataFrame
    decisions = df.apply(reorder_logic, axis=1)

    # Extract reorder action from decision tuples
    df["reorder_action"] = decisions.apply(lambda x: x[0])

    # Extract reorder quantity from decision tuples
    df["reorder_quantity"] = decisions.apply(lambda x: x[1])

    # Return the DataFrame with reorder recommendations
    return df
