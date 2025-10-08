FROM python:3.11-slim 
#For a faster build time, import slim version. FYI: there are 3 version: 3.11, 3.11-slim, 3.11-apline

# Prevent Python from writing .pyc files and enable unbuffered output
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# set working directory inside the container
WORKDIR /app

# dot after the file extension means the current working directory.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt 

# copy all remaining files from local directory into /app in the container
COPY . .

EXPOSE 5000

# Defines the default command that runs when the container starts
CMD ["python", "app.py"]
