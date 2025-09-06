

#stage 1 : Build stage 
FROM python:3.8-slim as build

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    libmariadb-dev \
    pkg-config

COPY . /app  

RUN pip install flask Mysqlclient

# Stage 2: Production stage

FROM python:3.8-slim

WORKDIR /app

COPY --from=Build /app /app/

EXPOSE 5000

CMD ["python", "app.py"] 

