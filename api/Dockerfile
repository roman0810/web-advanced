# Выберите образ Python (например, последнюю версию 3.x)
FROM python:3.9-slim

# Установите рабочую директорию в контейнере
WORKDIR /app

# Скопируйте зависимости (если есть requirements.txt)
COPY requirements.txt .

# Установите зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Скопируйте текущую папку в контейнер
COPY . .

# Запустите скрипт (замените app.py на имя вашего файла)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]