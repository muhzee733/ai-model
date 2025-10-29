# YouTube Audio-to-Text Setup with yt-dlp and Whisper

## ✅ What Was Changed

### 1. **Replaced YouTube Transcript API with yt-dlp + Whisper**
- **Old:** `youtube-transcript-api` (captions only)
- **New:** `yt-dlp` + `openai-whisper` (audio-to-text AI)

### 2. **New Dependencies**
```bash
yt-dlp==2025.10.22          # Downloads YouTube audio
openai-whisper==20231117    # AI transcription
ffmpeg-python==0.2.0         # Audio processing
torch                       # AI framework (auto-installed)
```

### 3. **How It Works Now**

```
YouTube URL 
  ↓
Download Audio (yt-dlp)
  ↓
AI Transcription (Whisper)
  ↓
Text Display
  ↓
Convert to Speech
```

### 4. **Key Improvements**

✅ **Works with ALL YouTube videos** (not just captioned ones)
✅ **Accurate AI transcription** with OpenAI Whisper
✅ **No captions required** - transcribes audio directly
✅ **Up-to-date yt-dlp** (2025.10.22) to avoid 403 errors
✅ **Better error handling** with clear messages

### 5. **First Run**
- Downloads Whisper "tiny" model (~75MB)
- Takes 2-3 minutes on first use
- Cached for future use (no re-download)

### 6. **Processing Steps**

**Test Transcript Button:**
1. Downloads YouTube audio
2. Uses Whisper AI to transcribe
3. Shows extracted text
4. Displays stats (word count, chars)

**Convert Button:**
5. Takes the transcribed text
6. Converts to speech with selected voice
7. Downloads MP3

### 7. **Error Handling**

If you get a **403 Forbidden error**:
```bash
# Update yt-dlp
pip install --upgrade yt-dlp
```

If transcription fails:
- Check your internet connection
- Make sure FFmpeg is installed
- Try a different video

### 8. **Whisper Model Sizes**

Currently using **"tiny"** model for speed:
- tiny: ~75MB - Fastest, least accurate
- base: ~150MB - Faster, better accuracy
- small: ~500MB - Balanced
- medium: ~1.5GB - Slower, very accurate
- large: ~3GB - Best accuracy, slowest

You can change the model in `app/main.py`:
```python
model = whisper.load_model("tiny")  # Change to "base", "small", etc.
```

### 9. **Requirements**

- Python 3.8+
- FFmpeg installed (for audio processing)
- Internet connection
- ~75MB free space (for Whisper model)

### 10. **Try It Now**

```
http://localhost:8000
```

**Steps:**
1. Paste YouTube URL
2. Click "🔍 Test Transcript"
3. Wait 1-3 minutes (first time downloads model)
4. View transcribed text
5. Click "🎬 Now Convert to Speech"

---

**✅ Setup Complete!** Your YouTube-to-Speech converter now uses AI transcription! 🎉

