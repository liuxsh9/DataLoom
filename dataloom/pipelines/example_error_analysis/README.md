# Error Analysis Pipeline

## Overview

Demonstrates SFT data production from model evaluation errors.

## Assets

| Asset | Description |
|-------|-------------|
| eval_logs | Raw evaluation logs |
| prepared_queries | Queries with analysis prompts |
| generated_questions | LLM-generated questions |
| distilled_qa | QA pairs |
| training_dataset | Final SFT dataset |

## Lineage

Each record tracks its complete processing history through the `_loom_lineage` column.
