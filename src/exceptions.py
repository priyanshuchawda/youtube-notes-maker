"""Custom exception classes for YouTube Notes Maker."""


class NotesError(Exception):
    """Base exception for YouTube Notes Maker."""
    pass


class ValidationError(NotesError):
    """Raised when input validation fails."""
    pass


class APIError(NotesError):
    """Raised when API communication fails."""
    pass


class FileError(NotesError):
    """Raised when file operations fail."""
    pass
