FROM python:3.12-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the contents of your local 'app' folder into the container's '/app'
COPY ./app .

# Change the CMD to point to 'main:app' instead of 'app.main:app'
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

