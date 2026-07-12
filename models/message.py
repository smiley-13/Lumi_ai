from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Literal, Any
import uuid

def get_utc_now() -> datetime:
    """Returns the current UTC datetime."""
    return datetime.now(timezone.utc)

class Message(BaseModel):
    """
    Represents a single chat message in the conversation.
    
    Attributes:
        id (str): Unique identifier for the message.
        role (Literal["user", "assistant", "system"]): The role of the message sender.
        content (Any): The text content or structured AIResponse object.
        timestamp (datetime): When the message was created.
    """
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    role: Literal["user", "assistant", "system"]
    content: Any
    timestamp: datetime = Field(default_factory=get_utc_now)
