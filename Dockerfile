# Step 1: Use an official Python image with Python 3.10 or higher
FROM python:3.11-slim

# Step 2: Set the working directory in the container
WORKDIR /app

# Step 3: Copy the requirements.txt file into the container
COPY requirements.txt /app/

# Step 4: Upgrade pip and install dependencies inside the container
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the entire project into the container
COPY . /app/

# Step 6: Expose the port that Streamlit uses (8501)
EXPOSE 8501

# Step 7: Define the command to run Streamlit with your app
CMD ["streamlit", "run", "main.py", "--server.address", "0.0.0.0", "--server.port", "8501"]
