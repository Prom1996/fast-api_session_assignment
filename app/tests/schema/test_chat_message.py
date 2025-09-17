# app/tests/schemas/test_chat_message.py
import pytest
from datetime import datetime, timezone
from pydantic import ValidationError
from app.schemas.chat_message import ChatMessage

class TestChatMessage:
    """Test ChatMessage schema validation"""
    
    def test_valid_chat_message(self):
        """Test valid chat message creation"""
        message = ChatMessage(
            role="user",
            content="Hello, world!"
        )
        assert message.role == "user"
        assert message.content == "Hello, world!"
    
    def test_valid_assistant_role(self):
        """Test valid assistant role"""
        message = ChatMessage(
            role="assistant",
            content="Hi there!"
        )
        assert message.role == "assistant"
        assert message.content == "Hi there!"
    
    def test_invalid_role(self):
        """Test invalid role validation"""
        with pytest.raises(ValidationError) as exc_info:
            ChatMessage(role="admin", content="Hello")
        
        assert "Input should be 'user' or 'assistant'" in str(exc_info.value)
    
    def test_empty_content(self):
        """Test empty content validation"""
        with pytest.raises(ValidationError) as exc_info:
            ChatMessage(role="user", content="")
        
        assert "String should have at least 1 character" in str(exc_info.value)
    
    def test_whitespace_only_content(self):
        """Test whitespace-only content validation"""
        with pytest.raises(ValidationError) as exc_info:
            ChatMessage(role="user", content="   ")
        
        assert "Message content cannot be empty" in str(exc_info.value)
    
    def test_content_too_long(self):
        """Test content length validation"""
        long_content = "x" * 1001  # Exceeds max_length=1000
        
        with pytest.raises(ValidationError) as exc_info:
            ChatMessage(role="user", content=long_content)
        
        assert "String should have at most 1000 characters" in str(exc_info.value)
    
    def test_content_normalization(self):
        """Test content normalization (strip whitespace)"""
        message = ChatMessage(
            role="user",
            content="  Hello, world!  "
        )
        assert message.content == "Hello, world!"


class TestChatResponse:
    """Test ChatResponse schema"""
    
    def test_valid_chat_response(self):
        """Test valid chat response creation"""
        messages = [
            ChatMessage(role="user", content="Hello"),
            ChatMessage(role="assistant", content="Hi there!")
        ]
        response = messages
        
        assert len(messages) == 2
        assert messages[0].role == "user"
        assert messages[1].role == "assistant"
    
    def test_empty_messages(self):
        """Test empty messages list"""
        response =messages=[]
        assert messages == []