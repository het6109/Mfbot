"""
Application-specific exceptions.
"""


class AgentError(Exception):
    """Base exception for the AI agent."""


class DatabaseError(AgentError):
    """Raised for database related errors."""


class RepositoryError(AgentError):
    """Raised inside repositories."""


class ServiceError(AgentError):
    """Raised inside services."""


class ToolError(AgentError):
    """Raised inside AI tools."""