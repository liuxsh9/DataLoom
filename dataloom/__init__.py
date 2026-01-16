"""
DataLoom - A Dagster-based framework for LLM SFT data production
================================================================

DataLoom provides:
- Record-level data lineage tracking
- Standardized pipeline templates
- DuckDB-based storage with automatic schema evolution
- Team collaboration patterns for data production

Quick Start:
    from dataloom.core import LineageManager, loom_asset
    from dataloom.core.resources import DuckDBResource, LLMResource
"""

__version__ = "0.1.0"
__author__ = "DataLoom Team"

from dataloom.core.lineage import LineageManager
from dataloom.core.decorators import loom_asset

__all__ = [
    "LineageManager",
    "loom_asset",
    "__version__",
]
