# YouTube Transcript → Speech Feature

## ✅ What Was Added

### 1. YouTube Transcript API Integration
- Added `youtube-transcript-api==0.6.2` to requirements.txt
- Installed and configured successfully
- Supports automatic transcript extraction from YouTube videos

### 2. New Endpoints

#### `/synthesize` - Enhanced with YouTube Support
- Accepts YouTube URL as input
- Automatically extracts transcript
- Converts to speech using selected voice

#### `/preview/{voice_name}` - Voice Preview
- Generates sample audio for any voice
- Helps users choose the perfect voice

### 3. Step-by-Step UI

#### Step 1: YouTube → Text → Speech
- Clean YouTube URL input field
- Automatic transcript detection
- Status indicator showing "✓ YouTube link detected"
- Supports all YouTube URL formats:
  - `https://www.youtube.com/watch?v=...`
  - `https://youtu.be/...`
  - `https://youtube.com/embed/...`

#### Step 2: Voice Selection & Settings
- Select from 50+ English Female voices
- Preview voices before generating
- Adjust rate, pitch, and volume
- Upload PDF/TXT files as alternative
- Or manually enter text

### 4. How It Works

```
YouTube URL → Extract Transcript → Convert to Text → Generate Speech → Download MP3
```

**Processing Steps:**
1. User pastes YouTube URL
2. System detects YouTube link
3. Extracts video transcript automatically
4. User selects voice (default: en-GB-SoniaNeural)
5. Click "Convert YouTube/Text → MP3"
6. System generates audio file
7. User can preview and download

### 5. Voice Selection Features

**Default Voice:** `en-GB-SoniaNeural`
- Automatically selected on page load
- First in the sorted list
- British English, Female voice

**Voice Cards Display:**
- Name (e.g., "Sonia")
- Gender badge (Female)
- Locale (e.g., "en-GB")
- Preview button

**Preview Functionality:**
- Click 🔊 Preview on any voice card
- Hear sample text before generating
- Stop preview anytime
- Only one preview plays at a time

### 6. Installation

All dependencies are installed:
```bash
✓ fastapi
✓ uvicorn
✓ youtube-transcript-api
✓ jinja2
✓ aiohttp
✓ PyPDF2
✓ aiofiles
✓ python-multipart
```

### 7. Running the Application

**Server is running on:**
```
http://localhost:8000
```

**To restart server:**
```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Start server
uvicorn app.main:app --reload --port 8000
```

### 8. Usage Examples

#### Example 1: YouTube Video
1. Paste: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
2. See: "✓ YouTube link detected"
3. Select voice (or use default)
4. Click "🎬 Convert YouTube/Text → MP3"
5. Wait for processing
6. Download MP3

#### Example 2: Text Input
1. Skip YouTube URL
2. Type your text in the text area
3. Select voice
4. Click convert
5. Download MP3

#### Example 3: File Upload
1. Upload PDF or TXT file
2. System extracts text
3. Select voice
4. Click convert
5. Download MP3

### 9. Features Summary

✅ YouTube transcript extraction
✅ Automatic text-to-speech conversion
✅ 50+ English Female voices
✅ Voice preview functionality
✅ Default voice: en-GB-SoniaNeural
✅ Voice cards instead of dropdown
✅ Long document support
✅ PDF/TXT file upload
✅ Manual text input
✅ Progress indicators
✅ Step-by-step UI
✅ Time estimation
✅ Error handling

### 10. File Structure

```
app/
├── main.py           # Backend (YouTube + TTS endpoints)
├── templates/
│   └── index.html    # Frontend UI with steps
├── static/
│   └── styles.css    # Styling for steps and cards
└── __init__.py

src/
└── edge_tts/         # TTS library

requirements.txt      # All dependencies including youtube-transcript-api
```

---

## 🎯 Quick Start

1. Server is already running at `http://localhost:8000`
2. Open in browser
3. Paste YouTube URL
4. Select voice
5. Click convert
6. Download your MP3!

Enjoy your YouTube → Speech converter! 🎉

