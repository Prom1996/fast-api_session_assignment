# app/tests/api/api_v1/test_sessions.py
import pytest
from fastapi.testclient import TestClient

from app.api.api_v1.endpoints import sessions
from app.main import app

class TestSessionAPI:
    """Test Session API endpoints"""
    
    def test_create_session_success(self, client: TestClient):
        """Test successful session creation"""
        response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["session_user"] == "test_user"
        assert "session_id" in data
        assert "created_at" in data
        assert data["session_id"] == 1

    def test_get_all_sessions(self, client: TestClient):
        """Test getting all sessions"""
        # Create multiple sessions
        client.post("/api/v1/sessions", json={"session_user": "user1"})
        client.post("/api/v1/sessions", json={"session_user": "user2"})

        response = client.get("/api/v1/sessions")

        assert response.status_code == 200
        data = response.json()
        print(data)
        assert len(data) == 2
        assert data[0]["session_user"] == "user1"
        assert data[1]["session_user"] == "user2"

    def test_get_sessions_with_pagination(self, client: TestClient):
        """Test pagination for sessions"""
        # Create 5 sessions
        for i in range(5):
            client.post("/api/v1/sessions", json={"session_user": f"user{i}"})

        # Test pagination
        response = client.get("/api/v1/sessions?skip=2&limit=2")

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["session_user"] == "user2"
        assert data[1]["session_user"] == "user3"

    def test_create_session_validation_empty_username(self, client: TestClient):
        """Test session creation with empty username"""
        response = client.post(
            "/api/v1/sessions",
            json={"session_user": "   "}
        )
        
        assert response.status_code == 422
        assert "Session user cannot be empty" in str(response.json())
    
    def test_create_session_validation_missing_username(self, client: TestClient):
        """Test session creation with missing username"""
        response = client.post(
            "/api/v1/sessions",
            json={}
        )
        
        assert response.status_code == 422
        assert "Field required" in str(response.json())
    
    def test_create_session_username_normalization(self, client: TestClient):
        """Test username normalization"""
        response = client.post(
            "/api/v1/sessions",
            json={"session_user": "  TEST_USER  "}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["session_user"] == "test_user"
    
    def test_get_session_success(self, client: TestClient):
        """Test successful session retrieval"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Get the session
        response = client.get(f"/api/v1/sessions/{session_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["session_id"] == session_id
        assert data["session_user"] == "test_user"
    
    def test_get_session_not_found(self, client: TestClient):
        """Test getting non-existent session"""
        response = client.get("/api/v1/sessions/999")
        
        assert response.status_code == 404
        assert "Session not found" in response.json()["detail"]

class TestChatMessageAPI:
    """Test Chat Message API endpoints"""
    
    def test_add_message_success(self, client: TestClient):
        """Test successful message addition"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        print(create_response.json())
        session_id = create_response.json()["session_id"]
        print(session_id)
        # Add a message
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": "Hello, world!"}
        )

        print(response.json())
        
        assert response.status_code == 201
        data = response.json()
        assert data[0]["role"] == "user"
        assert data[0]["content"] == "Hello, world!"
    
    def test_add_message_invalid_role(self, client: TestClient):
        """Test adding message with invalid role"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with invalid role
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "admin", "content": "Hello"}
        )
        
        assert response.status_code == 422
        assert "Input should be 'user' or 'assistant'" in str(response.json())
    
    def test_add_message_empty_content(self, client: TestClient):
        """Test adding message with empty content"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with empty content
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": ""}
        )
        
        assert response.status_code == 422
        assert "String should have at least 1 character" in str(response.json())
    
    def test_add_message_whitespace_content(self, client: TestClient):
        """Test adding message with whitespace-only content"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with whitespace content
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": "   "}
        )
        
        assert response.status_code == 422
        assert "Message content cannot be empty" in str(response.json())
    
    def test_add_message_content_too_long(self, client: TestClient):
        """Test adding message with content too long"""
        # Create a session first
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with content too long
        long_content = "x" * 1001
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": long_content}
        )
        
        assert response.status_code == 422
        assert "String should have at most 1000 characters" in str(response.json())
    
    def test_add_message_session_not_found(self, client: TestClient):
        """Test adding message to non-existent session"""
        response = client.post(
            "/api/v1/sessions/999/messages",
            json={"role": "user", "content": "Hello"}
        )
        
        assert response.status_code == 404
        assert "Session not found" in response.json()["detail"]
    
    def test_get_messages_success(self, client: TestClient):
        """Test successful message retrieval"""
        # Create a session
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add multiple messages
        client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": "Hello"}
        )
        client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "assistant", "content": "Hi there!"}
        )
        
        # Get messages
        response = client.get(f"/api/v1/sessions/{session_id}/messages")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]["role"] == "user"
        assert data[0]["content"] == "Hello"
        assert data[1]["role"] == "assistant"
        assert data[1]["content"] == "Hi there!"
    
    def test_get_messages_session_not_found(self, client: TestClient):
        """Test getting messages from non-existent session"""
        response = client.get("/api/v1/sessions/999/messages")
        
        assert response.status_code == 404
        assert "Session not found" in response.json()["detail"]
    
    def test_get_messages_empty_session(self, client: TestClient):
        """Test getting messages from empty session"""
        # Create a session
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Get messages from empty session
        response = client.get(f"/api/v1/sessions/{session_id}/messages")
        
        assert response.status_code == 200
        data = response.json()
        assert data == []
    
    def test_content_normalization(self, client: TestClient):
        """Test content normalization in messages"""
        # Create a session
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with whitespace
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": "  Hello, world!  "}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data[0]["content"] == "Hello, world!"

class TestEdgeCases:
    """Test edge cases and error scenarios"""
    
    def test_concurrent_session_creation(self, client: TestClient):
        """Test concurrent session creation"""
        # This tests that session IDs are unique even with rapid creation
        responses = []
        for i in range(5):
            response = client.post(
                "/api/v1/sessions",
                json={"session_user": f"user{i}"}
            )
            responses.append(response)
        
        # All should succeed
        for response in responses:
            assert response.status_code == 200
        
        # Session IDs should be unique
        session_ids = [r.json()["session_id"] for r in responses]
        assert len(set(session_ids)) == 5
    
    def test_large_message_content(self, client: TestClient):
        """Test message with maximum allowed content length"""
        # Create a session
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with maximum content length
        max_content = "x" * 1000
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": max_content}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data[0]["content"] == max_content
    
    def test_special_characters_in_content(self, client: TestClient):
        """Test message with special characters"""
        # Create a session
        create_response = client.post(
            "/api/v1/sessions",
            json={"session_user": "test_user"}
        )
        session_id = create_response.json()["session_id"]
        
        # Add message with special characters
        special_content = "Hello! @#$%^&*()_+-=[]{}|;':\",./<>?`~"
        response = client.post(
            f"/api/v1/sessions/{session_id}/messages",
            json={"role": "user", "content": special_content}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data[0]["content"] == special_content