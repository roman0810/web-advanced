from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    redis_host: str = os.getenv("REDIS_HOST", "redis")
    redis_port: int = int(os.getenv("REDIS_PORT", "6379"))
    redis_db: int = int(os.getenv("REDIS_DB", "0"))

    task_queue_key: str = "mlaas:tasks"
    result_prefix: str = "mlaas:result:"

    batch_size: int = int(os.getenv("BATCH_SIZE", "4"))
    worker_poll_interval: float = float(os.getenv("WORKER_POLL_INTERVAL", "0.1"))
    max_deadline_seconds: int = int(os.getenv("MAX_DEADLINE_SECONDS", "300"))


    model_path: str = os.getenv("MODEL_PATH", "/app/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf")
    model_n_ctx: int = int(os.getenv("MODEL_N_CTX", "512"))
    model_n_batch: int = int(os.getenv("MODEL_N_BATCH", "512"))
    model_n_gpu_layers: int = int(os.getenv("MODEL_N_GPU_LAYERS", "-1"))

    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    
    class Config:
        env_file = ".env"


settings = Settings()
