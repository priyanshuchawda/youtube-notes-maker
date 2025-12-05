# Requirements Document

## Introduction

The YouTube Notes Maker is a Python application that automatically generates structured notes from YouTube videos using the Gemini API's multimodal capabilities. The system analyzes video content directly from a YouTube URL and produces various types of notes including summaries, timestamped extractions, structured analysis, and answers to specific questions about the video content.

## Glossary

- **YouTube Notes Maker**: The Python application system that generates notes from YouTube videos
- **Gemini API**: Google's multimodal generative AI API that can analyze video content
- **Video URL**: A valid YouTube video link (e.g., https://www.youtube.com/watch?v=...)
- **Timestamp**: A specific time point in the video (e.g., 1:30 or 90 seconds)
- **Video Segment**: A portion of a video defined by start and end offsets
- **Structured Notes**: Organized output following a specific template or format
- **User**: The person using the YouTube Notes Maker application

## Requirements

### Requirement 1

**User Story:** As a user, I want to generate a general summary of a YouTube video, so that I can quickly understand the main content without watching the entire video.

#### Acceptance Criteria

1. WHEN a user provides a valid YouTube URL THEN the YouTube Notes Maker SHALL generate a comprehensive summary of the video content
2. WHEN the summary is generated THEN the YouTube Notes Maker SHALL include key points and highlights from the video
3. WHEN an invalid YouTube URL is provided THEN the YouTube Notes Maker SHALL return an error message indicating the URL is invalid
4. WHEN the Gemini API returns a response THEN the YouTube Notes Maker SHALL display the summary in a readable format

### Requirement 2

**User Story:** As a user, I want to extract specific keywords with timestamps from a video, so that I can quickly locate where particular topics are discussed.

#### Acceptance Criteria

1. WHEN a user provides a YouTube URL and a keyword THEN the YouTube Notes Maker SHALL find all instances where the keyword is mentioned
2. WHEN keyword instances are found THEN the YouTube Notes Maker SHALL provide timestamps for each occurrence
3. WHEN keyword instances are found THEN the YouTube Notes Maker SHALL include broader context around each mention
4. WHEN no instances of the keyword are found THEN the YouTube Notes Maker SHALL inform the user that the keyword was not detected

### Requirement 3

**User Story:** As a user, I want to generate structured analysis notes following a specific template, so that I can organize information consistently across different videos.

#### Acceptance Criteria

1. WHEN a user requests structured notes THEN the YouTube Notes Maker SHALL generate notes containing the main thesis or central claim
2. WHEN structured notes are generated THEN the YouTube Notes Maker SHALL list key topics discussed with specific examples
3. WHEN structured notes are generated THEN the YouTube Notes Maker SHALL identify any call to action from the video
4. WHEN structured notes are generated THEN the YouTube Notes Maker SHALL provide a concise overall summary
5. WHEN generating structured notes THEN the YouTube Notes Maker SHALL use video metadata including title, chapter timestamps, and description

### Requirement 4

**User Story:** As a user, I want to analyze only a specific segment of a long video, so that I can focus on relevant portions without processing the entire content.

#### Acceptance Criteria

1. WHEN a user provides start and end offsets in seconds THEN the YouTube Notes Maker SHALL analyze only the specified video segment
2. WHEN a video segment is analyzed THEN the YouTube Notes Maker SHALL generate notes based solely on that portion
3. WHEN invalid time offsets are provided THEN the YouTube Notes Maker SHALL return an error message
4. WHEN the end offset exceeds video duration THEN the YouTube Notes Maker SHALL handle the error gracefully

### Requirement 5

**User Story:** As a user, I want to ask specific questions about video content, so that I can extract targeted information relevant to my needs.

#### Acceptance Criteria

1. WHEN a user provides a YouTube URL and a specific question THEN the YouTube Notes Maker SHALL generate an answer based on the video content
2. WHEN answering questions THEN the YouTube Notes Maker SHALL reference relevant parts of the video
3. WHEN a question cannot be answered from the video content THEN the YouTube Notes Maker SHALL inform the user accordingly

### Requirement 6

**User Story:** As a user, I want to configure the Gemini API connection, so that I can authenticate and use the service with my credentials.

#### Acceptance Criteria

1. WHEN the YouTube Notes Maker starts THEN the system SHALL load API credentials from a secure configuration
2. WHEN API credentials are invalid or missing THEN the YouTube Notes Maker SHALL return a clear error message
3. WHEN the Gemini API connection is established THEN the YouTube Notes Maker SHALL use the specified model version
4. WHEN API rate limits are exceeded THEN the YouTube Notes Maker SHALL handle the error and inform the user

### Requirement 7

**User Story:** As a user, I want to save generated notes to a file, so that I can reference them later without regenerating.

#### Acceptance Criteria

1. WHEN notes are successfully generated THEN the YouTube Notes Maker SHALL offer to save the output to a file
2. WHEN saving notes THEN the YouTube Notes Maker SHALL support multiple output formats including text and markdown
3. WHEN a file path is provided THEN the YouTube Notes Maker SHALL write the notes to the specified location
4. WHEN file writing fails THEN the YouTube Notes Maker SHALL report the error to the user

### Requirement 8

**User Story:** As a user, I want a command-line interface to interact with the application, so that I can easily specify different note-taking modes and options.

#### Acceptance Criteria

1. WHEN the user runs the application THEN the YouTube Notes Maker SHALL provide a command-line interface with clear usage instructions
2. WHEN the user specifies a note type option THEN the YouTube Notes Maker SHALL execute the corresponding analysis mode
3. WHEN required arguments are missing THEN the YouTube Notes Maker SHALL display helpful error messages
4. WHEN the user requests help THEN the YouTube Notes Maker SHALL display all available commands and options

### Requirement 9

**User Story:** As a developer, I want clear error handling throughout the application, so that issues can be diagnosed and resolved quickly.

#### Acceptance Criteria

1. WHEN an API error occurs THEN the YouTube Notes Maker SHALL log the error details
2. WHEN network connectivity issues arise THEN the YouTube Notes Maker SHALL inform the user with a clear message
3. WHEN unexpected errors occur THEN the YouTube Notes Maker SHALL handle them gracefully without crashing
4. WHEN errors are logged THEN the YouTube Notes Maker SHALL include timestamps and context information
