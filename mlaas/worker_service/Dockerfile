FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip setuptools wheel

COPY requirements.txt .

RUN pip install --no-cache-dir \
    -r requirements.txt

ENV CMAKE_ARGS="-DLLAMA_METAL=off -DLLAMA_BLAS=OFF -DLLAMA_CUBLAS=OFF"
RUN pip install --no-cache-dir llama-cpp-python==0.2.20

COPY common/ /app/common/

COPY worker_service/ /app/worker_service/

RUN mkdir -p /app/models

# Run the worker
CMD ["python", "-m", "worker_service.main"]
