"""
DataLoom Lineage Manager
========================

Core lineage tracking system for record-level data provenance.
"""

import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional

import pandas as pd

from dataloom.core.types import LINEAGE_COLUMNS


class LineageManager:
    """
    Manages record-level lineage tracking.

    Usage:
        # Initialize lineage for new data
        df = LineageManager.init_dataframe(df, "my_pipeline", "source_asset")

        # Add processing step
        df = LineageManager.add_step_to_dataframe(
            df,
            op_name="transform",
            asset_from="source_asset",
            asset_to="processed_asset",
            params={"method": "uppercase"},
            notes="Applied transformation"
        )
    """

    LINEAGE_COLUMNS = LINEAGE_COLUMNS

    @staticmethod
    def init_record(
        data: Dict[str, Any],
        pipeline: str,
        asset: str,
        source_ids: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """
        Initialize a new record with lineage metadata.

        Args:
            data: Business data dictionary
            pipeline: Pipeline name
            asset: Current asset name
            source_ids: Optional list of parent record IDs

        Returns:
            Record dict with lineage metadata added
        """
        now = datetime.utcnow().isoformat()
        return {
            **data,
            "_loom_id": str(uuid.uuid4()),
            "_loom_source_ids": source_ids or [],
            "_loom_lineage": [],
            "_loom_created_at": now,
            "_loom_updated_at": now,
            "_loom_pipeline": pipeline,
            "_loom_asset": asset,
        }

    @staticmethod
    def add_step(
        record: Dict[str, Any],
        op_name: str,
        asset_from: str,
        asset_to: str,
        params: Optional[Dict] = None,
        metrics: Optional[Dict] = None,
        notes: Optional[str] = None,
        operator: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Add a processing step to record's lineage.

        Args:
            record: Record dictionary with lineage metadata
            op_name: Name of the operation performed
            asset_from: Source asset name
            asset_to: Target asset name
            params: Operation parameters (for reproducibility)
            metrics: Operation metrics (counts, timings, etc.)
            notes: Human-readable notes
            operator: Who performed this operation

        Returns:
            Updated record with new lineage step
        """
        step = {
            "step_id": str(uuid.uuid4()),
            "op_name": op_name,
            "asset_from": asset_from,
            "asset_to": asset_to,
            "timestamp": datetime.utcnow().isoformat(),
            "operator": operator or "system",
            "params": params or {},
            "metrics": metrics or {},
            "notes": notes,
        }

        # Append to lineage chain
        existing_lineage = record.get("_loom_lineage", [])
        if isinstance(existing_lineage, str):
            import json
            existing_lineage = json.loads(existing_lineage)

        record["_loom_lineage"] = existing_lineage + [step]
        record["_loom_updated_at"] = datetime.utcnow().isoformat()
        record["_loom_asset"] = asset_to

        return record

    @staticmethod
    def init_dataframe(
        df: pd.DataFrame,
        pipeline: str,
        asset: str,
    ) -> pd.DataFrame:
        """
        Initialize lineage for all records in a DataFrame.

        Args:
            df: Input DataFrame (without lineage columns)
            pipeline: Pipeline name
            asset: Current asset name

        Returns:
            DataFrame with lineage columns added
        """
        records = df.to_dict("records")
        initialized = [
            LineageManager.init_record(r, pipeline, asset)
            for r in records
        ]
        return pd.DataFrame(initialized)

    @staticmethod
    def add_step_to_dataframe(
        df: pd.DataFrame,
        op_name: str,
        asset_from: str,
        asset_to: str,
        params: Optional[Dict] = None,
        metrics: Optional[Dict] = None,
        notes: Optional[str] = None,
        operator: Optional[str] = None,
    ) -> pd.DataFrame:
        """
        Add processing step to all records in DataFrame.

        Args:
            df: DataFrame with lineage columns
            op_name: Name of the operation
            asset_from: Source asset name
            asset_to: Target asset name
            params: Operation parameters
            metrics: Operation metrics
            notes: Human-readable notes
            operator: Who performed this operation

        Returns:
            DataFrame with updated lineage
        """
        records = df.to_dict("records")
        updated = [
            LineageManager.add_step(
                r, op_name, asset_from, asset_to,
                params=params, metrics=metrics,
                notes=notes, operator=operator
            )
            for r in records
        ]
        return pd.DataFrame(updated)

    @staticmethod
    def has_lineage(df: pd.DataFrame) -> bool:
        """Check if DataFrame has lineage columns."""
        return "_loom_id" in df.columns

    @staticmethod
    def get_lineage_depth(record: Dict[str, Any]) -> int:
        """Get the number of processing steps in lineage."""
        lineage = record.get("_loom_lineage", [])
        if isinstance(lineage, str):
            import json
            lineage = json.loads(lineage)
        return len(lineage)

    @staticmethod
    def extract_business_data(df: pd.DataFrame) -> pd.DataFrame:
        """Extract only business columns (remove lineage columns)."""
        cols_to_keep = [c for c in df.columns if not c.startswith("_loom_")]
        return df[cols_to_keep]
