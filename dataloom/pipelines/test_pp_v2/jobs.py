"""
Pipeline Job Definitions
========================

Job definitions for this pipeline.
"""

from dagster import define_asset_job, AssetSelection

from dataloom.pipelines._template.config import PIPELINE_NAME

# Define job to materialize all assets in this pipeline
template_job = define_asset_job(
    name=f"{PIPELINE_NAME}_job",
    selection=AssetSelection.groups(PIPELINE_NAME),
    description="Materialize all template pipeline assets",
)
