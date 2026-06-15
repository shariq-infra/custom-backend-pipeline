FROM alpine:3.20

# Install Python 3 and remove package cache to keep image size small
RUN apk add --no-cache python3

# Set the working directory inside the container
WORKDIR /app

# Copy our app.py from our Mac into the container's working directory
COPY app.py /app/

# Expose port 8080 to match our application configuration
EXPOSE 8080

# Command to execute when the container starts
CMD ["python3", "app.py"]
