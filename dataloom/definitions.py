"""
DataLoom Dagster Definitions
============================

Entry point for Dagster. Collects all assets, resources, and jobs.
Auto-discovers all pipelines in dataloom/pipelines/.
"""

import importlib
from pathlib import Path

from dagster import Definitions, load_assets_from_modules

from dataloom.core.resources import DuckDBResource, LLMResource
from dataloom.core.io_managers import DuckDBIOManager


def discover_pipeline_modules():
    """Dynamically discover all pipeline asset modules."""
    modules = []
    pipelines_dir = Path(__file__).parent / "pipelines"

    for pipeline_path in pipelines_dir.iterdir():
        # Skip non-directories and __pycache__
        if not pipeline_path.is_dir():
            continue
        if pipeline_path.name.startswith("__"):
            continue

        # Check if assets.py exists
        assets_file = pipeline_path / "assets.py"
        if assets_file.exists():
            module_name = f"dataloom.pipelines.{pipeline_path.name}.assets"
            try:
                module = importlib.import_module(module_name)
                modules.append(module)
            except ImportError as e:
                print(f"Warning: Failed to import {module_name}: {e}")

    return modules


# Auto-discover and load all pipeline assets
pipeline_modules = discover_pipeline_modules()
all_assets = load_assets_from_modules(pipeline_modules)

# Define resources
resources = {
    "duckdb": DuckDBResource(db_path="data/dataloom.duckdb"),
    "llm": LLMResource(model="mock-model", temperature=0.7),
    "duckdb_io": DuckDBIOManager(db_path="data/dataloom.duckdb"),
}

# Create Definitions
defs = Definitions(
    assets=all_assets,
    resources=resources,
)
