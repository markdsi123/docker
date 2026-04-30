# Use a lightweight Python base image
FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /home

# Create folder for output
RUN mkdir -p /home/data/output

# Copy text files into container
COPY data/ /home/data/

# Copy Python script into container
COPY script.py /home/

# Run the script when container starts
CMD ["python", "script.py"]