# Implementation Plan

- [x] 1. Set up project structure and dependencies





  - Create directory structure for src/ and tests/ folders
  - Create `requirements.txt` with dependencies: google-genai, python-dotenv, pytest, hypothesis
  - Create `.env.example` file with template for API key configuration
  - Create `setup.py` for package installation
  - Create `.gitignore` to exclude `.env` and `__pycache__`
  - _Requirements: 6.1_

- [x] 2. Implement validation module




  - Create `src/validation.py` with URL and offset validation functions
  - Implement `validate_youtube_url()` to check URL format and extract video ID
  - Implement `validate_time_offset()` to validate start/end offsets
  - Implement `extract_video_id()` to parse YouTube URLs
  - _Requirements: 1.3, 4.3_

- [ ]* 2.1 Write property test for URL validation
  - **Property 1: Valid URL generates non-empty summary**
  - **Property 2: Invalid URLs produce error messages**
  - **Validates: Requirements 1.1, 1.3, 1.4**

- [ ]* 2.2 Write property test for time offset validation
  - **Property 4: Invalid time offsets are rejected**
  - **Validates: Requirements 4.3**

- [x] 3. Implement configuration module




  - Create `src/config.py` with configuration loading functions
  - Implement `load_config()` to read from environment variables and config files
  - Implement `get_api_key()` to retrieve API credentials with fallback logic
  - Implement `get_model_id()` to get model configuration
  - Add error handling for missing credentials
  - _Requirements: 6.1, 6.2, 6.3_

- [ ]* 3.1 Write property test for configuration loading
  - **Property 5: Configuration loading retrieves credentials**
  - **Property 6: Missing credentials produce clear errors**
  - **Property 7: Model ID is correctly initialized**
  - **Validates: Requirements 6.1, 6.2, 6.3**

- [x] 4. Implement custom exception classes




  - Create `src/exceptions.py` with custom exception hierarchy
  - Define `NotesError`, `ValidationError`, `APIError`, and `FileError` classes
  - _Requirements: 9.1, 9.3_

- [x] 5. Implement Gemini API client



  - Create `src/gemini_client.py` with `GeminiClient` class
  - Implement `__init__()` to initialize API client with credentials
  - Implement `generate_content()` to make API calls with prompts and video URLs
  - Implement `validate_connection()` to test API connectivity
  - Add error handling for API errors, rate limiting, and network issues
  - Support `VideoMetadata` for segment analysis with start/end offsets
  - _Requirements: 1.1, 6.1, 6.3, 6.4, 9.2_

- [ ]* 5.1 Write unit tests for API client error handling
  - Test authentication failure handling
  - Test rate limit error handling
  - Test network connectivity error handling
  - _Requirements: 6.2, 6.4, 9.2_


- [x] 6. Implement notes service

  - Create `src/notes_service.py` with `NotesService` class
  - Implement `__init__()` to accept API client dependency
  - Implement `generate_summary()` for general video summaries
  - Implement `extract_keywords()` for keyword extraction with timestamps
  - Implement `generate_structured_notes()` with template for thesis, topics, call to action, and summary
  - Implement `analyze_segment()` for time-bounded video analysis
  - Implement `answer_question()` for question-answering mode
  - _Requirements: 1.1, 2.1, 2.2, 2.3, 3.1, 3.2, 3.3, 3.4, 4.1, 5.1_

- [ ]* 6.1 Write property test for structured notes
  - **Property 3: Structured notes contain all required sections**
  - **Validates: Requirements 3.1, 3.2, 3.3, 3.4**

- [ ]* 6.2 Write unit tests for notes service methods
  - Test each note generation mode with sample inputs
  - Test error propagation from API client
  - _Requirements: 1.1, 2.1, 3.1, 4.1, 5.1_

- [x] 7. Implement file output module


  - Create `src/file_output.py` with file writing functions
  - Implement `save_notes()` to write content to files
  - Implement `format_as_markdown()` to format content as markdown
  - Implement `format_as_text()` to format content as plain text
  - Add error handling for file write failures and permission issues
  - _Requirements: 7.1, 7.2, 7.3, 7.4_

- [ ]* 7.1 Write property test for file output
  - **Property 8: File output supports multiple formats**
  - **Property 9: File write errors are reported**
  - **Validates: Requirements 7.2, 7.3, 7.4**

- [x] 8. Implement logging system


  - Configure Python logging module in each module
  - Set up log format with timestamps and context
  - Configure log levels (DEBUG, INFO, WARNING, ERROR)
  - Set up console and file logging handlers
  - _Requirements: 9.1, 9.4_

- [ ]* 8.1 Write property test for error logging
  - **Property 12: Errors are logged with context**
  - **Validates: Requirements 9.1, 9.4**

- [x] 9. Implement CLI interface


  - Create `src/cli.py` with argument parsing and main entry point
  - Implement `parse_arguments()` using argparse for all CLI options
  - Add arguments: --url, --mode, --keyword, --question, --start-offset, --end-offset, --output, --format, --api-key
  - Implement `main()` to orchestrate the workflow
  - Implement `display_output()` to format and show results
  - Add validation for required arguments per mode
  - Add help text and usage examples
  - Integrate all modules (config, validation, service, file output)
  - Add top-level error handling with user-friendly messages
  - _Requirements: 8.1, 8.2, 8.3, 8.4, 9.3_

- [ ]* 9.1 Write property test for CLI mode selection
  - **Property 10: CLI mode selection triggers correct service**
  - **Validates: Requirements 8.2**

- [ ]* 9.2 Write property test for CLI argument validation
  - **Property 11: Missing required arguments produce errors**
  - **Validates: Requirements 8.3**

- [ ]* 9.3 Write property test for graceful error handling
  - **Property 13: Unexpected errors are handled gracefully**
  - **Validates: Requirements 9.3**

- [ ]* 9.4 Write unit tests for CLI
  - Test help command output
  - Test each mode with valid arguments
  - Test error messages for missing arguments
  - _Requirements: 8.1, 8.3, 8.4_

- [x] 10. Create README documentation


  - Write installation instructions
  - Document configuration setup (API key)
  - Provide usage examples for each mode
  - Document all CLI arguments and options
  - Add troubleshooting section
  - _Requirements: 8.1_

- [x] 11. Checkpoint - Ensure all tests pass



  - Ensure all tests pass, ask the user if questions arise.

- [ ]* 12. Create integration tests
  - Write end-to-end tests for each note generation mode
  - Test complete CLI workflows with file output
  - Test error scenarios with invalid inputs
  - _Requirements: 1.1, 2.1, 3.1, 4.1, 5.1, 7.3_
