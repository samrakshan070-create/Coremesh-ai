import redis
import json
import time

# Connect to Docker Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)
QUEUE_KEY = "task_queue"

def process_task(task):
    # Simulate a model prediction
    task_id = task["task_id"]
    model_name = task.get("model_name", "unknown")
    input_data = task.get("payload", {})
    
    # Fake result
    result = {
        "class": "dog" if "resnet" in model_name else "cat",
        "confidence": 0.99,
        "model": model_name,
        "input_size": len(str(input_data))
    }
    return result

print("Standalone Worker started. Waiting for tasks from Docker queue...")
while True:
    result = r.blpop(QUEUE_KEY, timeout=5)
    if result is None:
        continue
    _, task_json = result
    task = json.loads(task_json)
    task_id = task["task_id"]
    
    print(f"Processing task {task_id}...")
    prediction = process_task(task)
    
    # Store result in Redis (same format as the original workers)
    r.set(f"result:{task_id}", json.dumps(prediction))
    r.set(f"status:{task_id}", "completed")
    print(f"Task {task_id} completed. Result: {prediction}")
    