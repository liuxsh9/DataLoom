"""
Tests for LineageManager
========================
"""

import pytest
import pandas as pd

from dataloom.core.lineage import LineageManager


class TestLineageManager:
    """Test LineageManager functionality."""

    def test_init_record(self):
        """Test record initialization."""
        data = {"id": 1, "content": "test"}
        record = LineageManager.init_record(data, "test_pipeline", "source")

        assert "_loom_id" in record
        assert record["_loom_pipeline"] == "test_pipeline"
        assert record["_loom_asset"] == "source"
        assert record["_loom_lineage"] == []

    def test_add_step(self):
        """Test adding lineage step."""
        data = {"id": 1}
        record = LineageManager.init_record(data, "test", "source")
        record = LineageManager.add_step(
            record,
            op_name="transform",
            asset_from="source",
            asset_to="processed",
            params={"method": "test"},
        )

        assert len(record["_loom_lineage"]) == 1
        assert record["_loom_lineage"][0]["op_name"] == "transform"
        assert record["_loom_asset"] == "processed"

    def test_init_dataframe(self):
        """Test DataFrame initialization."""
        df = pd.DataFrame([
            {"id": 1, "content": "a"},
            {"id": 2, "content": "b"},
        ])
        result = LineageManager.init_dataframe(df, "test", "source")

        assert "_loom_id" in result.columns
        assert len(result) == 2
        assert result["_loom_pipeline"].iloc[0] == "test"

    def test_add_step_to_dataframe(self):
        """Test adding step to DataFrame."""
        df = pd.DataFrame([{"id": 1}])
        df = LineageManager.init_dataframe(df, "test", "source")
        df = LineageManager.add_step_to_dataframe(
            df,
            op_name="transform",
            asset_from="source",
            asset_to="processed",
        )

        assert len(df["_loom_lineage"].iloc[0]) == 1

    def test_has_lineage(self):
        """Test lineage detection."""
        df = pd.DataFrame([{"id": 1}])
        assert not LineageManager.has_lineage(df)

        df = LineageManager.init_dataframe(df, "test", "source")
        assert LineageManager.has_lineage(df)
