import time
import asyncio
from typing import List, Optional
import sys
sys.path.append('/app')

from llama_cpp import Llama
from common.models import Task, TaskResult, TaskStatus
from common.redis_client import RedisClient
from common.config import settings


class ModelWrapper:
    def __init__(self):
        self.model: Optional[Llama] = None
        self.model_loaded = False
    
    def load_model(self):
        print(f"Loading model from {settings.model_path}...")
        print(f"GPU layers: {settings.model_n_gpu_layers}")
        
        try:
            self.model = Llama(
                model_path=settings.model_path,
                n_ctx=settings.model_n_ctx,
                n_batch=settings.model_n_batch,
                n_gpu_layers=settings.model_n_gpu_layers,
                verbose=False
            )
            self.model_loaded = True
            print("✓ Model loaded successfully")
        except Exception as e:
            print(f"✗ Failed to load model: {e}")
            print("Note: Make sure you have downloaded a model to the models/ directory")
            raise
    
    def process_batch(self, tasks: List[Task]) -> List[TaskResult]:
        if not self.model_loaded:
            raise RuntimeError("Model not loaded")
        # llama cpp
        results = []
        batch_start = time.time()
        
        print(f"\n{'='*60}")
        print(f"Processing batch of {len(tasks)} tasks")
        print(f"{'='*60}")
        
        for i, task in enumerate(tasks):
            task_start = time.time()
            
            if task.is_expired():
                print(f"Task {i+1}/{len(tasks)}: {task.task_id[:8]}... EXPIRED")
                results.append(TaskResult(
                    task_id=task.task_id,
                    status=TaskStatus.REJECTED,
                    prompt=task.prompt,
                    error="Task deadline exceeded during processing",
                    created_at=task.created_at,
                    completed_at=time.time()
                ))
                continue
            
            try:
                print(f"Task {i+1}/{len(tasks)}: {task.task_id[:8]}...")
                print(f"  Prompt: {task.prompt[:50]}...")
                print(f"  Deadline: {task.time_until_deadline():.1f}s remaining")
                
                output = self.model(
                    task.prompt,
                    max_tokens=task.max_tokens,
                    temperature=task.temperature,
                    echo=False
                )
                
                generated_text = output['choices'][0]['text']
                task_end = time.time()
                processing_time = task_end - task_start
                
                print(f"  ✓ Completed in {processing_time:.2f}s")
                print(f"  Output: {generated_text[:80]}...")
                
                results.append(TaskResult(
                    task_id=task.task_id,
                    status=TaskStatus.COMPLETED,
                    prompt=task.prompt,
                    result=generated_text,
                    created_at=task.created_at,
                    completed_at=task_end,
                    processing_time=processing_time
                ))
                
            except Exception as e:
                print(f"  ✗ Failed: {str(e)}")
                results.append(TaskResult(
                    task_id=task.task_id,
                    status=TaskStatus.FAILED,
                    prompt=task.prompt,
                    error=str(e),
                    created_at=task.created_at,
                    completed_at=time.time()
                ))
        
        batch_end = time.time()
        batch_time = batch_end - batch_start
        print(f"\nBatch completed in {batch_time:.2f}s (avg {batch_time/len(tasks):.2f}s per task)")
        print(f"{'='*60}\n")
        
        return results


class Worker:
    def __init__(self):
        self.redis_client = RedisClient()
        self.model = ModelWrapper()
        self.running = False
    
    async def start(self):
        print("Starting MLaaS Worker...")
        print(f"Batch size: {settings.batch_size}")
        print(f"Poll interval: {settings.worker_poll_interval}s")
        
        if not self.redis_client.ping():
            raise RuntimeError("Cannot connect to Redis. Please ensure Redis is running.")
        print("✓ Connected to Redis")
        
        self.model.load_model()
        
        self.running = True
        print("\n✓ Worker ready. Waiting for tasks...\n")
        
        try:
            while self.running:
                await self.process_batch()
                await asyncio.sleep(settings.worker_poll_interval)
        except KeyboardInterrupt:
            print("\nShutting down worker...")
            self.running = False
    
    async def process_batch(self):
        tasks = self.redis_client.get_tasks_batch(settings.batch_size)
        
        if not tasks:
            return
        
        results = self.model.process_batch(tasks)
        
        for result in results:
            self.redis_client.store_result(result)


async def main():
    worker = Worker()
    await worker.start()


if __name__ == "__main__":
    asyncio.run(main())
