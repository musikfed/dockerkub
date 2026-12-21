FROM python:3.12-slim
WORKDIR /app
COPY control/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY control/app.py /app/app.py
USER 65534:65534
ENV STATE_DIR=/data
EXPOSE 8000
CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000"]
