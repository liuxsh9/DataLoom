"""
Pipeline Assets Template
========================

This file defines the data assets (stages) for your pipeline.

Asset Naming Convention:
- Use snake_case
- Prefix with pipeline name for clarity in Dagster UI

Asset Key Structure:
- Use 2-level keys: [pipeline_name, asset_name]
- This maps to DuckDB table: pipeline_name__asset_name
"""

from dagster import AssetIn, MetadataValue
import pandas as pd

from dataloom.core.lineage import LineageManager
from dataloom.core.decorators import loom_asset
from dataloom.utils.preview import format_preview
from dataloom.pipelines.make_cf_data.config import PIPELINE_NAME


# =============================================================================
# Asset 1: Source Data (Entry Point)
# =============================================================================
@loom_asset(
    key=[PIPELINE_NAME, "source_data"],
    description="Raw source data - entry point of the pipeline",
    group_name=PIPELINE_NAME,
    compute_kind="source",
)
def source_data(context) -> pd.DataFrame:
    """
    Load raw source data.

    This is typically the entry point where you:
    - Load from external files (CSV, JSON, etc.)
    - Query from external databases
    - Receive from upstream systems
    """
    # Example: Load from file
    # df = pd.read_json("data/input/raw_logs.jsonl", lines=True)

    # For template, create sample data
    df = pd.DataFrame([
        {"id": 1, "content": "Sample record 1", "category": "A"},
        {"id": 2, "content": "Sample record 2", "category": "B"},
        {"id": 3, "content": "Sample record 3", "category": "A"},
    ])

    # Initialize lineage tracking
    df = LineageManager.init_dataframe(df, PIPELINE_NAME, "source_data")

    # Add preview metadata for Dagster UI
    context.add_output_metadata({
        "row_count": len(df),
        "preview": MetadataValue.json(format_preview(df, max_rows=5)),
    })

    return df


# =============================================================================
# Asset 2: Processed Data (Transformation)
# =============================================================================
@loom_asset(
    key=[PIPELINE_NAME, "processed_data"],
    ins={"upstream": AssetIn(key=[PIPELINE_NAME, "source_data"])},
    description="Processed data after transformation",
    group_name=PIPELINE_NAME,
    compute_kind="transform",
)
def processed_data(context, upstream: pd.DataFrame) -> pd.DataFrame:
    """
    Transform source data.

    Add your transformation logic here:
    - Data cleaning
    - Feature extraction
    - Format conversion
    """
    df = upstream.copy()

    # === Your transformation logic here ===
    df["processed_content"] = df["content"].str.upper()
    # ======================================

    # Add lineage step (IMPORTANT: always do this)
    df = LineageManager.add_step_to_dataframe(
        df,
        op_name="transform_content",
        asset_from="source_data",
        asset_to="processed_data",
        params={"transformation": "uppercase"},
        metrics={"processed_count": len(df)},
        notes="Applied uppercase transformation",
    )

    context.add_output_metadata({
        "row_count": len(df),
        "preview": MetadataValue.json(format_preview(df, max_rows=5)),
    })

    return df


# =============================================================================
# Asset 3: Final Output (Terminal Asset)
# =============================================================================
@loom_asset(
    key=[PIPELINE_NAME, "final_output"],
    ins={"upstream": AssetIn(key=[PIPELINE_NAME, "processed_data"])},
    description="Final output data ready for consumption",
    group_name=PIPELINE_NAME,
    compute_kind="output",
)
def final_output(context, upstream: pd.DataFrame) -> pd.DataFrame:
    """
    Final output asset.

    This is where you:
    - Apply final formatting
    - Validate output schema
    - Prepare for downstream consumption
    """
    df = upstream.copy()

    # Add final lineage step
    df = LineageManager.add_step_to_dataframe(
        df,
        op_name="finalize_output",
        asset_from="processed_data",
        asset_to="final_output",
        params={"output_format": "standard"},
        metrics={"final_count": len(df)},
        notes="Finalized for output",
    )

    context.add_output_metadata({
        "row_count": len(df),
        "columns": list(df.columns),
        "preview": MetadataValue.json(format_preview(df, max_rows=10)),
        "lineage_sample": MetadataValue.json(
            df["_loom_lineage"].iloc[0] if len(df) > 0 else []
        ),
    })

    return df
