# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy app files
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir flask pymongo

# Expose Flask port
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]
