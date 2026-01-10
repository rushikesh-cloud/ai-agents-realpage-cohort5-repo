## Dockerfile

FROM python:3.9-slim-buster

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose the port your application listens on (if it's a web app)
EXPOSE 8001

CMD ["uvicorn", "api:app", "--port", "8001", "--host", "0.0.0.0"]