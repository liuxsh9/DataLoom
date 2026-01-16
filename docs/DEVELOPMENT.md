# Development Guide

## Project Structure

```
dataloom/
├── core/          # Core framework (DO NOT MODIFY)
├── common/        # Reusable components
├── pipelines/     # Team pipelines
└── utils/         # Utilities
```

## Creating a Pipeline

1. Copy `_template` folder
2. Update `config.py`
3. Implement assets in `assets.py`
4. Always use `LineageManager`

## Naming Conventions

- Pipeline: `snake_case`
- Asset key: `[pipeline_name, asset_name]`
- Table: `pipeline__asset`
