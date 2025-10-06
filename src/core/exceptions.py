"""
Custom Exceptions

Domain-specific exceptions for better error handling.
"""


class TrafficAnalysisError(Exception):
    """Base exception for traffic analysis errors."""
    pass


class InvalidDataError(TrafficAnalysisError):
    """Raised when input data is invalid."""
    pass


class InsufficientDataError(TrafficAnalysisError):
    """Raised when there's not enough data for analysis."""
    pass


class FileProcessingError(TrafficAnalysisError):
    """Raised when file processing fails."""
    pass
