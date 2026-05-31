import redis, json
from config.settings import REDIS_HOST, REDIS_PORT
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
QUEUE_KEY = "task_queue"
def push_task(task: dict): r.rpush(QUEUE_KEY, json.dumps(task))
def pop_task(timeout=5):
    result = r.blpop(QUEUE_KEY, timeout=timeout)
    return json.loads(result[1]) if result else None
def get_queue_length(): return r.llen(QUEUE_KEY)
