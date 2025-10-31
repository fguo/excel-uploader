# Excel Uploader

A FastAPI application that generates Excel files from JSON data.

## Features

- REST API endpoint to convert JSON data to Excel format
- Uses pandas for data manipulation
- Returns downloadable Excel files
- Optionally saves generated files to a persistent directory

## Installation

1. Install uv (if not already installed):
   ```bash
   pip install uv
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

### Using uv (development)

1. Start the server:
   ```bash
   uv run uvicorn main:app --reload
   ```

2. Access the API documentation at `http://localhost:8000/docs`

3. Send a POST request to `/api/v1/generate-excel` with JSON data:
   ```json
   {
     "data": [
       {"name": "John", "age": 30, "city": "New York"},
       {"name": "Jane", "age": 25, "city": "Los Angeles"},
       {"name": "Bob", "age": 35, "city": "Chicago"}
     ]
   }
   ```

4. The API will return an Excel file with the data.

### Using Docker (recommended for production)

1. Build and start the service:
   ```bash
   docker-compose up -d
   ```

2. Access the API documentation at `http://localhost:8000/docs`

3. Generated Excel files will be stored in the `excel_files` directory on your host machine.

4. To stop the service:
   ```bash
   docker-compose down
   ```

## API Endpoints

- `POST /api/v1/generate-excel` - Generate Excel file from JSON data
- `GET /api/v1/list-files` - List all generated Excel files
- `GET /` - Welcome message

### Generate Excel Endpoint

Send a POST request to `/api/v1/generate-excel` with JSON data:

```json
{
  "data": [
    {"name": "John", "age": 30, "city": "New York"},
    {"name": "Jane", "age": 25, "city": "Los Angeles"}
  ],
  "filename": "optional_custom_filename"  // Optional, will auto-generate if not provided
}
```

## Testing

Run tests with:
```bash
uv run pytest
```

## Dependencies

- FastAPI: Web framework
- pandas: Data manipulation
- openpyxl: Excel file handling
- uvicorn: ASGI server