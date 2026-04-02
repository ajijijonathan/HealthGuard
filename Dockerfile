FROM python:3.10-slim-bookworm

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN apt-get update && apt-get upgrade -y && pip install --no-cache-dir -r requirements.txt && apt-get clean && rm -rf /var/lib/apt/lists/*

# Copy the entire 'app' folder into the container
COPY app /app/app

# Expose Flask's default port
EXPOSE 5000

# Run your app located in the 'app' folder
CMD ["python", "run.py"]