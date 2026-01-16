"""Setup script for DataLoom."""

from setuptools import setup, find_packages

setup(
    name="dataloom",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "dagster>=1.6.0",
        "dagster-webserver>=1.6.0",
        "duckdb>=0.9.0",
        "pandas>=2.0.0",
    ],
)
