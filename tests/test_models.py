"""
Tests for Domain Models
"""

import pytest
from datetime import datetime

from src.core.models import TrafficRecord


class TestTrafficRecord:
    """Tests for TrafficRecord model."""
    
    def test_create_valid_record(self):
        """Test creating a valid traffic record."""
        record = TrafficRecord(
            timestamp=datetime(2021, 12, 1, 5, 0),
            car_count=42
        )
        assert record.timestamp == datetime(2021, 12, 1, 5, 0)
        assert record.car_count == 42
        assert record.metadata is None
    
    def test_create_record_with_metadata(self):
        """Test creating record with metadata."""
        metadata = {"source": "sensor_1"}
        record = TrafficRecord(
            timestamp=datetime(2021, 12, 1, 5, 0),
            car_count=42,
            metadata=metadata
        )
        assert record.metadata == metadata
    
    def test_negative_car_count_raises_error(self):
        """Test that negative car count raises ValueError."""
        with pytest.raises(ValueError, match="Car count cannot be negative"):
            TrafficRecord(
                timestamp=datetime(2021, 12, 1, 5, 0),
                car_count=-5
            )
    
    def test_invalid_timestamp_type_raises_error(self):
        """Test that invalid timestamp type raises TypeError."""
        with pytest.raises(TypeError, match="Timestamp must be datetime"):
            TrafficRecord(
                timestamp="2021-12-01T05:00:00",
                car_count=42
            )
    
    def test_record_immutability(self):
        """Test that records are immutable."""
        record = TrafficRecord(
            timestamp=datetime(2021, 12, 1, 5, 0),
            car_count=42
        )
        with pytest.raises(Exception):
            record.car_count = 50
    
    def test_to_dict(self):
        """Test converting record to dictionary."""
        record = TrafficRecord(
            timestamp=datetime(2021, 12, 1, 5, 0),
            car_count=42
        )
        result = record.to_dict()
        assert result["timestamp"] == "2021-12-01T05:00:00"
        assert result["car_count"] == 42
    
    def test_from_dict(self):
        """Test creating record from dictionary."""
        data = {
            "timestamp": "2021-12-01T05:00:00",
            "car_count": 42
        }
        record = TrafficRecord.from_dict(data)
        assert record.timestamp == datetime(2021, 12, 1, 5, 0)
        assert record.car_count == 42
