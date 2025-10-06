"""
CLI for traffic analysis
Author: Mohit Jain
"""

import sys
import logging
from pathlib import Path
from typing import Optional

from src.services.traffic_analyzer import TrafficAnalyzerService
from src.services.file_processor import FileProcessorService
from src.utils.logging import setup_logging
from src.config.settings import get_settings

logger = logging.getLogger(__name__)


def print_report(analyzer: TrafficAnalyzerService) -> None:
    print("\n" + "="*60)
    print("TRAFFIC COUNTER ANALYSIS REPORT")
    print("="*60 + "\n")
    
    # Total
    total = analyzer.calculate_total_cars()
    print(f"Total cars: {total}\n")
    
    # Daily breakdown
    print("Daily car counts:")
    daily = analyzer.calculate_daily_counts()
    for day, count in daily.items():
        print(f"  {day} {count}")
    print()
    
    # Top 3 busiest periods
    print("Top 3 half hours with most cars:")
    top = analyzer.find_top_periods(3)
    for rec in top:
        ts = rec.timestamp.strftime("%Y-%m-%dT%H:%M:%S")
        print(f"  {ts} {rec.car_count}")
    print()
    
    # Quietest 1.5hr window
    print("1.5 hour period with least cars:")
    try:
        window, total_count = analyzer.find_least_traffic_window(3)
        for rec in window:
            ts = rec.timestamp.strftime("%Y-%m-%dT%H:%M:%S")
            print(f"  {ts} {rec.car_count}")
        print(f"  Total for period: {total_count}")
    except Exception as e:
        print(f"  Error: {str(e)}")
    
    print("\n" + "="*60 + "\n")


def main(filepath: Optional[str] = None) -> int:
    setup_logging()
    settings = get_settings()
    
    logger.info(f"Starting {settings.app_name}")
    
    # Get file path from args if not provided
    if filepath is None:
        if len(sys.argv) < 2:
            print("Usage: python -m src.cli.main <input_file>")
            print("Example: python -m src.cli.main data/sample_data.txt")
            return 1
        filepath = sys.argv[1]
    
    if not Path(filepath).exists():
        logger.error(f"File not found: {filepath}")
        print(f"Error: File '{filepath}' not found")
        return 1
    
    try:
        # Load and process
        processor = FileProcessorService()
        records = processor.read_file(filepath)
        
        analyzer = TrafficAnalyzerService(records)
        print_report(analyzer)
        
        logger.info("Done")
        return 0
        
    except Exception as e:
        logger.exception(f"Error: {str(e)}")
        print(f"Error: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
