"""
Setup configuration
Author: Mohit Jain
"""

from setuptools import setup, find_packages

setup(
    name="TrafficCounterAnalysis",
    version="1.0.0",
    author="Mohit Jain",
    description="Traffic counter analysis tool",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "pydantic>=2.0.0",
        "pydantic-settings>=2.0.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "TrafficCounterAnalysis=src.cli.main:main",
        ],
    },
)
