"""
Error Analysis Pipeline Jobs
============================
"""

from dagster import define_asset_job, AssetSelection

from dataloom.pipelines.example_error_analysis.config import PIPELINE_NAME

error_analysis_job = define_asset_job(
    name=f"{PIPELINE_NAME}_job",
    selection=AssetSelection.groups(PIPELINE_NAME),
    description="Materialize all error analysis pipeline assets",
)
