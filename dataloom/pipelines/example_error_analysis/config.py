"""
Error Analysis Pipeline Configuration
=====================================
"""

PIPELINE_NAME = "error_analysis"
PIPELINE_DESCRIPTION = "SFT data production from model evaluation errors"
PIPELINE_AUTHOR = "DataLoom Team"
PIPELINE_VERSION = "0.1.0"

# System prompts
ANALYSIS_PROMPT = """You are an expert at analyzing model errors and generating training data.
Given an error log, analyze the mistake and generate a training question that would help
the model learn to avoid this type of error."""

DISTILL_PROMPT = """Provide a clear, educational answer to the following question.
Be concise but thorough."""
