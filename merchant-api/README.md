# Merchant API

Public REST API for merchant integrations, promotional messaging, and checkout configuration. Handles 150K+ promo message requests per minute during peak. Python 3.11, Flask, and gevent with Redis caching and Aurora read replicas.

## Run Locally
```bash
pip install -r requirements.txt
flask run --port 8080
```