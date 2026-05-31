from fastapi import FastAPI, HTTPException
from router.load_balancer import analyze_request, select_node
from task_utils import push_task
from orchestrator.task_manager import create_task

app = FastAPI(title="CoreMesh Router")

@app.post("/route")
def route(req: dict):
    try:
        meta = analyze_request(req)
        node = select_node(meta)
        task = create_task(req, node)
        push_task(task)
        return {"task_id": task["task_id"], "node": node, "status": "queued"}
    except Exception as e:
        raise HTTPException(500, str(e))

