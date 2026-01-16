# Pipeline Template

## Overview

This is a template pipeline. Copy this folder to create a new pipeline.

## Structure

```
_template/
├── __init__.py    # Pipeline exports
├── config.py      # Configuration
├── assets.py      # Asset definitions
├── ops.py         # Custom operations
├── jobs.py        # Job definitions
└── README.md      # This file
```

## Assets

| Asset | Description | Type |
|-------|-------------|------|
| source_data | Entry point data | source |
| processed_data | Transformed data | transform |
| final_output | Final output | output |

## Usage

1. Copy this folder: `cp -r _template my_pipeline`
2. Update `config.py` with your pipeline name
3. Modify `assets.py` with your logic
4. Run: `dagster dev`
