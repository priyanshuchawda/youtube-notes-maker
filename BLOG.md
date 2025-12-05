# I Hate Watching Long YouTube Videos for Information, So I Built This: YouTube Notes Maker

## The Problem: Information Overload in the Video Age

As a developer and lifelong learner, I consume a lot of educational content on YouTube. But here's the frustrating reality: a 45-minute tutorial video often contains just 5 minutes of information I actually need. I found myself:

- ⏰ Wasting hours watching entire videos to find specific information
- 📝 Manually taking notes and missing important timestamps
- 🔍 Rewatching videos multiple times to find that one crucial detail
- 😫 Struggling to extract structured information from long lectures

**The breaking point?** I needed to review 20+ conference talks for a project, and the thought of watching 15+ hours of content made me want to quit.

So I did what any lazy (read: efficient) developer would do: **I automated it.**

## The Solution: YouTube Notes Maker

I built a Python CLI tool that uses Google's Gemini API to automatically generate structured notes from YouTube videos. No more manual note-taking, no more endless scrubbing through timelines.

### What It Does

The tool offers 5 powerful modes:

1. **Summary Mode**: Get comprehensive summaries of entire videos
2. **Keyword Mode**: Find all mentions of specific topics with timestamps
3. **Structured Mode**: Generate organized notes with thesis, key topics, and call-to-action
4. **Segment Mode**: Analyze specific portions of long videos
5. **Question Mode**: Ask questions and get answers based on video content

### Real-World Example

Here's what happened when I tested it on a BitQuiz 2025 announcement video:

```bash
python -m src.cli --url "https://youtu.be/oebTJNqY1sc" --mode summary
```

**Result in 10 seconds:**
```
This video introduces "BitQuiz 2025," an exciting and free online Crypto & Tech Quiz event.

Main Points & Key Highlights:
- Event Name: BitQuiz 2025
- Organizer: Chandigarh University UP Campus
- Eligibility: Open to everyone
- Cost: Absolutely free
- Rewards: ₹2,00,000+ in prizes
- Registration Deadline: December 20, 2025
- Quiz Date: December 25, 2025
```

What would have taken me 5 minutes to watch and manually note down was done in 10 seconds, with better organization than I could have managed manually.

## How Kiro AI Accelerated Development

This is where things get interesting. I didn't just write code—I used **Kiro AI** to transform my idea into a production-ready application in record time.

### The Kiro Workflow: From Idea to Implementation

#### 1. Requirements Gathering with EARS Pattern

Kiro helped me structure my requirements using the EARS (Easy Approach to Requirements Syntax) pattern. Instead of vague ideas, I got precise, testable requirements:

```markdown
**User Story:** As a user, I want to generate a general summary of a YouTube video, 
so that I can quickly understand the main content without watching the entire video.

Acceptance Criteria:
1. WHEN a user provides a valid YouTube URL THEN the system SHALL generate 
   a comprehensive summary of the video content
2. WHEN an invalid YouTube URL is provided THEN the system SHALL return 
   an error message indicating the URL is invalid
```

**Kiro's Impact**: What would have taken me hours of back-and-forth planning was done in minutes with structured, professional requirements.

![Requirements Document](https://github.com/priyanshuchawda/youtube-notes-maker/blob/master/d/requirment.jpg)

#### 2. Design Document with Correctness Properties

Kiro guided me through creating a comprehensive design document that included:

- Architecture diagrams
- Component interfaces
- Data models
- **Correctness Properties** (the game-changer)

Here's an example of a correctness property Kiro helped me define:

```markdown
Property 1: Valid URL generates non-empty summary
*For any* valid YouTube URL, calling the summary generation function 
should return a non-empty response string.
**Validates: Requirements 1.1, 1.4**
```

**Kiro's Impact**: These properties became my north star during implementation. I knew exactly what "correct" meant for each feature.

![Design Document](https://github.com/priyanshuchawda/youtube-notes-maker/blob/master/d/design.jpg)

#### 3. Task Breakdown and Implementation

Kiro broke down the implementation into 12 manageable tasks:

![Task List](https://github.com/priyanshuchawda/youtube-notes-maker/blob/master/d/task.jpg)

Each task was:
- ✅ Clearly defined with specific deliverables
- ✅ Linked to requirements
- ✅ Ordered for optimal workflow

**Here's how Kiro helped me implement the Gemini API client:**

I simply told Kiro: "Implement Task 5: Gemini API client"

Kiro generated this production-ready code:

```python
class GeminiClient:
    """Client for interacting with the Gemini API."""
    
    def __init__(self, api_key: str, model_id: str = "gemini-2.0-flash-exp"):
        """Initialize the Gemini API client."""
        try:
            self.api_key = api_key
            self.model_id = model_id
            self.client = genai.Client(api_key=api_key)
            logger.info(f"Gemini client initialized with model: {model_id}")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini client: {str(e)}")
            raise APIError(f"Failed to initialize Gemini client: {str(e)}")
    
    def generate_content(
        self,
        prompt: str,
        video_url: str,
        video_metadata: Optional[VideoMetadata] = None
    ) -> str:
        """Generate content based on video and prompt."""
        try:
            parts = []
            
            # Add video with optional metadata for segment analysis
            if video_metadata and (video_metadata.start_offset or video_metadata.end_offset):
                video_part = types.Part(
                    file_data=types.FileData(file_uri=video_url),
                    video_metadata=types.VideoMetadata(
                        start_offset=video_metadata.start_offset,
                        end_offset=video_metadata.end_offset
                    )
                )
                parts.append(video_part)
            else:
                parts.append(
                    types.Part(file_data=types.FileData(file_uri=video_url))
                )
            
            parts.append(types.Part(text=prompt))
            
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=types.Content(parts=parts)
            )
            
            if response and response.text:
                return response.text
            else:
                raise APIError("Empty response from API")
                
        except APIError:
            raise
        except Exception as e:
            if "rate limit" in str(e).lower():
                logger.error(f"Rate limit exceeded: {str(e)}")
                raise APIError(f"Rate limit exceeded: {str(e)}")
            # ... more error handling
```

**Kiro's Impact**: 
- ✅ Proper error handling included
- ✅ Logging integrated automatically
- ✅ Support for video metadata (segment analysis)
- ✅ Clean, maintainable code structure

#### 4. CLI Interface Implementation

The CLI was particularly impressive. Kiro generated a complete argument parser with:

```python
def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="YouTube Notes Maker - Generate structured notes from YouTube videos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate summary
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode summary

  # Extract keywords with timestamps
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode keyword --keyword "AI"

  # Generate structured notes and save to file
  python -m src.cli --url "https://www.youtube.com/watch?v=..." --mode structured --output notes.md
        """
    )
    
    parser.add_argument('--url', required=True, help='YouTube video URL')
    parser.add_argument('--mode', choices=['summary', 'keyword', 'structured', 'segment', 'question'],
                       default='summary', help='Analysis mode')
    # ... more arguments
    
    return parser.parse_args()
```

**Kiro's Impact**: Complete with help text, examples, and validation—all generated in one go.

### The Numbers: Development Time Saved

Let me break down what Kiro saved me:

| Task | Traditional Time | With Kiro | Time Saved |
|------|-----------------|-----------|------------|
| Requirements Documentation | 3-4 hours | 30 minutes | 3.5 hours |
| Design Document | 4-5 hours | 45 minutes | 4 hours |
| Task Planning | 2 hours | 20 minutes | 1.5 hours |
| Implementation | 12-15 hours | 4 hours | 10 hours |
| Error Handling & Logging | 3 hours | 30 minutes | 2.5 hours |
| Documentation | 2 hours | 30 minutes | 1.5 hours |
| **TOTAL** | **26-31 hours** | **7 hours** | **23 hours** |

**That's a 77% reduction in development time!**

## Technical Architecture

### Project Structure

```
youtube-notes-maker/
├── src/
│   ├── cli.py              # Command-line interface
│   ├── notes_service.py    # Business logic
│   ├── gemini_client.py    # API client
│   ├── validation.py       # Input validation
│   ├── config.py           # Configuration
│   ├── file_output.py      # File handling
│   ├── exceptions.py       # Custom exceptions
│   └── logging_config.py   # Logging setup
├── .kiro/
│   └── specs/
│       └── youtube-notes-maker/
│           ├── requirements.md
│           ├── design.md
│           └── tasks.md
├── requirements.txt
├── setup.py
└── README.md
```

### Key Technologies

- **Python 3.8+**: Core language
- **Google Gemini API**: Video analysis and content generation
- **google-genai SDK**: Official Gemini SDK
- **python-dotenv**: Environment configuration
- **argparse**: CLI argument parsing

### Design Patterns Used

1. **Dependency Injection**: Services receive dependencies (API client) rather than creating them
2. **Single Responsibility**: Each module has one clear purpose
3. **Error Propagation**: Errors caught at appropriate layers with context
4. **Configuration Management**: Centralized config with fallbacks

## Real-World Use Cases

### 1. Conference Talk Research
```bash
# Analyze multiple talks and save structured notes
python -m src.cli --url "https://youtube.com/..." --mode structured --output talk1.md --format markdown
```

### 2. Tutorial Keyword Search
```bash
# Find all mentions of "authentication" in a security tutorial
python -m src.cli --url "https://youtube.com/..." --mode keyword --keyword "authentication"
```

### 3. Lecture Segment Analysis
```bash
# Analyze just the first 10 minutes of a 2-hour lecture
python -m src.cli --url "https://youtube.com/..." --mode segment --start-offset 0 --end-offset 600
```

### 4. Q&A from Documentation Videos
```bash
# Get specific answers without watching the whole video
python -m src.cli --url "https://youtube.com/..." --mode question --question "How do I deploy this?"
```

## Installation & Usage

### Quick Start

1. **Clone the repository:**
```bash
git clone https://github.com/priyanshuchawda/youtube-notes-maker.git
cd youtube-notes-maker
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure API key:**
```bash
cp .env.example .env
# Edit .env and add your Gemini API key
```

4. **Run it:**
```bash
python -m src.cli --url "YOUR_YOUTUBE_URL" --mode summary
```

### Example Output

When I ran it on a tech quiz announcement:

```bash
python -m src.cli --url "https://youtu.be/oebTJNqY1sc" --mode keyword --keyword "quiz"
```

**Output:**
```
Here are all instances where 'quiz' is mentioned in the video:

1. 00:06 - "...program ke bare mein jiska naam hai BitQuiz 2025..."
   Context: The speaker is introducing an amazing program called BitQuiz 2025.
   
2. 00:10 - "...aur ye quiz event hone wala hai..."
   Context: Describing the nature of the BitQuiz 2025 program.
   
3. 00:30 - "...sabse pehla event hai hamara BitQuiz 2025..."
   Context: Re-introducing the first event they are discussing.

[... more instances with timestamps and context ...]
```

## Lessons Learned

### 1. AI-Assisted Development is a Multiplier, Not a Replacement

Kiro didn't write the code for me—it accelerated my development process by:
- Structuring my thinking
- Generating boilerplate
- Ensuring best practices
- Catching edge cases I might have missed

### 2. Proper Planning Saves Implementation Time

The time spent on requirements and design (guided by Kiro) paid off massively during implementation. I had zero "wait, what was I supposed to build?" moments.

### 3. Correctness Properties are Gold

Having formal correctness properties meant I always knew when a feature was "done." No guessing, no scope creep.

### 4. The .kiro Directory is Documentation Gold

The `.kiro/specs` directory became my project's single source of truth. Anyone can understand:
- What the project does (requirements.md)
- How it works (design.md)
- What's been built (tasks.md)

## Challenges Faced

### Challenge 1: API Rate Limiting

**Problem**: Initial implementation didn't handle rate limits gracefully.

**Solution**: Kiro helped me add comprehensive error handling:

```python
except Exception as e:
    if "rate limit" in str(e).lower():
        logger.error(f"Rate limit exceeded: {str(e)}")
        raise APIError(f"Rate limit exceeded: {str(e)}")
```

### Challenge 2: Video Segment Analysis

**Problem**: Needed to support analyzing specific portions of videos.

**Solution**: Implemented `VideoMetadata` dataclass:

```python
@dataclass
class VideoMetadata:
    start_offset: Optional[str] = None  # Format: "1250s"
    end_offset: Optional[str] = None    # Format: "1570s"
```

### Challenge 3: Multiple Output Formats

**Problem**: Users wanted both text and markdown outputs.

**Solution**: Created flexible formatting functions:

```python
def format_as_markdown(content: str) -> str:
    """Format content as markdown."""
    # Smart detection and formatting
    
def format_as_text(content: str) -> str:
    """Format content as plain text."""
    # Strip markdown formatting
```

## Future Enhancements

1. **Batch Processing**: Analyze multiple videos at once
2. **Custom Templates**: User-defined note structures
3. **Export Formats**: PDF, DOCX, HTML
4. **Video Comparison**: Compare content across multiple videos
5. **Timestamp Linking**: Generate clickable timestamps in output

## Conclusion: The Power of Lazy Automation

This project embodies the spirit of "lazy automation"—spending a few hours to save hundreds of hours in the future. But more importantly, it showcases how AI-assisted development with Kiro can transform the software development process.

**What I built**: A tool that saves me hours every week
**What I learned**: How to leverage AI to build better software, faster
**What you can do**: Clone the repo, try it yourself, and automate your own boring tasks!

## Try It Yourself

**GitHub Repository**: https://github.com/priyanshuchawda/youtube-notes-maker

**Get Started:**
```bash
git clone https://github.com/priyanshuchawda/youtube-notes-maker.git
cd youtube-notes-maker
pip install -r requirements.txt
cp .env.example .env
# Add your Gemini API key to .env
python -m src.cli --url "YOUR_YOUTUBE_URL" --mode summary
```

## About the Author

I'm a developer who believes in working smarter, not harder. This project is part of the AI for Bharat Week 2 challenge, where we're exploring how AI can accelerate software development.

**Connect with me:**
- GitHub: [@priyanshuchawda](https://github.com/priyanshuchawda)
- Project: [YouTube Notes Maker](https://github.com/priyanshuchawda/youtube-notes-maker)

---

*Built with ❤️ using Kiro AI and Google Gemini API*

*Tags: #Python #AI #Automation #Gemini #Kiro #LazyAutomation #Productivity*
