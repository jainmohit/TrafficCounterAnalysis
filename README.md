# Traffic Counter Analysis System

**Author:** Mohit Jain

A production-ready solution for analyzing automated traffic counter data with comprehensive logging, professional architecture, and full test coverage.

## Features

- **Clean Architecture**: Layered design with separation of concerns (Service, Core, Config)
- **Comprehensive Logging**: Structured logging with rotation and configurable levels
- **Configuration Management**: Environment-based configuration with Pydantic
- **Full Test Coverage**: Unit and integration tests with pytest
- **Type Safety**: Full type hints and Pydantic validation
- **Error Handling**: Custom exception hierarchy with clear error messages
- **CLI Interface**: Easy-to-use command-line interface

## Quick Start

### Installation

\`\`\`bash
# Clone repository
git clone git@github.com:jainmohit/TrafficCounterAnalysis.git
cd TrafficCounterAnalysis

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
make install

# Run with sample data
make run
\`\`\`

## Project Structure

\`\`\`
.
├── src/
│   ├── services/              # Service layer
│   │   ├── traffic_analyzer.py    # Analysis business logic
│   │   └── file_processor.py      # File processing service
│   ├── core/                  # Domain layer
│   │   ├── models.py          # Domain entities
│   │   └── exceptions.py      # Custom exceptions
│   ├── config/                # Configuration
│   │   └── settings.py        # Environment-based config
│   ├── utils/                 # Utilities
│   │   └── logging.py         # Logging
│   └── cli.py                 # Command-line interface
├── tests/                     # Test suite
│   ├── conftest.py           # Test fixtures
│   ├── test_models.py        # Model tests
│   ├── test_file_processor.py # File processing tests
│   └── test_traffic_analyzer.py # Analysis tests
├── sample_data.txt           # Example input file
├── requirements.txt          # Python dependencies
├── Makefile                  # Build automation
└── README.md                 # This file
\`\`\`

## Usage

### Command Line Interface

Analyze a traffic data file:

\`\`\`bash
# Using Make
make run

# Or directly with Python
python -m src.cli sample_data.txt

# Analyze custom file
python -m src.cli path/to/your/data.txt
\`\`\`

### Output Example

\`\`\`
============================================================
TRAFFIC ANALYSIS RESULTS
============================================================

Total cars: 413

Daily counts:
------------------------------------------------------------
2021-12-01 179
2021-12-05 81
2021-12-08 149
2021-12-09 4

Top 3 half hours with most cars:
------------------------------------------------------------
2021-12-01T07:30:00 46
2021-12-01T08:00:00 42
2021-12-08T18:00:00 33

Least busy 1.5 hour period:
------------------------------------------------------------
2021-12-05T12:30:00 6
2021-12-05T13:30:00 9
2021-12-05T14:30:00 11

============================================================
\`\`\`

## Testing

### Run Tests

\`\`\`bash
# Run all tests
make test

# Run with coverage
make test-coverage

\`\`\`

### Test Coverage

The project includes comprehensive tests:
- **Unit Tests**: Domain models, services, file processing
- **Integration Tests**: Service layer interactions
- **Edge Cases**: Invalid inputs, boundary conditions

Coverage report is generated in `htmlcov/index.html`

## Configuration

### Environment Variables

Create a `.env` file for custom configuration:

\`\`\`bash
# Application
APP_NAME=Traffic Counter Analysis
ENVIRONMENT=development

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# File Processing
DEFAULT_INPUT_FILE=sample_data.txt
MAX_FILE_SIZE=10485760
\`\`\`

Available configuration:

| Variable | Description | Default |
|----------|-------------|---------|
| `APP_NAME` | Application name | `Traffic Counter Analysis` |
| `ENVIRONMENT` | Environment (development/production) | `development` |
| `LOG_LEVEL` | Logging level | `INFO` |
| `LOG_FILE` | Log file path | `logs/app.log` |
| `DEFAULT_INPUT_FILE` | Default input file | `sample_data.txt` |
| `MAX_FILE_SIZE` | Max file size (bytes) | `10485760` (10MB) |

### Logging Configuration

\`\`\`bash
# Set log level
export LOG_LEVEL=DEBUG

# Run with custom log level
LOG_LEVEL=DEBUG python -m src.cli sample_data.txt
\`\`\`

Available levels: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`

### Log Output

Logs are written to:
- **Console**: Real-time stdout output with color coding
- **File**: `logs/app.log` with rotation (10MB max, 5 backups)

## Development

### Setup Development Environment

\`\`\`bash
# Install development dependencies
make install-dev

# Run tests
make test

# Format code
make format

# Run linters
make lint
\`\`\`

### Code Quality Tools

\`\`\`bash
# Format code with black and isort
make format

# Run linters (flake8, mypy)
make lint

# Run all quality checks
make format && make lint && make test
\`\`\`

### Development Workflow

1. Create feature branch
2. Write tests first (TDD)
3. Implement feature
4. Run `make format lint test`
5. Commit and push
6. Create pull request

## Architecture

### Layered Architecture

\`\`\`
┌─────────────────────────────────────┐
│       CLI Layer (User Interface)    │  Command-line interface
├─────────────────────────────────────┤
│       Service Layer (Business)      │  Analysis, File Processing
├─────────────────────────────────────┤
│      Core Layer (Domain Models)     │  Entities, Exceptions
├─────────────────────────────────────┤
│    Config Layer (Configuration)     │  Settings, Logging
└─────────────────────────────────────┘
\`\`\`


## Input File Format

The input file should contain one record per line:

\`\`\`
<ISO-8601-timestamp> <car-count>
\`\`\`

Example:
\`\`\`
2021-12-01T05:00:00 5
2021-12-01T05:30:00 12
2021-12-01T06:00:00 14
\`\`\`

Rules:
- Timestamp: ISO 8601 format (`yyyy-mm-ddThh:mm:ss`)
- Car count: Non-negative integer
- Separator: Single space
- Empty lines and lines starting with `#` are ignored

## Error Handling

### Exception Hierarchy

\`\`\`
Exception
└── TrafficAnalysisError
    ├── ValidationError
    ├── InsufficientDataError
    └── FileProcessingError
\`\`\`

### Error Messages

All errors include:
- Clear description of the problem
- Context about what was being processed
- Suggestions for resolution (when applicable)

## Requirements

- Python 3.11+
- See `requirements.txt` for Python dependencies


# Check coverage
make test-coverage
\`\`\`

### File Not Found

\`\`\`bash
# Check file path
ls -la sample_data.txt

# Use absolute path
python -m src.cli /absolute/path/to/data.txt
\`\`\`

### Log Files

\`\`\`bash
# Check logs directory
mkdir -p logs

# View recent logs
tail -f logs/app.log
\`\`\`

## Support

For issues or questions:
1. Check logs for error messages (`logs/app.log`)
2. Verify input file format matches specification
3. Ensure all dependencies are installed (`make install`)
