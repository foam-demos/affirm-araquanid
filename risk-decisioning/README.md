# Risk Decisioning Service

ML-powered fraud detection and credit risk scoring microservice. Performs feature extraction from credit reports, external fraud signals, and user behavior. Uses Python 3.11, protobuf for RPC, and connects to feature-store-api for historical user features.

## Run Locally
```bash
pip install -r requirements.txt
python -m src.main
```