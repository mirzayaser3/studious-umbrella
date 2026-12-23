FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN useradd --uid 10001 --create-home appuser
USER appuser
EXPOSE 8000
CMD ["python", "app.py"]
