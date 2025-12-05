from fastapi import FastAPI, HTTPException
import uuid
import time
import sys
sys.path.append('/app')

from common.models import InferenceRequest, InferenceResponse, TaskResult, Task, TaskStatus
from common.redis_client import RedisClient
from common.config import settings

app = FastAPI(
    title="Mini MLaaS Demo",
    description="A demonstration ML as a Service with dynamic batching and admission control",
    version="1.0.0"
)

redis_client = RedisClient()


@app.on_event("startup")
async def startup_event():
    if not redis_client.ping():
        raise RuntimeError("Cannot connect to Redis. Please ensure Redis is running.")
    print("✓ Connected to Redis")
    print(f"✓ API server started on {settings.api_host}:{settings.api_port}")


@app.get("/")
async def root():
    return {
        "status": "healthy",
        "service": "Mini MLaaS Demo",
        "queue_size": redis_client.get_queue_size()
    }


@app.post("/infer", response_model=InferenceResponse)
async def create_inference_task(request: InferenceRequest):
    task_id = str(uuid.uuid4())
    deadline = time.time() + request.deadline_seconds
    
    if request.deadline_seconds > settings.max_deadline_seconds:
        raise HTTPException(
            status_code=400,
            detail=f"Deadline too far in future. Max allowed: {settings.max_deadline_seconds}s"
        )
    
    if request.deadline_seconds < 1:
        raise HTTPException(
            status_code=400,
            detail="Deadline must be at least 1 second"
        )
    
    task = Task(
        task_id=task_id,
        prompt=request.prompt,
        deadline=deadline,
        max_tokens=request.max_tokens,
        temperature=request.temperature
    )
    
    redis_client.add_task(task)
    
    redis_client.store_result(TaskResult(
        task_id=task_id,
        status=TaskStatus.PENDING,
        prompt=request.prompt,
        created_at=task.created_at
    ))
    
    return InferenceResponse(
        task_id=task_id,
        status=TaskStatus.PENDING,
        message=f"Task queued successfully. Deadline: {request.deadline_seconds}s"
    )


@app.get("/result/{task_id}", response_model=TaskResult)
async def get_task_result(task_id: str):
    result = redis_client.get_result(task_id)
    
    if not result:
        raise HTTPException(
            status_code=404,
            detail=f"Task {task_id} not found. It may have expired (results are kept for 1 hour)."
        )
    
    return result


@app.get("/stats")
async def get_stats():
    return {
        "queue_size": redis_client.get_queue_size(),
        "redis_connected": redis_client.ping(),
        "batch_size": settings.batch_size,
        "max_deadline_seconds": settings.max_deadline_seconds
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True
    )
