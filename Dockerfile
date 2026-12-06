
# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy backend dependencies
COPY backend/requirements.txt ./backend/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r backend/requirements.txt

# Copy application files
COPY backend/ ./backend/
COPY frontend/ ./frontend/
COPY simulator/ ./simulator/

# Set backend working directory
WORKDIR /app/backend

# Expose Flask port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
