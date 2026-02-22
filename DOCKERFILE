# Use official lightweight Python image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file first (better caching)
COPY mini_project.txt .

# Install dependencies
RUN pip3 install --no-cache-dir -r mini_project.txt

# Copy the rest of the project files
COPY . .

# Default command to run your app
CMD ["python3", "app.py"]
