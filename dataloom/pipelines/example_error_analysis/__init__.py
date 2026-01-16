"""
Error Analysis Pipeline Example
===============================

Demonstrates a complete SFT data production workflow:
A (eval_logs) -> B (prepared_queries) -> C (generated_questions)
-> D (distilled_qa) -> E (training_dataset)
"""

from dataloom.pipelines.example_error_analysis.assets import (
    eval_logs,
    prepared_queries,
    generated_questions,
    distilled_qa,
    training_dataset,
)

__all__ = [
    "eval_logs",
    "prepared_queries",
    "generated_questions",
    "distilled_qa",
    "training_dataset",
]
