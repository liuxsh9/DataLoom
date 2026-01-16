"""
DataLoom Decorators
===================

Custom decorators for assets and ops with lineage support.
"""

from functools import wraps
from typing import Any, Callable, List, Optional, Sequence, Union

from dagster import (
    AssetIn,
    AssetKey,
    AssetOut,
    MetadataValue,
    asset,
)


def loom_asset(
    key: Optional[Union[str, Sequence[str]]] = None,
    ins: Optional[dict] = None,
    description: Optional[str] = None,
    group_name: Optional[str] = None,
    compute_kind: Optional[str] = None,
    required_resource_keys: Optional[set] = None,
    io_manager_key: str = "duckdb_io",
    **kwargs,
):
    """
    Decorator for DataLoom assets with automatic IO manager binding.

    This is a wrapper around Dagster's @asset decorator that:
    - Sets default IO manager to DuckDB
    - Supports 2-level asset keys [pipeline, asset_name]
    - Adds standard metadata

    Args:
        key: Asset key as string or list [pipeline, name]
        ins: Input asset dependencies
        description: Asset description
        group_name: Asset group (usually pipeline name)
        compute_kind: Computation type (source, transform, llm, output)
        required_resource_keys: Required resources
        io_manager_key: IO manager key (default: duckdb_io)

    Example:
        @loom_asset(
            key=["my_pipeline", "processed_data"],
            ins={"source": AssetIn(key=["my_pipeline", "source_data"])},
            description="Processed data",
            group_name="my_pipeline",
            compute_kind="transform",
        )
        def processed_data(context, source: pd.DataFrame) -> pd.DataFrame:
            ...
    """

    def decorator(fn: Callable) -> Callable:
        # Build asset key
        asset_key = None
        if key is not None:
            if isinstance(key, str):
                asset_key = AssetKey(key)
            else:
                asset_key = AssetKey(list(key))

        # Apply Dagster asset decorator
        return asset(
            key=asset_key,
            ins=ins,
            description=description,
            group_name=group_name,
            compute_kind=compute_kind,
            required_resource_keys=required_resource_keys,
            io_manager_key=io_manager_key,
            **kwargs,
        )(fn)

    return decorator
