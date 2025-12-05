# YouTube Notes Maker

Generate structured notes from YouTube videos using Google's Gemini API.

## Overview

YouTube Notes Maker is a Python command-line application that leverages Google's Gemini API to analyze YouTube videos and generate various types of notes including summaries, keyword extraction with timestamps, structured analysis, segment-focused analysis, and answers to specific questions about video content.

## Features

- **General Summaries**: Generate comprehensive summaries of entire videos
- **Keyword Extraction**: Find specific keywords with timestamps and context
- **Structured Notes**: Create organized notes with thesis, topics, call to action, and summary
- **Segment Analysis**: Analyze specific portions of videos using time offsets
- **Question Answering**: Ask questions and get answers based on video content
- **Multiple Output Formats**: Save notes as plain text or markdown
- **Flexible Configuration**: Configure via environment variables or command-line arguments

## Installation

### Prerequisites

- Python 3.8 or higher
- Gemini API key (get one from [Google AI Studio](https://makersuite.google.com/app/apikey))

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd youtube-notes-maker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your API key:

Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Edit `.env` and add your API key:
```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL_ID=gemini-2.0-flash-exp
LOG_LEVEL=INFO
```

Alternatively, set the environment variable directly:
```bash
export GEMINI_API_KEY="your_api_key_here"
```

## Usage

### Basic Command Structure

```bash
python -m src.cli --url <YOUTUBE_URL> --mode <MODE> [OPTIONS]
```

### Modes

#### 1. Summary Mode (Default)

Generate a comprehensive summary of the video:

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode summary
```

#### 2. Keyword Mode

Extract specific keywords with timestamps:

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode keyword --keyword "AI"
```

#### 3. Structured Mode

Generate structured notes with thesis, topics, call to action, and summary:

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode structured
```

#### 4. Segment Mode

Analyze a specific portion of the video:

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode segment --start-offset 100 --end-offset 300
```

#### 5. Question Mode

Ask a specific question about the video:

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode question --question "What is the main topic?"
```

### Saving Output

Save notes to a file:

```bash
# Save as text file
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode summary --output notes.txt

# Save as markdown file
python -m src.cli --url "https://www.youtube.com/watch?v=VIDEO_ID" --mode structured --output notes.md --format markdown
```

### Command-Line Options

| Option | Description | Required |
|--------|-------------|----------|
| `--url` | YouTube video URL | Yes |
| `--mode` | Analysis mode (summary, keyword, structured, segment, question) | No (default: summary) |
| `--keyword` | Keyword to search for (keyword mode only) | For keyword mode |
| `--question` | Question to ask (question mode only) | For question mode |
| `--start-offset` | Start time in seconds (segment mode only) | For segment mode |
| `--end-offset` | End time in seconds (segment mode only) | For segment mode |
| `--output` | Output file path | No |
| `--format` | Output format (text, markdown, md) | No (default: text) |
| `--api-key` | Gemini API key (overrides environment variable) | No |
| `--log-level` | Logging level (DEBUG, INFO, WARNING, ERROR) | No (default: INFO) |

## Configuration

### Environment Variables

- `GEMINI_API_KEY` or `GOOGLE_API_KEY`: Your Gemini API key
- `GEMINI_MODEL_ID`: Model to use (default: gemini-2.0-flash-exp)
- `LOG_LEVEL`: Logging level (default: INFO)

### Supported YouTube URL Formats

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://www.youtube.com/v/VIDEO_ID`

## Examples

### Example 1: Quick Summary

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --mode summary
```

### Example 2: Find All Mentions of "Python"

```bash
python -m src.cli --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --mode keyword --keyword "Python"
```

### Example 3: Structured Notes Saved to Markdown

```bash
python -m src.cli \
  --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  --mode structured \
  --output my-notes.md \
  --format markdown
```

### Example 4: Analyze First 5 Minutes

```bash
python -m src.cli \
  --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  --mode segment \
  --start-offset 0 \
  --end-offset 300
```

### Example 5: Ask a Question

```bash
python -m src.cli \
  --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  --mode question \
  --question "What are the main benefits discussed?"
```

## Troubleshooting

### API Key Issues

**Problem**: "API key not found" error

**Solution**: 
- Ensure you've set the `GEMINI_API_KEY` environment variable
- Check that your `.env` file exists and contains the API key
- Try passing the API key directly with `--api-key`

### Invalid URL

**Problem**: "Invalid YouTube URL" error

**Solution**:
- Ensure the URL is a valid YouTube video URL
- Check that the URL is properly formatted
- Try using the full URL format: `https://www.youtube.com/watch?v=VIDEO_ID`

### Rate Limiting

**Problem**: "Rate limit exceeded" error

**Solution**:
- Wait a few minutes before trying again
- Consider upgrading to a paid API tier for higher limits
- Reduce the frequency of requests

### Network Errors

**Problem**: Connection or network errors

**Solution**:
- Check your internet connection
- Verify that you can access YouTube and Google services
- Try again after a few moments

### Empty or Unexpected Responses

**Problem**: The API returns empty or unexpected content

**Solution**:
- Ensure the video is public and accessible
- Try a different video to verify the API is working
- Check the video duration (very long videos may have issues)

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_validation.py
```

### Project Structure

```
youtube-notes-maker/
├── src/
│   ├── __init__.py
│   ├── cli.py              # Command-line interface
│   ├── notes_service.py    # Notes generation service
│   ├── gemini_client.py    # Gemini API client
│   ├── validation.py       # Input validation
│   ├── config.py           # Configuration management
│   ├── file_output.py      # File output handling
│   ├── exceptions.py       # Custom exceptions
│   └── logging_config.py   # Logging configuration
├── tests/
│   ├── unit/              # Unit tests
│   ├── property/          # Property-based tests
│   └── integration/       # Integration tests
├── .env.example           # Example environment file
├── .gitignore            # Git ignore rules
├── requirements.txt      # Python dependencies
├── setup.py             # Package setup
└── README.md            # This file
```

## License

This project is provided as-is for educational and personal use.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Acknowledgments

- Built with [Google Gemini API](https://ai.google.dev/)
- Powered by Python and the google-genai SDK
