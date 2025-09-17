from pyexpat.errors import messages
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, UTC, timezone
from app import crud, models, schemas
from app.api import deps

router = APIRouter()

session_store = {}
chat_store = {}

@router.post("/", response_model=schemas.Session)
def create_item(session_in: schemas.SessionCreate) -> Any:
    """
    Create new a new Session.
    """
    session_id = len(session_store) + 1
    created_at = datetime.now(timezone.utc)
    
    session_date = {
        "session_id": session_id,
        "session_user": session_in.session_user,
        "created_at": created_at
    }
    session_store[session_id] = session_date
    chat_store[session_id] = []
    return session_store[session_id]

@router.get("/", response_model=List[schemas.Session])
def read_sessions(skip: int = 0, limit: int = 100) -> Any:
    """Retrieve all sessions."""
    sessions = list(session_store.values())[skip:skip + limit]
    return sessions

@router.get("/{session_id}", response_model=schemas.Session,status_code=200)
def read_session(
    session_id: int
) -> Any:
    """
    get Session by ID.
    """
    if session_id not in session_store:
        raise HTTPException(status_code=404, detail="Session not found")
    return session_store[session_id]



@router.post("/{session_id}/messages", response_model=List[schemas.ChatMessage],status_code=status.HTTP_201_CREATED)
def create_message(session_id: int, message: schemas.ChatMessage) -> Any:
    """
    Create a new message.
    """
    if session_id not in session_store:
        raise HTTPException(status_code=404, detail="Session not found")
    chat_store[session_id].append(message.model_dump())
    print(chat_store)
    return chat_store[session_id]

@router.get("/{session_id}/messages", response_model=List[schemas.ChatMessage],status_code=status.HTTP_200_OK)
def get_messages(session_id: int) -> Any:
    """Get all messages from a session."""
    if session_id not in session_store:
        raise HTTPException(status_code=404, detail="Session not found")
    
    msgs = [schemas.ChatMessage(**msg) for msg in chat_store[session_id]]
    return msgs
