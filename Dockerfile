FROM python:3.11-slim
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy ONLY essential files (NO folder copies)
COPY app.py .
COPY model.pkl .
COPY templates/index.html ./templates/index.html

EXPOSE 5000
CMD ["python", "app.py"]


