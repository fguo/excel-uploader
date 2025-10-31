from fastapi import APIRouter, Response
from pydantic import BaseModel
from typing import List, Dict, Any
import pandas as pd
import io
import os
from datetime import datetime
import logging


router = APIRouter()

# Directory to store Excel files
EXCEL_FILES_DIR = "/app/excel_files"

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ExcelData(BaseModel):
    data: List[Dict[str, Any]]
    filename: str = None

@router.post("/generate-excel")
async def generate_excel(excel_data: ExcelData):
    """
    Generate an Excel file from JSON data
    
    Args:
        excel_data: A list of dictionaries representing rows of data and optional filename
        
    Returns:
        Excel file as a downloadable attachment
    """
    # Convert JSON data to DataFrame
    data = excel_data.data
    if len(data) > 1:
        data.pop()
    df = pd.DataFrame(data)
    
    # Generate filename if not provided
    if excel_data.filename:
        filename = excel_data.filename
        # Ensure filename ends with .xlsx
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_data_{timestamp}.xlsx"
    
    # Save file to disk if directory exists
    file_path = os.path.join(EXCEL_FILES_DIR, filename)
    try:
        # Ensure directory exists
        if not os.path.exists(EXCEL_FILES_DIR):
            os.makedirs(EXCEL_FILES_DIR)
        df.to_excel(file_path, index=False, sheet_name='Sheet1')
    except Exception as e:
        # If we can't save to disk, we'll just return the file
        logger.error(f"Failed to create Excel file: {e}")
        pass
    
    # Also return file as response
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Sheet1')
    output.seek(0)
    
    # Return Excel file as response
    headers = {
        'Content-Disposition': f'attachment; filename="{filename}"'
    }
    return Response(content=output.getvalue(), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers=headers)

@router.get("/list-files")
async def list_excel_files():
    """
    List all generated Excel files
    
    Returns:
        List of Excel files in the storage directory
    """
    try:
        files = []
        if os.path.exists(EXCEL_FILES_DIR):
            files = [f for f in os.listdir(EXCEL_FILES_DIR) if f.endswith('.xlsx')]
        return {"files": files}
    except Exception as e:
        logger.error(f"Failed to list Excel files: {e}")
        return {"error": str(e)}