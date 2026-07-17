# Feature Store API

Online ML feature serving with Aurora MySQL partitioned tables. Serves 20M users with <100ms p98 latency. Supports fast rollbacks to previous feature batches for data quality issues. Built on Python 3.11, Flask, and SQLAlchemy with protobuf serialization.

## Run Locally
```bash
pip install -r requirements.txt
flask run --port 5000
```