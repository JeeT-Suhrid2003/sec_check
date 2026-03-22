FROM python:3.11-slim
WORKDIR /app 
COPY requirement.txt .
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirement.txt
COPY malacious_app.py .
EXPOSE 5000
CMD [ "python", "malacious_app.py" ]
