from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
import requests
from config.settings import ROUTER_URL
from utils.auth import create_token, verify_token

app = FastAPI(title="CoreMesh AI Gateway")

class InferRequest(BaseModel):
    model_name: str
    input_data: dict

class BatchInferRequest(BaseModel):
    requests: list[InferRequest]

def authenticate(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing or invalid token")
    token = authorization.split("Bearer ")[-1]
    try:
        return verify_token(token)
    except Exception as e:
        raise HTTPException(401, str(e))

@app.post("/auth/login")
def login(username: str, password: str):
    if username == "admin" and password == "admin":
        token = create_token({"sub": username})
        return {"access_token": token}
    raise HTTPException(401, "Invalid credentials")

@app.post("/infer")
def infer(req: InferRequest, user=Depends(authenticate)):
    if not req.model_name or not req.input_data:
        raise HTTPException(400, "Missing fields")
    resp = requests.post(f"{ROUTER_URL}/route", json=req.dict(), timeout=30)
    if resp.status_code != 200:
        raise HTTPException(resp.status_code, detail=resp.text)
    return resp.json()

@app.post("/batch_infer")
def batch_infer(req: BatchInferRequest, user=Depends(authenticate)):
    results = []
    for r in req.requests:
        resp = requests.post(f"{ROUTER_URL}/route", json=r.dict(), timeout=30)
        results.append(resp.json())
    return {"results": results}

@app.get("/health")
def health():
    return {"status": "ok"}