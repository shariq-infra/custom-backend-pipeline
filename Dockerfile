FROM python:3.12-alpine

# Set the working directory
WORKDIR /app

# Copy the requirements file and install dependencies FIRST
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your actual application code
COPY app.py .

# Expose both the API port and the Metrics port
EXPOSE 8080 8000

# Boot the application
CMD ["python", "app.py"]
