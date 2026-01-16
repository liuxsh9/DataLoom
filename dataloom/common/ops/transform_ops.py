"""
DataLoom Transform Operations
=============================

Common data transformation operations.
"""

from typing import Any, Callable, List, Optional

import pandas as pd

from dataloom.core.lineage import LineageManager


def add_column(
    df: pd.DataFrame,
    col_name: str,
    value_fn: Callable[[pd.Series], Any],
    asset_from: str = "",
    asset_to: str = "",
) -> pd.DataFrame:
    """
    Add a new column to DataFrame.

    Args:
        df: Input DataFrame
        col_name: New column name
        value_fn: Function to compute column values
        asset_from: Source asset name
        asset_to: Target asset name

    Returns:
        DataFrame with new column
    """
    result = df.copy()
    result[col_name] = result.apply(value_fn, axis=1)

    if asset_from and asset_to:
        result = LineageManager.add_step_to_dataframe(
            result,
            op_name="add_column",
            asset_from=asset_from,
            asset_to=asset_to,
            params={"column": col_name},
        )

    return result


def filter_rows(
    df: pd.DataFrame,
    condition: Callable[[pd.Series], bool],
    asset_from: str = "",
    asset_to: str = "",
) -> pd.DataFrame:
    """
    Filter DataFrame rows.

    Args:
        df: Input DataFrame
        condition: Filter condition function
        asset_from: Source asset name
        asset_to: Target asset name

    Returns:
        Filtered DataFrame
    """
    result = df[df.apply(condition, axis=1)].copy()

    if asset_from and asset_to:
        result = LineageManager.add_step_to_dataframe(
            result,
            op_name="filter_rows",
            asset_from=asset_from,
            asset_to=asset_to,
            metrics={
                "input_count": len(df),
                "output_count": len(result),
            },
        )

    return result


def select_columns(
    df: pd.DataFrame,
    columns: List[str],
    keep_lineage: bool = True,
) -> pd.DataFrame:
    """
    Select specific columns from DataFrame.

    Args:
        df: Input DataFrame
        columns: Columns to select
        keep_lineage: Whether to keep lineage columns

    Returns:
        DataFrame with selected columns
    """
    if keep_lineage:
        lineage_cols = [c for c in df.columns if c.startswith("_loom_")]
        all_cols = columns + lineage_cols
        return df[[c for c in all_cols if c in df.columns]].copy()
    return df[columns].copy()
