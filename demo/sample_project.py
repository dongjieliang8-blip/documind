"""Sample Python project for DocuMind demonstration."""
import json
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class UserConfig:
    """User configuration settings."""
    username: str = ""
    email: str = ""
    preferences: dict = field(default_factory=dict)
    api_keys: List[str] = field(default_factory=list)


@dataclass
class DatabaseConfig:
    """Database connection configuration."""
    host: str = "localhost"
    port: int = 5432
    name: str = ""
    pool_size: int = 10
    timeout: int = 30


class APIClient:
    """Base API client with authentication and retry logic."""

    def __init__(self, base_url: str, api_key: str, timeout: int = 30):
        self.base_url = base_url
        self.api_key = api_key
        self.timeout = timeout
        self._session = None

    async def get(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Send GET request to API endpoint.

        Args:
            endpoint: API endpoint path
            params: Optional query parameters

        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}/{endpoint}"
        # Implementation would use httpx here
        return {"status": "ok", "data": {}}

    async def post(self, endpoint: str, data: dict) -> dict:
        """Send POST request to API endpoint.

        Args:
            endpoint: API endpoint path
            data: Request body data

        Returns:
            JSON response as dictionary
        """
        url = f"{self.base_url}/{endpoint}"
        return {"status": "ok", "data": {}}


class UserService:
    """User management service handling CRUD operations."""

    def __init__(self, db_config: DatabaseConfig, api_client: APIClient):
        self.db_config = db_config
        self.api_client = api_client

    async def create_user(self, username: str, email: str) -> dict:
        """Create a new user account.

        Args:
            username: Unique username
            email: User email address

        Returns:
            Created user data
        """
        return await self.api_client.post("users", {"username": username, "email": email})

    async def get_user(self, user_id: int) -> Optional[dict]:
        """Retrieve user by ID.

        Args:
            user_id: User identifier

        Returns:
            User data or None if not found
        """
        return await self.api_client.get(f"users/{user_id}")

    async def update_user(self, user_id: int, data: dict) -> dict:
        """Update user information.

        Args:
            user_id: User identifier
            data: Fields to update

        Returns:
            Updated user data
        """
        return await self.api_client.post(f"users/{user_id}/update", data)


class DocumentProcessor:
    """Process and transform documents."""

    def __init__(self, storage_path: str):
        self.storage_path = Path(storage_path)

    def read(self, filename: str) -> str:
        """Read document content.

        Args:
            filename: Document filename

        Returns:
            Document content as string
        """
        return (self.storage_path / filename).read_text(encoding="utf-8")

    def write(self, filename: str, content: str) -> None:
        """Write document content.

        Args:
            filename: Document filename
            content: Content to write
        """
        (self.storage_path / filename).write_text(content, encoding="utf-8")

    def list_documents(self) -> List[str]:
        """List all documents in storage.

        Returns:
            List of document filenames
        """
        return [f.name for f in self.storage_path.iterdir() if f.is_file()]
