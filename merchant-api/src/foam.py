import foam
import os
from flask import Flask

foam.init(
    service_name="merchant-api",
    environment="production" if os.getenv("ENV") == "prod" else "development",
    api_key=os.getenv("FOAM_API_KEY"),
    auto_instrument=["flask", "sqlalchemy", "redis"],
)