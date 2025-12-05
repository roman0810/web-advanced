import redis
import time
from typing import List, Optional
from common.models import Task, TaskResult, TaskStatus
from common.config import settings


class RedisClient:
    def __init__(self):
        self.client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=settings.redis_db,
            decode_responses=True
        )
    
    def add_task(self, task: Task) -> None:
        self.client.rpush(settings.task_queue_key, task.model_dump_json())
    
    def get_tasks_batch(self, batch_size: int) -> List[Task]:
        tasks = []
        
        for _ in range(batch_size * 2):
            raw_task = self.client.lpop(settings.task_queue_key)
            if not raw_task:
                break
            
            task = Task.model_validate_json(raw_task)
            
            if task.is_expired():
                self.store_result(TaskResult(
                    task_id=task.task_id,
                    status=TaskStatus.REJECTED,
                    prompt=task.prompt,
                    error="Task deadline exceeded before processing",
                    created_at=task.created_at,
                    completed_at=time.time()
                ))
                continue
            
            tasks.append(task)
            
            if len(tasks) >= batch_size:
                break
        
        return tasks
    
    def store_result(self, result: TaskResult) -> None:
        key = f"{settings.result_prefix}{result.task_id}"
        self.client.setex(key, 3600, result.model_dump_json())
    
    def get_result(self, task_id: str) -> Optional[TaskResult]:
        key = f"{settings.result_prefix}{task_id}"
        result_json = self.client.get(key)
        
        if result_json:
            return TaskResult.model_validate_json(result_json)
        return None
    
    def get_queue_size(self) -> int:
        return self.client.llen(settings.task_queue_key)
    
    def ping(self) -> bool:
        try:
            return self.client.ping()
        except:
            return False
