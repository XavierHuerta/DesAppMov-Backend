# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies (needed for mysqlclient)
RUN apt-get update && apt-get install -y \
    pkg-config \
    python3-dev \
    default-libmysqlclient-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copy project
COPY . /app/

# Expose port (internal)
EXPOSE 8000

# Run gunicorn (you might need to install gunicorn in requirements, adding it now via command or file)
# For dev/simple setup, we can use runserver, but gunicorn is better.
# Let's add gunicorn to requirements or install it here.
RUN pip install gunicorn

# CMD ["gunicorn", "--bind", "0.0.0.0:8000", "web_movil_escolar_api.wsgi:application"]
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
