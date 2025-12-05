"""Configuration module for loading API credentials and settings."""

import os
from typing import Optional, Dict, Any
from pathlib import Path
from dotenv import load_dotenv


def load_config() -> Dict[str, Any]:
    """
    Load configuration from environment variables and config files.
    
    Loads from .env file if present, then reads environment variables.
    
    Returns:
        Dictionary containing configuration values
    """
    # Load .env file if it exists
    env_path = Path('.env')
    if env_path.exists():
        load_dotenv(env_path)
    
    config = {
        'api_key': os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY'),
        'model_id': os.getenv('GEMINI_MODEL_ID', 'gemini-2.0-flash-exp'),
        'log_level': os.getenv('LOG_LEVEL', 'INFO'),
    }
    
    return config


def get_api_key() -> Optional[str]:
    """
    Retrieve the Gemini API key from configuration.
    
    Checks environment variables in the following order:
    1. GEMINI_API_KEY
    2. GOOGLE_API_KEY
    
    Returns:
        API key string if found, None otherwise
        
    Raises:
        ValueError: If API key is not found in any configuration source
    """
    # Try GEMINI_API_KEY first
    api_key = os.getenv('GEMINI_API_KEY')
    if api_key:
        return api_key
    
    # Try GOOGLE_API_KEY as fallback
    api_key = os.getenv('GOOGLE_API_KEY')
    if api_key:
        return api_key
    
    # Load from .env file if not in environment
    env_path = Path('.env')
    if env_path.exists():
        load_dotenv(env_path)
        api_key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
        if api_key:
            return api_key
    
    raise ValueError(
        "API key not found. Please set GEMINI_API_KEY or GOOGLE_API_KEY "
        "environment variable, or create a .env file with the API key."
    )


def get_model_id() -> str:
    """
    Get the Gemini model ID from configuration.
    
    Returns:
        Model ID string (defaults to 'gemini-2.0-flash-exp')
    """
    # Load from environment or .env file
    env_path = Path('.env')
    if env_path.exists():
        load_dotenv(env_path)
    
    model_id = os.getenv('GEMINI_MODEL_ID', 'gemini-2.0-flash-exp')
    return model_id
