from typing import Optional
from datetime import datetime
from pydantic import ConfigDict, BaseModel,Field, field_validator


# Shared properties
class SessionBase(BaseModel):

    session_user: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=255,
        description="The user of the session"
    )

    @field_validator("session_user")
    @classmethod
    def validate_session_user(cls, v):
        if v is not None:
            if not v.strip():
                raise ValueError("Session user cannot be empty")
            return v.strip().lower()
        return v

# Properties to receive on item creation
class SessionCreate(SessionBase):
    session_user: str

# Properties to receive on item update
class SessionUpdate(SessionBase):
    pass


# Properties shared by models stored in DB
class SessionInDBBase(SessionBase):
    session_id: int
    session_user: str
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)


# Properties to return to client
class Session(SessionInDBBase):
    pass


# Properties properties stored in DB
class SessionInDB(SessionInDBBase):
    pass
