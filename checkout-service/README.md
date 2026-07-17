# Checkout Service

Real-time credit underwriting and decisioning engine for Affirm checkout flow. Handles 150+ decisions/minute at peak (5-10x normal traffic during BFCM). Built on Python 3.11, Flask, gevent, and SQLAlchemy. Runs on EKS with Aurora MySQL backend and ProxySQL connection pooling.

## Run Locally
```bash
pip install -r requirements.txt
python src/app.py
```