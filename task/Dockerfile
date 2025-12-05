# Official Python 3.10 slim image
FROM python:3.10-slim

# Setting the working directory
WORKDIR /task

# Installing system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copying the project files
COPY . /task

# Installing the Python dependencies
RUN pip install --no-cache-dir pandas pytest openpyxl

# Making scripts executable
RUN chmod +x /task/solution.sh /task/solution.py /task/run-tests.sh

# Default command (not necessary)
CMD ["bash", "-lc", "./solution.sh"]

