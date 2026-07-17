import foam
import os

foam.init(
    service_name="risk-decisioning",
    environment="production" if os.getenv("ENV") == "prod" else "development",
    api_key=os.getenv("FOAM_API_KEY"),
    auto_instrument=["sqlalchemy", "requests", "grpc"],
)