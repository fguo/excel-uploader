# Excel Uploader Project

## Project Overview
This is a FastAPI project that implements a REST API to generate Excel files from JSON data. The API accepts a list of objects in JSON format and uses pandas to write the data to an Excel file, which is then returned to the user.

## Project Structure
```
excel_uploader/
├── README.md
├── QWEN.md
├── pyproject.toml
├── uv.lock
├── main.py
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── api/
│       ├── __init__.py
│       └── routes.py
└── tests/
    ├── __init__.py
    └── test_api.py
```

## Technology Stack
- **Backend Framework**: FastAPI (Python)
- **Dependency Management**: uv
- **Excel Processing**: pandas
- **ASGI Server**: uvicorn

## Development Environment Setup
1. Install Python 3.8+
2. Install uv: `pip install uv`
3. Install dependencies: `uv sync`

## Key Dependencies
- fastapi - Web framework
- pandas - Data manipulation and Excel generation
- uvicorn - ASGI server for running the application
- python-multipart - For handling file uploads (if needed later)

## Development Workflow
1. Initialize the project with `uv init`
2. Install dependencies with `uv add [package]`
3. Run the development server with `uv run uvicorn main:app --reload`
4. Build and package with `uv build`

## Main API Endpoint
- POST `/generate-excel` - Accepts JSON data and returns an Excel file

## Common Commands
```bash
# Install uv (if not already installed)
pip install uv

# Initialize project
uv init

# Add dependencies
uv add fastapi pandas uvicorn python-multipart

# Run development server
uv run uvicorn main:app --reload

# Run tests (when implemented)
uv run pytest

# Build project
uv build
```

## Development Guidelines
- Follow Python best practices and PEP 8
- Use type hints for all function signatures
- Write docstrings for all public functions
- Handle errors gracefully with appropriate HTTP status codes
- Validate input data before processing
- Write unit tests for all functionality

## Security Considerations
- Validate and sanitize all input data
- Limit the size of JSON payloads
- Implement rate limiting for API endpoints
- Handle file generation securely
- Return appropriate error messages without exposing internals

## Future Enhancements
- Add authentication and authorization
- Support for different Excel formats (xlsx, xls, csv)
- Customizable column formatting
- Template-based Excel generation
- Bulk processing capabilities
- Integration with cloud storage services