# Quick Start Guide

## Installation

```bash
cd DataLoom
pip install -e .
```

## Create Your First Pipeline

```bash
python scripts/create_pipeline.py
```

## Run Dagster

```bash
dagster dev
```

Open http://localhost:3000

## Lineage Tracking

```python
from dataloom.core.lineage import LineageManager

# Initialize
df = LineageManager.init_dataframe(df, "my_pipeline", "source")

# Add step
df = LineageManager.add_step_to_dataframe(
    df,
    op_name="transform",
    asset_from="source",
    asset_to="processed",
)
```
