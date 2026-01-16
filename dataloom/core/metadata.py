"""
DataLoom Metadata Utilities
===========================

Helper functions for metadata management in Dagster UI.
"""

from typing import Any, Dict, List, Optional

from dagster import MetadataValue
import pandas as pd


def create_asset_metadata(
    df: pd.DataFrame,
    extra: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Create standard metadata for asset output.

    Args:
        df: Output DataFrame
        extra: Additional metadata to include

    Returns:
        Metadata dictionary for context.add_output_metadata()
    """
    metadata = {
        "row_count": len(df),
        "columns": MetadataValue.json(list(df.columns)),
    }

    # Add lineage info if present
    if "_loom_lineage" in df.columns and len(df) > 0:
        first_lineage = df["_loom_lineage"].iloc[0]
        if isinstance(first_lineage, list):
            metadata["lineage_depth"] = len(first_lineage)

    if extra:
        metadata.update(extra)

    return metadata


def format_lineage_for_display(
    lineage: List[Dict],
) -> str:
    """
    Format lineage chain for human-readable display.

    Args:
        lineage: List of lineage step dictionaries

    Returns:
        Formatted string representation
    """
    if not lineage:
        return "No lineage recorded"

    lines = []
    for i, step in enumerate(lineage):
        arrow = "└─" if i == len(lineage) - 1 else "├─"
        lines.append(
            f"{arrow} [{step.get('op_name', 'unknown')}] "
            f"{step.get('asset_from', '?')} → {step.get('asset_to', '?')}"
        )
        if step.get("notes"):
            lines.append(f"   Note: {step['notes']}")

    return "\n".join(lines)
