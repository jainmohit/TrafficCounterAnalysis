"""
File reading and parsing
Author: Mohit Jain
"""

import logging
from pathlib import Path
from typing import List
from datetime import datetime

from src.core.models import TrafficRecord
from src.core.exceptions import FileProcessingError, InvalidDataError

logger = logging.getLogger(__name__)


class FileProcessorService:
    
    def __init__(self):
        logger.debug("FileProcessor ready")
    
    def read_file(self, filepath: str) -> List[TrafficRecord]:
        logger.info(f"Reading: {filepath}")
        
        path = Path(filepath)
        
        if not path.exists():
            raise FileProcessingError(f"File not found: {filepath}")
        
        if not path.is_file():
            raise FileProcessingError(f"Not a file: {filepath}")
        
        try:
            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            records = self._parse_lines(lines)
            logger.info(f"Parsed {len(records)} records")
            return records
            
        except IOError as e:
            logger.exception(f"IO error: {filepath}")
            raise FileProcessingError(f"Failed to read: {str(e)}") from e
    
    def _parse_lines(self, lines: List[str]) -> List[TrafficRecord]:
        records = []
        
        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            
            if not line or line.startswith('#'):
                continue
            
            try:
                record = self._parse_line(line, line_num)
                records.append(record)
            except Exception as e:
                raise InvalidDataError(
                    f"Line {line_num} invalid: {line}. {str(e)}"
                ) from e
        
        return records
    
    def _parse_line(self, line: str, line_num: int) -> TrafficRecord:
        parts = line.split()
        
        if len(parts) != 2:
            raise ValueError(f"Expected 2 parts, got {len(parts)}")
        
        timestamp_str, count_str = parts
        
        try:
            ts = datetime.fromisoformat(timestamp_str)
        except ValueError as e:
            raise ValueError(f"Bad timestamp: {timestamp_str}") from e
        
        try:
            count = int(count_str)
        except ValueError as e:
            raise ValueError(f"Bad count: {count_str}") from e
        
        return TrafficRecord(
            timestamp=ts,
            car_count=count,
            metadata={"line_number": line_num}
        )
