FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install Flask & Redis directly
RUN pip install --no-cache-dir flask redis

# Copy application code
COPY . .

# Expose Flask default port
EXPOSE 5000

# Run the Flask app
CMD ["python", "app.py"]