
# Use Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

COPY templates/ templates/

COPY static/ static/

# Create directory for database
RUN mkdir -p /app/instance

# Expose Flask application port
EXPOSE 5000

# Start application using production server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
