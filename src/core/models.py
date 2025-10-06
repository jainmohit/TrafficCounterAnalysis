"""
Traffic data models
Author: Mohit Jain
"""

from datetime import datetime
from dataclasses import dataclass, field
from typing import Optional


@dataclass(frozen=True)
class TrafficRecord:
    """Represents a single traffic measurement."""
    timestamp: datetime
    car_count: int
    metadata: Optional[dict] = field(default=None, compare=False)
    
    def __post_init__(self):
        if self.car_count < 0:
            raise ValueError(f"Car count cannot be negative: {self.car_count}")
        
        if not isinstance(self.timestamp, datetime):
            raise TypeError(f"Expected datetime, got {type(self.timestamp)}")
    
    def to_dict(self) -> dict:
        return {
            "timestamp": self.timestamp.isoformat(),
            "car_count": self.car_count,
            "metadata": self.metadata
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "TrafficRecord":
        return cls(
            timestamp=datetime.fromisoformat(data["timestamp"]),
            car_count=data["car_count"],
            metadata=data.get("metadata")
        )


@dataclass
class AnalysisResult:
    """Results from traffic analysis."""
    total_cars: int
    daily_counts: dict
    top_periods: list
    least_traffic_window: tuple
    
    def to_dict(self) -> dict:
        return {
            "total_cars": self.total_cars,
            "daily_counts": {str(k): v for k, v in self.daily_counts.items()},
            "top_periods": [r.to_dict() for r in self.top_periods],
            "least_traffic_window": {
                "records": [r.to_dict() for r in self.least_traffic_window[0]],
                "total": self.least_traffic_window[1]
            }
        }
