# Use official Python image
FROM python:3.12-slim

# set working directory 
WORKDIR /app 

# prevent python from buffering logs 
ENV PYTHONUNBUFFERED=1 

# install system dependencies 
RUN apt-get update && apt-get install -y \ 
build-essential \ 
git \ 
&& rm -rf /var/lib/apt/lists/* 

# copy requirements first (for caching) 
COPY requirements.txt .

# the tiny "CPU-only" version of torch
# This reduces the download from 800MB+ to about 160MB
RUN pip install torch torchvision --no-cache-dir --index-url https://download.pytorch.org/whl/cpu --default-timeout=1000

# install python dependenceis 
RUN pip install --upgrade pip && \ 
pip install --no-cache-dir --default-timeout=1000 -r requirements.txt 

# Pre-download the Cross-Encoder model so the app starts instantly
RUN python -c "import socket; socket.setdefaulttimeout(1000); from sentence_transformers import CrossEncoder; CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')"

# COPY ENTIRE PROJECT
COPY . .

#expose port (HuggingFace)
EXPOSE 7860

# Run streamlit 
CMD [ "streamlit", "run", "app/streamlit_app.py", "--server.port=7860", "--server.address=0.0.0.0"]