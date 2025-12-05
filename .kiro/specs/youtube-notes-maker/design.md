# Design Document

## Overview

The YouTube Notes Maker is a Python command-line application that leverages Google's Gemini API to analyze YouTube videos and generate various types of notes. The application provides multiple analysis modes including general summaries, keyword extraction with timestamps, structured analysis, segment-focused analysis, and question answering. The design emphasizes modularity, clear separation of concerns, and robust error handling.

## Architecture

The application follows a layered architecture pattern:

```
┌─────────────────────────────────────┐
│     CLI Interface Layer             │
│  (Argument parsing, user I/O)       │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Service Layer                   │
│  (Business logic, orchestration)    │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     API Client Layer                │
│  (Gemini API communication)         │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Utilities Layer                 │
│  (Config, validation, file I/O)     │
└─────────────────────────────────────┘
```

### Key Architectural Principles

1. **Separation of Concerns**: Each layer has a distinct responsibility
2. **Dependency Injection**: API clients and configuration are injected into services
3. **Single Responsibility**: Each module handles one aspect of functionality
4. **Error Propagation**: Errors are caught at appropriate layers and propagated with context

## Components and Interfaces

### 1. CLI Interface (`cli.py`)

**Responsibility**: Handle command-line argument parsing and user interaction

**Key Functions**:
- `main()`: Entry point for the application
- `parse_arguments()`: Parse and validate command-line arguments
- `display_output()`: Format and display results to the user

**Arguments**:
- `--url` (required): YouTube video URL
- `--mode`: Analysis mode (summary, keyword, structured, segment, question)
- `--keyword`: Keyword to search for (required for keyword mode)
- `--question`: Question to ask (required for question mode)
- `--start-offset`: Start time in seconds (for segment mode)
- `--end-offset`: End time in seconds (for segment mode)
- `--output`: Output file path (optional)
- `--format`: Output format (text, markdown)
- `--api-key`: Gemini API key (optional, can use env variable)

### 2. Notes Service (`notes_service.py`)

**Responsibility**: Orchestrate note generation logic for different modes

**Class**: `NotesService`

**Methods**:
```python
def __init__(self, api_client: GeminiClient)
def generate_summary(self, video_url: str) -> str
def extract_keywords(self, video_url: str, keyword: str) -> str
def generate_structured_notes(self, video_url: str) -> str
def analyze_segment(self, video_url: str, start_offset: int, end_offset: int) -> str
def answer_question(self, video_url: str, question: str) -> str
```

### 3. Gemini API Client (`gemini_client.py`)

**Responsibility**: Handle all communication with the Gemini API

**Class**: `GeminiClient`

**Methods**:
```python
def __init__(self, api_key: str, model_id: str = "gemini-2.0-flash-exp")
def generate_content(self, prompt: str, video_url: str, video_metadata: Optional[VideoMetadata] = None) -> str
def validate_connection(self) -> bool
```

**Data Classes**:
```python
@dataclass
class VideoMetadata:
    start_offset: Optional[str] = None  # Format: "1250s"
    end_offset: Optional[str] = None    # Format: "1570s"
```

### 4. Validation Module (`validation.py`)

**Responsibility**: Validate inputs and URLs

**Functions**:
```python
def validate_youtube_url(url: str) -> bool
def validate_time_offset(offset: int, video_duration: Optional[int] = None) -> bool
def extract_video_id(url: str) -> str
```

### 5. Configuration Module (`config.py`)

**Responsibility**: Manage application configuration and API credentials

**Functions**:
```python
def load_config() -> dict
def get_api_key() -> str
def get_model_id() -> str
```

**Configuration Sources** (in priority order):
1. Command-line arguments
2. Environment variables (`GEMINI_API_KEY`)
3. Configuration file (`.env` or `config.json`)

### 6. File Output Module (`file_output.py`)

**Responsibility**: Handle saving notes to files

**Functions**:
```python
def save_notes(content: str, file_path: str, format: str = "text") -> None
def format_as_markdown(content: str) -> str
def format_as_text(content: str) -> str
```

## Data Models

### Note Types

```python
from enum import Enum

class NoteMode(Enum):
    SUMMARY = "summary"
    KEYWORD = "keyword"
    STRUCTURED = "structured"
    SEGMENT = "segment"
    QUESTION = "question"
```

### Request Model

```python
@dataclass
class NotesRequest:
    video_url: str
    mode: NoteMode
    keyword: Optional[str] = None
    question: Optional[str] = None
    start_offset: Optional[int] = None
    end_offset: Optional[int] = None
    output_file: Optional[str] = None
    output_format: str = "text"
```

### Response Model

```python
@dataclass
class NotesResponse:
    content: str
    success: bool
    error_message: Optional[str] = None
    metadata: Optional[dict] = None
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property Reflection

After reviewing the prework analysis, several properties can be consolidated:
- Properties 3.1-3.4 all test that structured output contains specific sections - these can be combined into one comprehensive property
- Properties 7.2, 7.3, and 7.4 all relate to file operations and can be tested together
- Properties 9.1 and 9.4 both relate to logging behavior and can be combined

### Core Properties

**Property 1: Valid URL generates non-empty summary**
*For any* valid YouTube URL, calling the summary generation function should return a non-empty response string.
**Validates: Requirements 1.1, 1.4**

**Property 2: Invalid URLs produce error messages**
*For any* invalid URL format (malformed, non-YouTube, empty), the validation function should return False and the system should produce an appropriate error message.
**Validates: Requirements 1.3**

**Property 3: Structured notes contain all required sections**
*For any* valid YouTube URL, generating structured notes should produce output containing all four required sections: main thesis, key topics, call to action, and summary.
**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

**Property 4: Invalid time offsets are rejected**
*For any* invalid time offset values (negative numbers, end < start, non-numeric), the validation function should return False and produce an error message.
**Validates: Requirements 4.3**

**Property 5: Configuration loading retrieves credentials**
*For any* valid configuration source (environment variable, config file), the configuration loading function should successfully retrieve the API key.
**Validates: Requirements 6.1**

**Property 6: Missing credentials produce clear errors**
*For any* configuration state where credentials are missing or invalid, the system should return a clear error message indicating the authentication issue.
**Validates: Requirements 6.2**

**Property 7: Model ID is correctly initialized**
*For any* API client initialization, the client should be configured with the specified model ID parameter.
**Validates: Requirements 6.3**

**Property 8: File output supports multiple formats**
*For any* note content and output format (text or markdown), the file output module should correctly format and write the content to the specified file path.
**Validates: Requirements 7.2, 7.3**

**Property 9: File write errors are reported**
*For any* invalid file path or write permission issue, the file output module should catch the error and return a descriptive error message.
**Validates: Requirements 7.4**

**Property 10: CLI mode selection triggers correct service**
*For any* valid note mode selection (summary, keyword, structured, segment, question), the CLI should invoke the corresponding service method.
**Validates: Requirements 8.2**

**Property 11: Missing required arguments produce errors**
*For any* CLI invocation missing required arguments for the selected mode, the argument parser should display a helpful error message.
**Validates: Requirements 8.3**

**Property 12: Errors are logged with context**
*For any* error that occurs during execution, the logging system should record an entry containing a timestamp, error details, and contextual information.
**Validates: Requirements 9.1, 9.4**

**Property 13: Unexpected errors are handled gracefully**
*For any* unexpected exception during execution, the system should catch the error, log it, and display a user-friendly message without crashing.
**Validates: Requirements 9.3**

## Error Handling

### Error Categories

1. **Input Validation Errors**
   - Invalid YouTube URLs
   - Invalid time offsets
   - Missing required arguments
   - Invalid file paths

2. **API Errors**
   - Authentication failures
   - Rate limiting
   - Network connectivity issues
   - Invalid API responses

3. **File System Errors**
   - Permission denied
   - Disk full
   - Invalid paths

4. **Unexpected Errors**
   - Runtime exceptions
   - Type errors
   - Null pointer exceptions

### Error Handling Strategy

```python
class NotesError(Exception):
    """Base exception for YouTube Notes Maker"""
    pass

class ValidationError(NotesError):
    """Raised when input validation fails"""
    pass

class APIError(NotesError):
    """Raised when API communication fails"""
    pass

class FileError(NotesError):
    """Raised when file operations fail"""
    pass
```

### Error Propagation

- **CLI Layer**: Catches all exceptions, displays user-friendly messages, exits with appropriate codes
- **Service Layer**: Catches API and validation errors, adds context, re-raises with details
- **API Client Layer**: Catches HTTP and network errors, wraps in APIError
- **Utilities Layer**: Raises specific errors (ValidationError, FileError) with descriptive messages

### Logging Strategy

- Use Python's `logging` module
- Log levels:
  - `DEBUG`: API request/response details
  - `INFO`: Successful operations
  - `WARNING`: Recoverable issues (e.g., retries)
  - `ERROR`: Failed operations with context
- Log format: `[timestamp] [level] [module] - message`
- Log to both console (ERROR and above) and file (all levels)

## Testing Strategy

### Unit Testing

The application will use `pytest` as the testing framework. Unit tests will cover:

1. **Validation Module**
   - Test valid YouTube URL formats
   - Test invalid URL formats (edge cases)
   - Test time offset validation with boundary values

2. **Configuration Module**
   - Test loading from environment variables
   - Test loading from config files
   - Test fallback behavior when credentials are missing

3. **File Output Module**
   - Test text format output
   - Test markdown format output
   - Test error handling for invalid paths

4. **CLI Argument Parsing**
   - Test help command output
   - Test each mode with required arguments
   - Test missing argument error messages

### Property-Based Testing

The application will use `hypothesis` for property-based testing. Each property-based test will run a minimum of 100 iterations.

**Property-Based Test Requirements**:
- Each test must be tagged with a comment referencing the correctness property: `# Feature: youtube-notes-maker, Property X: [property text]`
- Each correctness property must be implemented by a single property-based test
- Tests should use Hypothesis strategies to generate diverse inputs

**Test Coverage**:

1. **URL Validation Property Tests**
   - Generate various valid YouTube URL formats
   - Generate various invalid URL formats
   - Verify consistent validation behavior

2. **Time Offset Validation Property Tests**
   - Generate random valid offset pairs
   - Generate invalid offset combinations
   - Verify error detection

3. **Configuration Loading Property Tests**
   - Test with various credential sources
   - Test with missing/invalid credentials
   - Verify error messages

4. **File Output Property Tests**
   - Generate random content and file paths
   - Test both text and markdown formats
   - Verify content integrity after write

5. **Error Handling Property Tests**
   - Generate various error conditions
   - Verify graceful handling without crashes
   - Verify error logging with context

### Integration Testing

Integration tests will verify end-to-end workflows:

1. **API Integration Tests** (requires valid API key)
   - Test actual Gemini API calls with sample videos
   - Verify response parsing
   - Test error handling with invalid requests

2. **CLI Integration Tests**
   - Test complete workflows from command-line to output
   - Verify file creation and content
   - Test error scenarios

### Test Organization

```
tests/
├── unit/
│   ├── test_validation.py
│   ├── test_config.py
│   ├── test_file_output.py
│   └── test_cli.py
├── property/
│   ├── test_url_validation_properties.py
│   ├── test_offset_validation_properties.py
│   ├── test_config_properties.py
│   ├── test_file_output_properties.py
│   └── test_error_handling_properties.py
└── integration/
    ├── test_api_integration.py
    └── test_cli_integration.py
```

## Implementation Notes

### Dependencies

```
google-genai>=1.0.0
python-dotenv>=1.0.0
pytest>=7.0.0
hypothesis>=6.0.0
```

### Project Structure

```
youtube-notes-maker/
├── src/
│   ├── __init__.py
│   ├── cli.py
│   ├── notes_service.py
│   ├── gemini_client.py
│   ├── validation.py
│   ├── config.py
│   └── file_output.py
├── tests/
│   ├── unit/
│   ├── property/
│   └── integration/
├── .env.example
├── requirements.txt
├── README.md
└── setup.py
```

### Configuration File Format

`.env` file:
```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL_ID=gemini-2.0-flash-exp
LOG_LEVEL=INFO
```

### CLI Usage Examples

```bash
# Generate summary
python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode summary

# Extract keywords with timestamps
python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode keyword --keyword "AI"

# Generate structured notes
python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode structured --output notes.md --format markdown

# Analyze video segment
python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode segment --start-offset 100 --end-offset 300

# Ask a question
python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode question --question "What is the main topic?"
```

## Security Considerations

1. **API Key Protection**
   - Never hardcode API keys
   - Use environment variables or secure config files
   - Add `.env` to `.gitignore`

2. **Input Sanitization**
   - Validate all user inputs
   - Sanitize file paths to prevent directory traversal
   - Validate URL formats before API calls

3. **Error Messages**
   - Don't expose sensitive information in error messages
   - Log detailed errors but show generic messages to users

## Performance Considerations

1. **API Rate Limiting**
   - Implement exponential backoff for retries
   - Cache responses when appropriate
   - Respect API rate limits

2. **Large Videos**
   - Use segment analysis for long videos
   - Consider timeout configurations
   - Provide progress indicators for long operations

3. **File Operations**
   - Stream large outputs to files
   - Validate disk space before writing
   - Use buffered I/O for efficiency
