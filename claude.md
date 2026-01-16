# DataLoom Project Context

## Overview

DataLoom is a Dagster-based framework for LLM SFT data production with record-level lineage tracking.

## Design Document

Full design plan: `/Users/lxs/.claude/plans/purring-stargazing-piglet.md`

## Project Structure

```
dataloom/
├── core/           # Core framework (LineageManager, IO, Resources)
├── common/         # Reusable ops and assets
├── pipelines/      # Team pipelines (_template, example_error_analysis)
└── utils/          # Preview and schema utilities
```

## Key Concepts

- **LineageManager**: Core class for tracking data lineage
- **loom_asset**: Decorator for assets with DuckDB IO
- **_loom_* columns**: Lineage metadata columns (auto-managed)

## Quick Commands

```bash
dagster dev                        # Start Dagster UI
python scripts/create_pipeline.py  # Create new pipeline
python scripts/init_db.py          # Initialize database
```

## Creating a New Pipeline

1. Run `python scripts/create_pipeline.py`
2. Edit `dataloom/pipelines/{name}/assets.py`
3. Use `LineageManager.init_dataframe()` for source assets
4. Use `LineageManager.add_step_to_dataframe()` for transforms
