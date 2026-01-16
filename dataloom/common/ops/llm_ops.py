"""
DataLoom LLM Operations
=======================

Common operations for LLM API calls.
"""

from typing import Callable, Optional

import pandas as pd

from dataloom.core.lineage import LineageManager


def call_llm(
    df: pd.DataFrame,
    llm_resource,
    input_col: str,
    output_col: str,
    system_prompt: Optional[str] = None,
    asset_from: str = "",
    asset_to: str = "",
    op_name: str = "call_llm",
) -> pd.DataFrame:
    """
    Call LLM for each row in DataFrame.

    Args:
        df: Input DataFrame
        llm_resource: LLM resource instance
        input_col: Column containing prompts
        output_col: Column to store responses
        system_prompt: Optional system prompt
        asset_from: Source asset name
        asset_to: Target asset name
        op_name: Operation name for lineage

    Returns:
        DataFrame with LLM responses
    """
    result = df.copy()

    # Call LLM for each row
    result[output_col] = result[input_col].apply(
        lambda x: llm_resource.generate(x, system_prompt)
    )

    # Add lineage step
    if asset_from and asset_to:
        result = LineageManager.add_step_to_dataframe(
            result,
            op_name=op_name,
            asset_from=asset_from,
            asset_to=asset_to,
            params={
                "model": llm_resource.model,
                "temperature": llm_resource.temperature,
            },
            metrics={"api_calls": len(result)},
        )

    return result


def batch_call_llm(
    df: pd.DataFrame,
    llm_resource,
    input_col: str,
    output_col: str,
    system_prompt: Optional[str] = None,
) -> pd.DataFrame:
    """
    Batch call LLM for efficiency.

    Args:
        df: Input DataFrame
        llm_resource: LLM resource instance
        input_col: Column containing prompts
        output_col: Column to store responses
        system_prompt: Optional system prompt

    Returns:
        DataFrame with LLM responses
    """
    result = df.copy()
    prompts = result[input_col].tolist()
    responses = llm_resource.batch_generate(prompts, system_prompt)
    result[output_col] = responses
    return result
