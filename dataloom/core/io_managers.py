"""
DataLoom IO Managers
====================

DuckDB IO Manager for automatic data persistence.
"""

import json
from typing import Any

import pandas as pd
from dagster import (
    ConfigurableIOManager,
    InputContext,
    OutputContext,
)


class DuckDBIOManager(ConfigurableIOManager):
    """
    IO Manager for DuckDB with automatic schema evolution.

    Features:
    - Automatic table creation from DataFrame schema
    - JSON serialization for complex types (lists, dicts)
    - Table naming: {pipeline}__{asset_name}
    """

    db_path: str = "data/dataloom.duckdb"

    def _get_table_name(self, context) -> str:
        """Generate table name from asset key."""
        asset_key = context.asset_key.path
        if len(asset_key) >= 2:
            return f"{asset_key[0]}__{asset_key[1]}"
        return asset_key[0]

    def _get_connection(self):
        """Get DuckDB connection."""
        import duckdb
        return duckdb.connect(self.db_path)

    def handle_output(
        self,
        context: OutputContext,
        obj: pd.DataFrame,
    ) -> None:
        """Write DataFrame to DuckDB."""
        if obj is None or len(obj) == 0:
            context.log.warning("Empty DataFrame, skipping write")
            return

        table_name = self._get_table_name(context)
        conn = self._get_connection()

        try:
            # Prepare data for storage
            df = self._prepare_for_storage(obj)

            # Create or replace table
            conn.execute(
                f"CREATE OR REPLACE TABLE {table_name} "
                f"AS SELECT * FROM df"
            )

            # Add metadata for Dagster UI
            context.add_output_metadata({
                "table": table_name,
                "row_count": len(obj),
                "columns": list(obj.columns),
                "db_path": self.db_path,
            })

        finally:
            conn.close()

    def load_input(self, context: InputContext) -> pd.DataFrame:
        """Load DataFrame from DuckDB."""
        table_name = self._get_table_name(context)
        conn = self._get_connection()

        try:
            df = conn.execute(
                f"SELECT * FROM {table_name}"
            ).fetchdf()

            # Restore complex types
            return self._restore_from_storage(df)

        finally:
            conn.close()

    def _prepare_for_storage(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        """Convert complex types to JSON for storage."""
        df = df.copy()

        for col in df.columns:
            if df[col].dtype == "object":
                # Check first non-null value
                non_null = df[col].dropna()
                if len(non_null) > 0:
                    sample = non_null.iloc[0]
                    if isinstance(sample, (list, dict)):
                        df[col] = df[col].apply(
                            lambda x: json.dumps(x)
                            if x is not None else None
                        )

        return df

    def _restore_from_storage(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:
        """Restore complex types from JSON."""
        df = df.copy()

        for col in df.columns:
            if df[col].dtype == "object":
                df[col] = df[col].apply(self._try_parse_json)

        return df

    @staticmethod
    def _try_parse_json(value: Any) -> Any:
        """Try to parse JSON string."""
        if not isinstance(value, str):
            return value
        if not value:
            return value
        if value.startswith(("[", "{")):
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                pass
        return value
