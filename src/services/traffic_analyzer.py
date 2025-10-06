"""
Traffic analysis logic
Author: Mohit Jain
"""

import logging
from datetime import date
from typing import List, Dict, Tuple
from collections import defaultdict

from src.core.models import TrafficRecord
from src.core.exceptions import InsufficientDataError
from src.config.settings import get_settings

logger = logging.getLogger(__name__)


class TrafficAnalyzerService:
    
    def __init__(self, records: List[TrafficRecord] = None):
        self._records = records or []
        self._settings = get_settings()
        logger.debug(f"Initialized with {len(self._records)} records")
    
    @property
    def records(self) -> List[TrafficRecord]:
        return self._records
    
    def set_records(self, records: List[TrafficRecord]) -> None:
        logger.info(f"Loading {len(records)} records")
        self._records = records
    
    def calculate_total_cars(self) -> int:
        if not self._records:
            logger.warning("No records to calculate")
            return 0
        
        total = sum(r.car_count for r in self._records)
        logger.info(f"Total: {total}")
        return total
    
    def calculate_daily_counts(self) -> Dict[date, int]:
        daily = defaultdict(int)
        
        for rec in self._records:
            daily[rec.timestamp.date()] += rec.car_count
        
        result = dict(sorted(daily.items()))
        logger.info(f"Processed {len(result)} days")
        return result
    
    def find_top_periods(self, n: int = None) -> List[TrafficRecord]:
        if n is None:
            n = self._settings.default_top_periods
        
        if not self._records:
            return []
        
        # Sort by count, highest first
        sorted_recs = sorted(self._records, key=lambda r: r.car_count, reverse=True)
        top = sorted_recs[:n]
        
        logger.info(f"Top {n}: {[r.car_count for r in top]}")
        return top
    
    def find_least_traffic_window(self, window_size: int = 3) -> Tuple[List[TrafficRecord], int]:
        min_required = max(window_size, self._settings.min_records_for_analysis)
        
        if len(self._records) < min_required:
            raise InsufficientDataError(
                f"Need at least {min_required} records, got {len(self._records)}"
            )
        
        # Need chronological order for sliding window
        sorted_recs = sorted(self._records, key=lambda r: r.timestamp)
        
        min_total = float('inf')
        min_window = []
        
        # Slide through and find minimum
        for i in range(len(sorted_recs) - window_size + 1):
            window = sorted_recs[i:i + window_size]
            total = sum(r.car_count for r in window)
            
            if total < min_total:
                min_total = total
                min_window = window
        
        logger.info(f"Least traffic window: {min_total} cars")
        return min_window, min_total
