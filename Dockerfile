FROM python:3.11-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt
 
COPY ./sphinx .

RUN sphinx-build -M html ./source ./build

FROM nginx:stable-alpine3.23-perl

COPY --from=builder /app/build/html/ /usr/share/nginx/html

RUN chmod -R 755 /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]