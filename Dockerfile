# Use Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY model.joblib .

# Expose Flask port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
