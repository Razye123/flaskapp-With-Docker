# 1. Set the base image
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy requirements from your host machine into the /app directory
COPY requirements.txt .

# 4. Install the requirements inside /app
RUN pip install -r requirements.txt

# 5. Copy the rest of your project files
COPY . .

# 6. Specify the command to run your Flask application
CMD ["python", "app.py"]
