"""
Pytest Configuration and Fixtures

Shared test fixtures and configuration.
"""

import pytest
from datetime import datetime
from typing import List

from src.core.models import TrafficRecord
from src.services.traffic_analyzer import TrafficAnalyzerService
from src.services.file_processor import FileProcessorService


@pytest.fixture
def sample_records() -> List[TrafficRecord]:
    """Fixture providing sample traffic records."""
    return [
        TrafficRecord(timestamp=datetime(2021, 12, 1, 5, 0), car_count=5),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 5, 30), car_count=12),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 6, 0), car_count=14),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 6, 30), car_count=15),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 7, 0), car_count=25),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 7, 30), car_count=46),
        TrafficRecord(timestamp=datetime(2021, 12, 1, 8, 0), car_count=42),
    ]


@pytest.fixture
def analyzer_service(sample_records) -> TrafficAnalyzerService:
    """Fixture providing configured analyzer service."""
    service = TrafficAnalyzerService(sample_records)
    return service


@pytest.fixture
def file_processor_service() -> FileProcessorService:
    """Fixture providing file processor service."""
    return FileProcessorService()


@pytest.fixture
def sample_file_content() -> str:
    """Fixture providing sample file content."""
    return """2021-12-01T05:00:00 5
2021-12-01T05:30:00 12
2021-12-01T06:00:00 14
2021-12-01T06:30:00 15
2021-12-01T07:00:00 25
2021-12-01T07:30:00 46
2021-12-01T08:00:00 42
"""


@pytest.fixture
def temp_data_file(tmp_path, sample_file_content):
    """Fixture providing temporary data file."""
    file_path = tmp_path / "test_data.txt"
    file_path.write_text(sample_file_content)
    return str(file_path)
