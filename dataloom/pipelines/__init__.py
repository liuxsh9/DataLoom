"""
DataLoom Pipelines
==================

Team pipelines for data production.

Each pipeline is a separate folder containing:
- assets.py: Asset definitions
- ops.py: Custom operations
- jobs.py: Job definitions
- config.py: Pipeline configuration
"""

# Import all pipeline assets for Dagster discovery
from dataloom.pipelines._template import assets as template_assets
from dataloom.pipelines.example_error_analysis import assets as example_assets

__all__ = ["template_assets", "example_assets"]
