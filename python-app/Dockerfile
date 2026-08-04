FROM python:3.10-slim
WORKDIR /app
RUN pip install django
COPY . .
EXPOSE 8000
CMD ["python", "app.py", "runserver", "0.0.0.0:8000"]