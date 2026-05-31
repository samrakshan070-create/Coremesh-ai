import json, time, redis
from config.settings import REDIS_HOST, REDIS_PORT, MODEL_PATH
from storage.cache import get_cached_result, set_cache
from models.mobilenet import MobileNetModel

# ----- inline pop_task -----
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
QUEUE_KEY = "task_queue"

def pop_task(timeout: int = 5):
    result = r.blpop(QUEUE_KEY, timeout=timeout)
    if result:
        return json.loads(result[1])
    return None
# ---------------------------

model = MobileNetModel(f"{MODEL_PATH}/mobilenet.pth")

print("Edge Node started, awaiting tasks...")
while True:
    task = pop_task(timeout=10)
    if task is None:
        continue
    task_id = task["task_id"]
    model_name = task.get("model_name", "mobilenet")
    input_data = task["payload"]

    cached = get_cached_result(model_name, input_data)
    if cached:
        r.set(f"result:{task_id}", json.dumps(cached))
        r.set(f"status:{task_id}", "completed")
        continue

    try:
        result = model.run_fast(input_data)
        set_cache(model_name, input_data, result)
        r.set(f"result:{task_id}", json.dumps(result))
        r.set(f"status:{task_id}", "completed")
    except Exception as e:
        r.set(f"status:{task_id}", f"failed: {str(e)}")