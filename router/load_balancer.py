def analyze_request(req: dict):
    data = req.get("input_data", {})
    size = len(str(data))
    complexity = "low"
    if "high_quality" in req.get("model_name", "").lower():
        complexity = "high"
    elif size > 1000:
        complexity = "medium"
    latency = "real_time" if req.get("model_name", "").startswith("edge_") else "normal"
    return {"size": size, "complexity": complexity, "latency_requirement": latency}

def select_node(meta: dict):
    if meta["latency_requirement"] == "real_time":
        return "edge_node"
    if meta["complexity"] == "high":
        return "gpu_worker"
    return "cpu_worker"