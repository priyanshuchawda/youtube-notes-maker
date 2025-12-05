"""Gemini API client for video analysis and content generation."""

import logging
from typing import Optional
from dataclasses import dataclass
from google import genai
from google.genai import types
from .exceptions import APIError

logger = logging.getLogger(__name__)


@dataclass
class VideoMetadata:
    """Metadata for video segment analysis."""
    start_offset: Optional[str] = None  # Format: "1250s"
    end_offset: Optional[str] = None    # Format: "1570s"


class GeminiClient:
    """Client for interacting with the Gemini API."""
    
    def __init__(self, api_key: str, model_id: str = "gemini-2.0-flash-exp"):
        """
        Initialize the Gemini API client.
        
        Args:
            api_key: Gemini API key for authentication
            model_id: Model identifier to use (default: gemini-2.0-flash-exp)
            
        Raises:
            APIError: If client initialization fails
        """
        try:
            self.api_key = api_key
            self.model_id = model_id
            self.client = genai.Client(api_key=api_key)
            logger.info(f"Gemini client initialized with model: {model_id}")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini client: {str(e)}")
            raise APIError(f"Failed to initialize Gemini client: {str(e)}")
    
    def validate_connection(self) -> bool:
        """
        Test API connectivity by making a simple request.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            # Make a simple test request
            response = self.client.models.generate_content(
                model=self.model_id,
                contents="Hello"
            )
            logger.info("API connection validated successfully")
            return response is not None
        except Exception as e:
            logger.warning(f"API connection validation failed: {str(e)}")
            return False
    
    def generate_content(
        self,
        prompt: str,
        video_url: str,
        video_metadata: Optional[VideoMetadata] = None
    ) -> str:
        """
        Generate content based on a prompt and video URL.
        
        Args:
            prompt: Text prompt for the model
            video_url: YouTube video URL
            video_metadata: Optional metadata for video segment analysis
            
        Returns:
            Generated text response
            
        Raises:
            APIError: If API call fails
        """
        try:
            # Build the content parts
            parts = []
            
            # Add video with optional metadata
            if video_metadata and (video_metadata.start_offset or video_metadata.end_offset):
                # Create video part with metadata for segment analysis
                video_part = types.Part(
                    file_data=types.FileData(file_uri=video_url),
                    video_metadata=types.VideoMetadata(
                        start_offset=video_metadata.start_offset,
                        end_offset=video_metadata.end_offset
                    )
                )
                parts.append(video_part)
            else:
                # Add video without metadata
                parts.append(
                    types.Part(file_data=types.FileData(file_uri=video_url))
                )
            
            # Add text prompt
            parts.append(types.Part(text=prompt))
            
            # Make the API call
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=types.Content(parts=parts)
            )
            
            # Extract and return the text
            if response and response.text:
                return response.text
            else:
                raise APIError("Empty response from API")
                
        except APIError:
            raise
        except Exception as e:
            # Handle rate limiting
            if "rate limit" in str(e).lower() or "quota" in str(e).lower():
                logger.error(f"Rate limit exceeded: {str(e)}")
                raise APIError(f"Rate limit exceeded: {str(e)}")
            # Handle authentication errors
            elif "auth" in str(e).lower() or "credential" in str(e).lower():
                logger.error(f"Authentication failed: {str(e)}")
                raise APIError(f"Authentication failed: {str(e)}")
            # Handle network errors
            elif "network" in str(e).lower() or "connection" in str(e).lower():
                logger.error(f"Network error: {str(e)}")
                raise APIError(f"Network error: {str(e)}")
            # Generic error
            else:
                logger.error(f"API request failed: {str(e)}")
                raise APIError(f"API request failed: {str(e)}")
