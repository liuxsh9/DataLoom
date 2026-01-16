#!/usr/bin/env python3
"""
DataLoom Pipeline Creator
=========================

Interactive script to create a new pipeline from template.

Usage:
    python scripts/create_pipeline.py
"""

import os
import re
import sys
import shutil
from pathlib import Path
from datetime import datetime

# Fix Chinese input issues
if sys.stdin.encoding != 'utf-8':
    sys.stdin.reconfigure(encoding='utf-8')
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')


def validate_name(name: str) -> bool:
    """Validate pipeline name (snake_case)."""
    return bool(re.match(r"^[a-z][a-z0-9_]*$", name))


def create_pipeline():
    """Interactive pipeline creation."""
    print("=" * 50)
    print("DataLoom Pipeline Creator")
    print("=" * 50)

    # Get pipeline name
    while True:
        name = input("\nPipeline name (snake_case): ").strip()
        if validate_name(name):
            break
        print("Invalid. Use lowercase, numbers, underscores. Start with letter.")

    # Get description
    description = input("Description: ").strip() or "No description"

    # Get author
    author = input("Author name: ").strip() or "Unknown"

    # Create pipeline
    base_path = Path("dataloom/pipelines") / name
    template_path = Path("dataloom/pipelines/_template")

    if base_path.exists():
        overwrite = input(f"\nPipeline '{name}' exists. Overwrite? (y/N): ")
        if overwrite.lower() != "y":
            print("Aborted.")
            return

    # Copy template
    if template_path.exists():
        shutil.copytree(template_path, base_path, dirs_exist_ok=True)
    else:
        base_path.mkdir(parents=True, exist_ok=True)

    # Update files
    _update_config(base_path / "config.py", name, description, author)
    _update_assets(base_path / "assets.py", name)
    _update_init(base_path / "__init__.py", name)

    print(f"\n[OK] Pipeline '{name}' created at {base_path}")
    print("\nNext steps:")
    print(f"  1. Edit {base_path}/assets.py to add your assets")
    print(f"  2. Update {base_path}/__init__.py to export them")
    print(f"  3. Run: dagster dev")


def _update_config(path: Path, name: str, desc: str, author: str):
    """Update config.py with pipeline info."""
    content = f'''"""
Pipeline Configuration
======================
"""

PIPELINE_NAME = "{name}"
PIPELINE_DESCRIPTION = "{desc}"
PIPELINE_AUTHOR = "{author}"
PIPELINE_VERSION = "0.1.0"
CREATED_AT = "{datetime.now().isoformat()}"
'''
    path.write_text(content)


def _update_assets(path: Path, name: str):
    """Update assets.py with correct config import."""
    if path.exists():
        content = path.read_text()
        content = content.replace(
            "from dataloom.pipelines._template.config import PIPELINE_NAME",
            f"from dataloom.pipelines.{name}.config import PIPELINE_NAME"
        )
        path.write_text(content)


def _update_init(path: Path, name: str):
    """Update __init__.py with exports."""
    default_assets = ["source_data", "processed_data", "final_output"]
    exports = ", ".join(default_assets)
    content = f'''"""
Pipeline Module
===============
"""

from dataloom.pipelines.{name}.assets import (
    {exports},
)

__all__ = [{", ".join(f'"{a}"' for a in default_assets)}]
'''
    path.write_text(content)


def main():
    """Entry point."""
    create_pipeline()


if __name__ == "__main__":
    main()
