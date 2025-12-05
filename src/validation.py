"""Validation module for YouTube URLs and time offsets."""

import re
from typing import Optional
from urllib.parse import urlparse, parse_qs


def extract_video_id(url: str) -> Optional[str]:
    """
    Extract the video ID from a YouTube URL.
    
    Supports various YouTube URL formats:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://www.youtube.com/embed/VIDEO_ID
    - https://www.youtube.com/v/VIDEO_ID
    
    Args:
        url: YouTube URL string
        
    Returns:
        Video ID if found, None otherwise
    """
    if not url or not isinstance(url, str):
        return None
    
    # Pattern for standard YouTube URLs with watch?v= parameter
    watch_pattern = r'(?:youtube\.com\/watch\?v=)([a-zA-Z0-9_-]{11})'
    match = re.search(watch_pattern, url)
    if match:
        return match.group(1)
    
    # Pattern for shortened youtu.be URLs
    short_pattern = r'(?:youtu\.be\/)([a-zA-Z0-9_-]{11})'
    match = re.search(short_pattern, url)
    if match:
        return match.group(1)
    
    # Pattern for embed URLs
    embed_pattern = r'(?:youtube\.com\/embed\/)([a-zA-Z0-9_-]{11})'
    match = re.search(embed_pattern, url)
    if match:
        return match.group(1)
    
    # Pattern for /v/ URLs
    v_pattern = r'(?:youtube\.com\/v\/)([a-zA-Z0-9_-]{11})'
    match = re.search(v_pattern, url)
    if match:
        return match.group(1)
    
    return None


def validate_youtube_url(url: str) -> bool:
    """
    Validate if a URL is a valid YouTube URL.
    
    Args:
        url: URL string to validate
        
    Returns:
        True if valid YouTube URL, False otherwise
    """
    if not url or not isinstance(url, str):
        return False
    
    # Check if we can extract a video ID
    video_id = extract_video_id(url)
    if not video_id:
        return False
    
    # Additional validation: check if URL contains youtube domain
    try:
        parsed = urlparse(url)
        valid_domains = ['youtube.com', 'www.youtube.com', 'youtu.be', 'm.youtube.com']
        if parsed.netloc not in valid_domains:
            return False
    except Exception:
        return False
    
    return True


def validate_time_offset(offset: int, video_duration: Optional[int] = None) -> bool:
    """
    Validate time offset values for video segments.
    
    Args:
        offset: Time offset in seconds
        video_duration: Optional video duration in seconds for upper bound validation
        
    Returns:
        True if valid offset, False otherwise
    """
    # Check if offset is an integer
    if not isinstance(offset, int):
        return False
    
    # Offset must be non-negative
    if offset < 0:
        return False
    
    # If video duration is provided, offset must not exceed it
    if video_duration is not None:
        if not isinstance(video_duration, int):
            return False
        if offset > video_duration:
            return False
    
    return True
