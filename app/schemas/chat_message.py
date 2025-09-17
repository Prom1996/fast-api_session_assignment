# app/schemas/chat.py
from typing import Optional,List,Literal
from datetime import datetime
from pydantic import BaseModel, Field, field_validator

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"] = Field(description="Role of the message sender")
    content: str = Field(min_length=1, max_length=1000,description="Content of the message")

    @field_validator("content")
    @classmethod
    def validate_content(cls, v):
        if not v.strip():
            raise ValueError("Message content cannot be empty")
        return v.strip()
