"""
Pipeline Custom Operations
==========================

Custom ops for this pipeline.
Add your pipeline-specific operations here.
"""

from typing import Optional
import pandas as pd

from dataloom.core.lineage import LineageManager


def custom_transform(
    df: pd.DataFrame,
    column: str,
    transform_fn,
    asset_from: str,
    asset_to: str,
    notes: Optional[str] = None,
) -> pd.DataFrame:
    """
    Example custom transform operation.

    Args:
        df: Input DataFrame
        column: Column to transform
        transform_fn: Transformation function
        asset_from: Source asset
        asset_to: Target asset
        notes: Optional notes

    Returns:
        Transformed DataFrame
    """
    result = df.copy()
    result[column] = result[column].apply(transform_fn)

    result = LineageManager.add_step_to_dataframe(
        result,
        op_name="custom_transform",
        asset_from=asset_from,
        asset_to=asset_to,
        params={"column": column},
        notes=notes,
    )

    return result
