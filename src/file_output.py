"""File output module for saving notes to files."""

import logging
from pathlib import Path
from .exceptions import FileError

logger = logging.getLogger(__name__)


def format_as_markdown(content: str) -> str:
    """
    Format content as markdown.
    
    Args:
        content: Text content to format
        
    Returns:
        Markdown-formatted content
    """
    # If content already looks like markdown, return as-is
    if any(marker in content for marker in ['##', '**', '- ', '1. ', '```']):
        return content
    
    # Otherwise, add basic markdown formatting
    lines = content.split('\n')
    formatted_lines = []
    
    for line in lines:
        stripped = line.strip()
        if stripped:
            # Add markdown formatting for headers (lines ending with :)
            if stripped.endswith(':') and len(stripped) < 100:
                formatted_lines.append(f"## {stripped[:-1]}\n")
            else:
                formatted_lines.append(f"{line}\n")
        else:
            formatted_lines.append("\n")
    
    return ''.join(formatted_lines)


def format_as_text(content: str) -> str:
    """
    Format content as plain text.
    
    Args:
        content: Text content to format
        
    Returns:
        Plain text formatted content
    """
    # Remove markdown formatting if present
    text = content
    
    # Remove markdown headers
    text = text.replace('###', '').replace('##', '').replace('#', '')
    
    # Remove markdown bold
    text = text.replace('**', '')
    
    # Remove markdown code blocks
    text = text.replace('```', '')
    
    return text.strip()


def save_notes(content: str, file_path: str, output_format: str = "text") -> None:
    """
    Save notes content to a file.
    
    Args:
        content: Note content to save
        file_path: Path where the file should be saved
        output_format: Output format ('text' or 'markdown')
        
    Raises:
        FileError: If file writing fails
    """
    try:
        # Format content based on specified format
        if output_format.lower() == "markdown" or output_format.lower() == "md":
            formatted_content = format_as_markdown(content)
            # Ensure file has .md extension
            path = Path(file_path)
            if path.suffix not in ['.md', '.markdown']:
                file_path = str(path.with_suffix('.md'))
        else:
            formatted_content = format_as_text(content)
            # Ensure file has .txt extension
            path = Path(file_path)
            if path.suffix not in ['.txt']:
                file_path = str(path.with_suffix('.txt'))
        
        # Create parent directories if they don't exist
        output_path = Path(file_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content to file
        output_path.write_text(formatted_content, encoding='utf-8')
        logger.info(f"Notes saved successfully to {file_path}")
        
    except PermissionError as e:
        logger.error(f"Permission denied when writing to {file_path}: {str(e)}")
        raise FileError(f"Permission denied when writing to {file_path}: {str(e)}")
    except OSError as e:
        logger.error(f"Failed to write file {file_path}: {str(e)}")
        raise FileError(f"Failed to write file {file_path}: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error writing file {file_path}: {str(e)}")
        raise FileError(f"Unexpected error writing file {file_path}: {str(e)}")
