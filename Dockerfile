# Use Python 3.9 slim image as base
FROM python:3.9-slim


# Set working directory
WORKDIR /app

# Copy project files
COPY pyproject.toml ./
COPY main.py ./
COPY app/ ./app/

# Install dependencies using pip
RUN pip install --no-cache-dir --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple && \
    pip install --no-cache-dir fastapi pandas uvicorn openpyxl python-multipart -i https://pypi.tuna.tsinghua.edu.cn/simple

# Create directory for storing Excel files
RUN mkdir -p /excel_files

# Create non-root user
RUN useradd --create-home --shell /bin/bash app
USER app

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]