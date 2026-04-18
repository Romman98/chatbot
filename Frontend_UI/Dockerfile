# ui/Dockerfile
FROM python:3.11.4

WORKDIR /app

COPY . .

RUN pip install streamlit requests

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]