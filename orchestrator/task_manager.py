from utils.helpers import generate_id
from datetime import datetime
import redis
from config.settings import REDIS_HOST, REDIS_PORT

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

def create_task(request: dict, node: str):
    task = {
        "task_id": generate_id(),
        "payload": request.get("input_data"),
        "model_name": request.get("model_name"),
        "target_node": node,
        "status": "pending",
        "created_at": datetime.utcnow().isoformat()
    }
    return task

def get_task_status(task_id: str):
    status = r.get(f"status:{task_id}")
    if status:
        return status
    return "unknown"
