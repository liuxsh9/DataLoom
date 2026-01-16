#!/usr/bin/env python3
"""
DataLoom Database Initialization
================================

Initialize DuckDB database.
"""

import os
from pathlib import Path

import duckdb


def init_db(db_path: str = "data/dataloom.duckdb"):
    """Initialize DuckDB database."""
    # Create directory
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    # Create database
    conn = duckdb.connect(db_path)
    conn.close()

    print(f"[OK] Database initialized at {db_path}")


if __name__ == "__main__":
    init_db()
