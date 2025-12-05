"""Command-line interface for YouTube Notes Maker."""

import argparse
import sys
import logging
from typing import Optional
from .config import get_api_key, get_model_id
from .validation import validate_youtube_url, validate_time_offset
from .gemini_client import GeminiClient
from .notes_service import NotesService
from .file_output import save_notes
from .exceptions import NotesError, ValidationError, APIError, FileError
from .logging_config import setup_logging

logger = logging.getLogger(__name__)


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description="YouTube Notes Maker - Generate structured notes from YouTube videos using Gemini API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate summary
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode summary

  # Extract keywords with timestamps
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode keyword --keyword "AI"

  # Generate structured notes and save to file
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode structured --output notes.md --format markdown

  # Analyze video segment
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode segment --start-offset 100 --end-offset 300

  # Ask a question
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode question --question "What is the main topic?"
        """
    )
    
    # Required arguments
    parser.add_argument(
        '--url',
        required=True,
        help='YouTube video URL'
    )
    
    parser.add_argument(
        '--mode',
        choices=['summary', 'keyword', 'structured', 'segment', 'question'],
        default='summary',
        help='Analysis mode (default: summary)'
    )
    
    # Mode-specific arguments
    parser.add_argument(
        '--keyword',
        help='Keyword to search for (required for keyword mode)'
    )
    
    parser.add_argument(
        '--question',
        help='Question to ask about the video (required for question mode)'
    )
    
    parser.add_argument(
        '--start-offset',
        type=int,
        help='Start time in seconds (for segment mode)'
    )
    
    parser.add_argument(
        '--end-offset',
        type=int,
        help='End time in seconds (for segment mode)'
    )
    
    # Output arguments
    parser.add_argument(
        '--output',
        help='Output file path (optional)'
    )
    
    parser.add_argument(
        '--format',
        choices=['text', 'markdown', 'md'],
        default='text',
        help='Output format (default: text)'
    )
    
    # API configuration
    parser.add_argument(
        '--api-key',
        help='Gemini API key (optional, can use environment variable)'
    )
    
    parser.add_argument(
        '--log-level',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Logging level (default: INFO)'
    )
    
    return parser.parse_args()


def validate_arguments(args: argparse.Namespace) -> None:
    """
    Validate command-line arguments based on selected mode.
    
    Args:
        args: Parsed arguments
        
    Raises:
        ValidationError: If arguments are invalid
    """
    # Validate YouTube URL
    if not validate_youtube_url(args.url):
        raise ValidationError(f"Invalid YouTube URL: {args.url}")
    
    # Validate mode-specific requirements
    if args.mode == 'keyword' and not args.keyword:
        raise ValidationError("--keyword is required for keyword mode")
    
    if args.mode == 'question' and not args.question:
        raise ValidationError("--question is required for question mode")
    
    if args.mode == 'segment':
        if args.start_offset is None or args.end_offset is None:
            raise ValidationError("--start-offset and --end-offset are required for segment mode")
        
        if not validate_time_offset(args.start_offset):
            raise ValidationError(f"Invalid start offset: {args.start_offset}")
        
        if not validate_time_offset(args.end_offset):
            raise ValidationError(f"Invalid end offset: {args.end_offset}")
        
        if args.start_offset >= args.end_offset:
            raise ValidationError("Start offset must be less than end offset")


def display_output(content: str, output_file: Optional[str] = None) -> None:
    """
    Display output to console and optionally save to file.
    
    Args:
        content: Content to display
        output_file: Optional file path to save output
    """
    # Display to console
    print("\n" + "="*80)
    print(content)
    print("="*80 + "\n")
    
    # Inform about file save
    if output_file:
        print(f"Notes saved to: {output_file}")


def main() -> int:
    """
    Main entry point for the CLI application.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        # Parse arguments
        args = parse_arguments()
        
        # Setup logging
        setup_logging(log_level=args.log_level)
        logger.info("YouTube Notes Maker started")
        
        # Validate arguments
        validate_arguments(args)
        
        # Get API key
        api_key = args.api_key if args.api_key else get_api_key()
        model_id = get_model_id()
        
        # Initialize API client
        logger.info("Initializing Gemini API client")
        client = GeminiClient(api_key=api_key, model_id=model_id)
        
        # Validate connection
        if not client.validate_connection():
            raise APIError("Failed to connect to Gemini API. Please check your API key and network connection.")
        
        # Initialize notes service
        service = NotesService(client)
        
        # Generate notes based on mode
        logger.info(f"Generating notes in {args.mode} mode")
        
        if args.mode == 'summary':
            result = service.generate_summary(args.url)
        elif args.mode == 'keyword':
            result = service.extract_keywords(args.url, args.keyword)
        elif args.mode == 'structured':
            result = service.generate_structured_notes(args.url)
        elif args.mode == 'segment':
            result = service.analyze_segment(args.url, args.start_offset, args.end_offset)
        elif args.mode == 'question':
            result = service.answer_question(args.url, args.question)
        else:
            raise ValidationError(f"Unknown mode: {args.mode}")
        
        # Save to file if output path specified
        if args.output:
            save_notes(result, args.output, args.format)
        
        # Display output
        display_output(result, args.output)
        
        logger.info("YouTube Notes Maker completed successfully")
        return 0
        
    except ValidationError as e:
        print(f"\nValidation Error: {str(e)}", file=sys.stderr)
        print("Use --help for usage information.\n", file=sys.stderr)
        logger.error(f"Validation error: {str(e)}")
        return 1
        
    except APIError as e:
        print(f"\nAPI Error: {str(e)}", file=sys.stderr)
        print("Please check your API key and network connection.\n", file=sys.stderr)
        logger.error(f"API error: {str(e)}")
        return 1
        
    except FileError as e:
        print(f"\nFile Error: {str(e)}", file=sys.stderr)
        logger.error(f"File error: {str(e)}")
        return 1
        
    except NotesError as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        logger.error(f"Notes error: {str(e)}")
        return 1
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.", file=sys.stderr)
        logger.info("Operation cancelled by user")
        return 1
        
    except Exception as e:
        print(f"\nUnexpected Error: {str(e)}", file=sys.stderr)
        print("Please report this issue if it persists.\n", file=sys.stderr)
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
