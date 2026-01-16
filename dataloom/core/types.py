"""
DataLoom Type Definitions
=========================

Core type definitions for lineage tracking.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional


@dataclass
class LineageStep:
    """Represents a single processing step in the lineage chain."""

    step_id: str
    op_name: str
    asset_from: str
    asset_to: str
    timestamp: str
    operator: str = "system"
    params: Dict[str, Any] = field(default_factory=dict)
    metrics: Dict[str, Any] = field(default_factory=dict)
    notes: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "step_id": self.step_id,
            "op_name": self.op_name,
            "asset_from": self.asset_from,
            "asset_to": self.asset_to,
            "timestamp": self.timestamp,
            "operator": self.operator,
            "params": self.params,
            "metrics": self.metrics,
            "notes": self.notes,
        }


@dataclass
class LoomRecord:
    """
    Base record structure with lineage tracking.

    All data in DataLoom pipelines should follow this structure.
    The _loom_* fields are automatically managed by LineageManager.
    """

    # Business data (flexible schema)
    data: Dict[str, Any] = field(default_factory=dict)

    # Lineage metadata (auto-managed)
    _loom_id: str = ""
    _loom_source_ids: List[str] = field(default_factory=list)
    _loom_lineage: List[Dict[str, Any]] = field(default_factory=list)
    _loom_created_at: str = ""
    _loom_updated_at: str = ""
    _loom_pipeline: str = ""
    _loom_asset: str = ""

    def to_flat_dict(self) -> Dict[str, Any]:
        """Flatten record for DataFrame storage."""
        result = dict(self.data)
        result.update({
            "_loom_id": self._loom_id,
            "_loom_source_ids": self._loom_source_ids,
            "_loom_lineage": self._loom_lineage,
            "_loom_created_at": self._loom_created_at,
            "_loom_updated_at": self._loom_updated_at,
            "_loom_pipeline": self._loom_pipeline,
            "_loom_asset": self._loom_asset,
        })
        return result


# Column names for lineage metadata
LINEAGE_COLUMNS = [
    "_loom_id",
    "_loom_source_ids",
    "_loom_lineage",
    "_loom_created_at",
    "_loom_updated_at",
    "_loom_pipeline",
    "_loom_asset",
]
