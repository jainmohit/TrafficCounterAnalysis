"""
Tests for File Processor Service
"""

import pytest
from pathlib import Path

from src.services.file_processor import FileProcessorService
from src.core.exceptions import FileProcessingError, InvalidDataError


class TestFileProcessorService:
    """Tests for FileProcessorService."""
    
    def test_read_valid_file(self, file_processor_service, temp_data_file):
        """Test reading a valid data file."""
        records = file_processor_service.read_file(temp_data_file)
        assert len(records) == 7
        assert records[0].car_count == 5
        assert records[-1].car_count == 42
    
    def test_read_nonexistent_file(self, file_processor_service):
        """Test reading a file that doesn't exist."""
        with pytest.raises(FileProcessingError, match="File not found"):
            file_processor_service.read_file("nonexistent.txt")
    
    def test_read_invalid_format(self, file_processor_service, tmp_path):
        """Test reading file with invalid format."""
        invalid_file = tmp_path / "invalid.txt"
        invalid_file.write_text("2021-12-01T05:00:00\n")  # Missing car count
        
        with pytest.raises(InvalidDataError, match="Invalid format"):
            file_processor_service.read_file(str(invalid_file))
    
    def test_skip_empty_lines(self, file_processor_service, tmp_path):
        """Test that empty lines are skipped."""
        file_with_empty = tmp_path / "empty_lines.txt"
        file_with_empty.write_text("""2021-12-01T05:00:00 5

2021-12-01T05:30:00 12
""")
        records = file_processor_service.read_file(str(file_with_empty))
        assert len(records) == 2
    
    def test_skip_comment_lines(self, file_processor_service, tmp_path):
        """Test that comment lines are skipped."""
        file_with_comments = tmp_path / "comments.txt"
        file_with_comments.write_text("""# This is a comment
2021-12-01T05:00:00 5
# Another comment
2021-12-01T05:30:00 12
""")
        records = file_processor_service.read_file(str(file_with_comments))
        assert len(records) == 2
    
    def test_invalid_timestamp_format(self, file_processor_service, tmp_path):
        """Test handling of invalid timestamp format."""
        invalid_file = tmp_path / "invalid_timestamp.txt"
        invalid_file.write_text("2021/12/01 05:00:00 5\n")
        
        with pytest.raises(InvalidDataError, match="Invalid timestamp format"):
            file_processor_service.read_file(str(invalid_file))
    
    def test_invalid_car_count(self, file_processor_service, tmp_path):
        """Test handling of invalid car count."""
        invalid_file = tmp_path / "invalid_count.txt"
        invalid_file.write_text("2021-12-01T05:00:00 abc\n")
        
        with pytest.raises(InvalidDataError, match="Invalid car count"):
            file_processor_service.read_file(str(invalid_file))
