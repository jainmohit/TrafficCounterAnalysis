"""
Tests for Traffic Analyzer Service
"""

import pytest
from datetime import date

from src.services.traffic_analyzer import TrafficAnalyzerService
from src.core.exceptions import InsufficientDataError


class TestTrafficAnalyzerService:
    """Tests for TrafficAnalyzerService."""
    
    def test_calculate_total_cars(self, analyzer_service):
        """Test calculating total cars."""
        total = analyzer_service.calculate_total_cars()
        assert total == 159  # 5+12+14+15+25+46+42
    
    def test_calculate_total_cars_empty(self):
        """Test total cars with no records."""
        service = TrafficAnalyzerService()
        assert service.calculate_total_cars() == 0
    
    def test_calculate_daily_counts(self, analyzer_service):
        """Test calculating daily car counts."""
        daily = analyzer_service.calculate_daily_counts()
        assert len(daily) == 1
        assert daily[date(2021, 12, 1)] == 159
    
    def test_find_top_periods(self, analyzer_service):
        """Test finding top traffic periods."""
        top = analyzer_service.find_top_periods(3)
        assert len(top) == 3
        assert top[0].car_count == 46
        assert top[1].car_count == 42
        assert top[2].car_count == 25
    
    def test_find_top_periods_empty(self):
        """Test top periods with no records."""
        service = TrafficAnalyzerService()
        top = service.find_top_periods(3)
        assert len(top) == 0
    
    def test_find_least_traffic_window(self, analyzer_service):
        """Test finding least traffic window."""
        window, total = analyzer_service.find_least_traffic_window(3)
        assert len(window) == 3
        assert total == 31  # 5+12+14
    
    def test_find_least_traffic_window_insufficient_data(self):
        """Test least traffic window with insufficient data."""
        service = TrafficAnalyzerService()
        with pytest.raises(InsufficientDataError, match="Insufficient records"):
            service.find_least_traffic_window(3)
    
    def test_set_records(self, sample_records):
        """Test setting records."""
        service = TrafficAnalyzerService()
        assert len(service.records) == 0
        
        service.set_records(sample_records)
        assert len(service.records) == 7
