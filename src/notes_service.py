"""Notes service for generating various types of notes from YouTube videos."""

from .gemini_client import GeminiClient, VideoMetadata


class NotesService:
    """Service for orchestrating note generation from YouTube videos."""
    
    def __init__(self, api_client: GeminiClient):
        """
        Initialize the notes service.
        
        Args:
            api_client: Initialized GeminiClient instance
        """
        self.api_client = api_client
    
    def generate_summary(self, video_url: str) -> str:
        """
        Generate a general summary of a YouTube video.
        
        Args:
            video_url: YouTube video URL
            
        Returns:
            Summary text
            
        Raises:
            APIError: If API request fails
        """
        prompt = (
            "Please provide a comprehensive summary of this video. "
            "Include the main points, key highlights, and important takeaways. "
            "Make the summary clear and well-organized."
        )
        
        return self.api_client.generate_content(prompt, video_url)
    
    def extract_keywords(self, video_url: str, keyword: str) -> str:
        """
        Extract specific keywords with timestamps from a video.
        
        Args:
            video_url: YouTube video URL
            keyword: Keyword to search for in the video
            
        Returns:
            Text containing keyword occurrences with timestamps and context
            
        Raises:
            APIError: If API request fails
        """
        prompt = (
            f"Find all instances where '{keyword}' is mentioned in this video. "
            f"For each occurrence, provide:\n"
            f"1. The timestamp (in MM:SS format)\n"
            f"2. The context around the mention (what was being discussed)\n"
            f"3. A brief explanation of how the keyword relates to the topic\n\n"
            f"If the keyword is not found, please state that clearly."
        )
        
        return self.api_client.generate_content(prompt, video_url)
    
    def generate_structured_notes(self, video_url: str) -> str:
        """
        Generate structured analysis notes following a specific template.
        
        Args:
            video_url: YouTube video URL
            
        Returns:
            Structured notes containing thesis, topics, call to action, and summary
            
        Raises:
            APIError: If API request fails
        """
        prompt = (
            "Analyze this video and provide structured notes in the following format:\n\n"
            "## Main Thesis\n"
            "[What is the central claim or main argument of the video?]\n\n"
            "## Key Topics\n"
            "[List the main topics discussed, with specific examples for each]\n\n"
            "## Call to Action\n"
            "[What action does the video encourage viewers to take, if any?]\n\n"
            "## Summary\n"
            "[Provide a concise overall summary of the video]\n\n"
            "Use the video's title, chapter timestamps, and description to enhance your analysis."
        )
        
        return self.api_client.generate_content(prompt, video_url)
    
    def analyze_segment(
        self,
        video_url: str,
        start_offset: int,
        end_offset: int
    ) -> str:
        """
        Analyze only a specific segment of a video.
        
        Args:
            video_url: YouTube video URL
            start_offset: Start time in seconds
            end_offset: End time in seconds
            
        Returns:
            Analysis of the specified video segment
            
        Raises:
            APIError: If API request fails
        """
        # Convert offsets to the required format (e.g., "1250s")
        metadata = VideoMetadata(
            start_offset=f"{start_offset}s",
            end_offset=f"{end_offset}s"
        )
        
        prompt = (
            f"Analyze this video segment (from {start_offset}s to {end_offset}s). "
            f"Provide a detailed summary of what happens in this specific portion, "
            f"including key points, important moments, and main takeaways."
        )
        
        return self.api_client.generate_content(prompt, video_url, metadata)
    
    def answer_question(self, video_url: str, question: str) -> str:
        """
        Answer a specific question about video content.
        
        Args:
            video_url: YouTube video URL
            question: Question to answer based on video content
            
        Returns:
            Answer to the question based on video content
            
        Raises:
            APIError: If API request fails
        """
        prompt = (
            f"Based on the content of this video, please answer the following question:\n\n"
            f"{question}\n\n"
            f"Provide a detailed answer with references to relevant parts of the video. "
            f"If the question cannot be answered based on the video content, "
            f"please state that clearly and explain why."
        )
        
        return self.api_client.generate_content(prompt, video_url)
