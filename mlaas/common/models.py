from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
import time


class TaskStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    REJECTED = "rejected"


class InferenceRequest(BaseModel):
    prompt: str = Field(..., description="The prompt to send to the model")
    deadline_seconds: Optional[int] = Field(
        default=60,
        description="Deadline in seconds from now. Task will be rejected if it can't be processed in time"
    )
    max_tokens: int = Field(default=100, description="Maximum tokens to generate")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="Sampling temperature")


class InferenceResponse(BaseModel):
    task_id: str
    status: TaskStatus
    message: str


class TaskResult(BaseModel):
    task_id: str
    status: TaskStatus
    prompt: Optional[str] = None
    result: Optional[str] = None
    error: Optional[str] = None
    created_at: float
    completed_at: Optional[float] = None
    processing_time: Optional[float] = None


class Task(BaseModel):
    task_id: str
    prompt: str
    deadline: float
    max_tokens: int
    temperature: float
    created_at: float = Field(default_factory=time.time)
    
    def is_expired(self) -> bool:
        return time.time() > self.deadline
    
    def time_until_deadline(self) -> float:
        return max(0, self.deadline - time.time())
