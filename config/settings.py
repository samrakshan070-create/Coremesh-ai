import os

API_PORT = int(os.getenv("API_PORT", 8000))
ROUTER_URL = os.getenv("ROUTER_URL", "http://router:8001")
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
MODEL_PATH = os.getenv("MODEL_PATH", "./models/")
MAX_WORKERS = int(os.getenv("MAX_WORKERS", 10))
EDGE_ENABLED = os.getenv("EDGE_ENABLED", "True").lower() == "true"
JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-key")