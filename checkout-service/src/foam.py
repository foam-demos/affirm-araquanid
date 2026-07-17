import foam
from flask import Flask

foam.init(
    service_name="checkout-service",
    environment="production" if os.getenv("ENV") == "prod" else "development",
    api_key=os.getenv("FOAM_API_KEY"),
    # Capture SQLAlchemy queries, gevent greenlet switches, and RPC calls
    auto_instrument=["sqlalchemy", "requests", "flask"],
)