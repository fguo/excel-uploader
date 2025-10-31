import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_excel():
    # Test data
    test_data = {
        "data": [
            {"name": "John", "age": 30, "city": "New York"},
            {"name": "Jane", "age": 25, "city": "Los Angeles"},
            {"name": "Bob", "age": 35, "city": "Chicago"}
        ]
    }
    
    # Send POST request
    response = client.post("/api/v1/generate-excel", json=test_data)
    
    # Check response
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    assert "content-disposition" in response.headers
    assert ".xlsx" in response.headers["content-disposition"]
    
    # Check that we received some data
    assert len(response.content) > 0

def test_generate_excel_with_filename():
    # Test data with custom filename
    test_data = {
        "data": [
            {"name": "John", "age": 30, "city": "New York"},
            {"name": "Jane", "age": 25, "city": "Los Angeles"}
        ],
        "filename": "test_custom_file"
    }
    
    # Send POST request
    response = client.post("/api/v1/generate-excel", json=test_data)
    
    # Check response
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    assert "content-disposition" in response.headers
    assert "test_custom_file.xlsx" in response.headers["content-disposition"]

def test_list_files():
    # Test list files endpoint
    response = client.get("/api/v1/list-files")
    assert response.status_code == 200
    assert "files" in response.json()

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()