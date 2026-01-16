"""
DataLoom Preview Utilities
==========================

Functions for formatting data preview in Dagster UI.
"""

from typing import Any, Dict, List, Optional, Union

import pandas as pd


def format_preview(
    df: pd.DataFrame,
    max_rows: int = 10,
    max_col_width: int = 100,
    include_lineage: bool = False,
) -> Dict[str, Any]:
    """
    Format DataFrame for JSON preview in Dagster UI.

    Args:
        df: DataFrame to preview
        max_rows: Maximum rows to include
        max_col_width: Maximum width for string columns
        include_lineage: Whether to include lineage columns

    Returns:
        Dictionary suitable for MetadataValue.json()
    """
    if df is None or len(df) == 0:
        return {"rows": [], "columns": [], "total_rows": 0}

    # Select columns
    if include_lineage:
        cols = list(df.columns)
    else:
        cols = [c for c in df.columns if not c.startswith("_loom_")]

    # Limit rows
    preview_df = df[cols].head(max_rows)

    # Convert to records
    records = []
    for _, row in preview_df.iterrows():
        record = {}
        for col in cols:
            val = row[col]
            record[col] = _format_value(val, max_col_width)
        records.append(record)

    return {
        "columns": cols,
        "rows": records,
        "total_rows": len(df),
        "showing": min(max_rows, len(df)),
    }


def _format_value(
    value: Any,
    max_width: int = 100,
) -> Any:
    """Format a single value for preview."""
    if value is None:
        return None
    if isinstance(value, (int, float, bool)):
        return value
    if isinstance(value, (list, dict)):
        return value
    # String truncation
    s = str(value)
    if len(s) > max_width:
        return s[:max_width] + "..."
    return s


def format_lineage_preview(
    df: pd.DataFrame,
    record_index: int = 0,
) -> List[Dict[str, Any]]:
    """
    Extract lineage chain from a specific record.

    Args:
        df: DataFrame with lineage columns
        record_index: Index of record to extract

    Returns:
        List of lineage steps
    """
    if "_loom_lineage" not in df.columns:
        return []
    if len(df) <= record_index:
        return []

    lineage = df["_loom_lineage"].iloc[record_index]
    if isinstance(lineage, str):
        import json
        lineage = json.loads(lineage)

    return lineage or []
