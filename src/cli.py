"""Command-line interface for traffic analysis."""

import argparse
import sys
from pathlib import Path
from typing import Optional

from src.config.logging_config import get_logger
from src.config.settings import get_settings
from src.services.file_processor import FileProcessor
from src.services.traffic_analyzer import TrafficAnalyzerService
from src.core.exceptions import (
    TrafficAnalysisError,
    FileProcessingError,
    ValidationError,
)

logger = get_logger(__name__)


class TrafficCounterCLI:
    """Command-line interface for traffic counter analysis."""

    def __init__(self):
        """Initialize CLI with services."""
        self.settings = get_settings()
        self.file_processor = FileProcessor()
        self.analyzer_service = TrafficAnalyzerService()
        logger.info("Traffic Counter CLI initialized")

    def run(self, file_path: Optional[str] = None) -> int:
        """
        Run the traffic analysis.

        Args:
            file_path: Path to the input file. If None, uses default from settings.

        Returns:
            Exit code (0 for success, 1 for error)
        """
        try:
            # Determine file path
            if file_path:
                input_file = Path(file_path)
            else:
                input_file = Path(self.settings.default_input_file)

            logger.info(f"Processing file: {input_file}")

            # Validate file exists
            if not input_file.exists():
                logger.error(f"File not found: {input_file}")
                print(f"Error: File not found: {input_file}", file=sys.stderr)
                return 1

            # Process file
            records = self.file_processor.process_file(input_file)
            logger.info(f"Successfully processed {len(records)} records")

            # Analyze data
            result = self.analyzer_service.analyze(records)
            logger.info("Analysis completed successfully")

            # Display results
            self._display_results(result)

            return 0

        except FileProcessingError as e:
            logger.error(f"File processing error: {e}")
            print(f"Error processing file: {e}", file=sys.stderr)
            return 1

        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            print(f"Validation error: {e}", file=sys.stderr)
            return 1

        except TrafficAnalysisError as e:
            logger.error(f"Analysis error: {e}")
            print(f"Analysis error: {e}", file=sys.stderr)
            return 1

        except Exception as e:
            logger.exception(f"Unexpected error: {e}")
            print(f"Unexpected error: {e}", file=sys.stderr)
            return 1

    def _display_results(self, result) -> None:
        """Display analysis results in a formatted way."""
        print("\n" + "=" * 60)
        print("TRAFFIC ANALYSIS RESULTS")
        print("=" * 60)

        # Total cars
        print(f"\nTotal cars: {result.total_cars}")

        # Daily counts
        print("\nDaily counts:")
        print("-" * 40)
        for daily in result.daily_counts:
            print(f"{daily.date} {daily.count}")

        # Top 3 half hours
        print("\nTop 3 half hours with most cars:")
        print("-" * 40)
        for record in result.top_half_hours:
            print(f"{record.timestamp} {record.count}")

        # Least busy period
        print("\nLeast busy 1.5 hour period:")
        print("-" * 40)
        for record in result.least_busy_period:
            print(f"{record.timestamp} {record.count}")

        print("\n" + "=" * 60)


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Traffic Counter Analysis Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                          # Use default input file
  %(prog)s data/traffic.txt         # Analyze specific file
  %(prog)s --file data/traffic.txt  # Analyze specific file (explicit)
        """,
    )

    parser.add_argument(
        "file",
        nargs="?",
        help="Path to the traffic data file (default: sample_data.txt)",
    )

    parser.add_argument(
        "--file",
        "-f",
        dest="file_flag",
        help="Path to the traffic data file (alternative syntax)",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Traffic Counter CLI 1.0.0",
    )

    args = parser.parse_args()

    # Determine file path from arguments
    file_path = args.file or args.file_flag

    # Run CLI
    cli = TrafficCounterCLI()
    exit_code = cli.run(file_path)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
