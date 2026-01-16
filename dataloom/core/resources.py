"""
DataLoom Resources
==================

Dagster resources for DuckDB and LLM services.
"""

from typing import Optional

import duckdb
from dagster import ConfigurableResource, InitResourceContext


class DuckDBResource(ConfigurableResource):
    """
    DuckDB database connection resource.

    Usage in assets:
        @asset(required_resource_keys={"duckdb"})
        def my_asset(context):
            conn = context.resources.duckdb.get_connection()
            # use connection...
    """

    db_path: str = "data/dataloom.duckdb"

    def get_connection(self) -> duckdb.DuckDBPyConnection:
        """Get a new DuckDB connection."""
        return duckdb.connect(self.db_path)

    def execute(self, query: str) -> duckdb.DuckDBPyRelation:
        """Execute a query and return result."""
        conn = self.get_connection()
        try:
            return conn.execute(query)
        finally:
            conn.close()


class LLMResource(ConfigurableResource):
    """
    LLM API client resource (mock implementation).

    Replace the generate() method with actual API calls
    for production use.

    Usage in assets:
        @asset(required_resource_keys={"llm"})
        def my_asset(context):
            response = context.resources.llm.generate("prompt")
    """

    model: str = "mock-model"
    temperature: float = 0.7
    max_tokens: int = 2048

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> str:
        """
        Generate response from LLM.

        This is a mock implementation. Replace with actual API calls.
        """
        # Mock implementation
        preview = prompt[:50] if len(prompt) > 50 else prompt
        return f"[Mock Response | model={self.model}] {preview}..."

    def batch_generate(
        self,
        prompts: list,
        system_prompt: Optional[str] = None,
    ) -> list:
        """Batch generate responses."""
        return [
            self.generate(p, system_prompt)
            for p in prompts
        ]
