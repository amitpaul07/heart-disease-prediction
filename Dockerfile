# Use an official Python image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install required Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy application and trained model
COPY App/ ./App/
COPY Model/ ./Model/

# Expose the application port
EXPOSE 8000

# Start the FastAPI application
CMD ["sh", "-c", "uvicorn App.main:app --host 0.0.0.0 --port ${PORT:-8000}"]