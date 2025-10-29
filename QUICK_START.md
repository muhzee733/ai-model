# Edge TTS - Quick Start Guide

## 🚀 How to Run the Project

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Create Virtual Environment (Recommended)

**On Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

### Step 3: Run the Application

**Option 1: Using the run script (Recommended for long documents):**
```bash
python run_server.py
```

**Option 2: Direct command:**
```bash
uvicorn app.main:app --reload --port 8000 --timeout-keep-alive 7200
```

**Option 3: On Windows:**
```powershell
uvicorn app.main:app --reload --port 8000 --timeout-keep-alive 7200
```

> **Note**: For long documents (1-2 hours of speech), the server is configured with a 2-hour timeout to prevent connection drops.

### Step 4: Open in Browser

Open your browser and go to:
```
http://localhost:8000
```

---

## 📝 What's Available

✅ **Text to Speech Only** - Simple, focused text-to-speech conversion  
✅ **Voice Preview** - Click the 🔊 Preview button to hear a sample of any voice  
✅ **English Female Voices** - Choose from various English female voices  
✅ **File Upload** - Upload PDF or TXT files for conversion  
✅ **Adjustable Settings** - Control rate, pitch, and volume  
✅ **Long Document Support** - Automatically optimizes for longer texts  

---

## 🎯 Features

- **Text to Speech**: Convert any text to MP3 audio
- **Voice Preview**: Listen to voice samples before generating full audio
- **File Upload**: Upload PDF or TXT files for conversion (up to 50MB)
- **Adjustable Settings**: Control rate, pitch, and volume with sliders
- **Multiple Presets**: Choose from Default or Storytelling presets
- **Long Document Support**: Automatically optimizes for longer texts

---

## 💡 Usage Tips

1. **Preview Voices**: Click the 🔊 Preview button next to any voice to hear it
2. **Select a Voice**: Click on a voice card to select it for your audio
3. **Adjust Settings**: Use the sliders to control rate, pitch, and volume
4. **Enter or Upload Text**: Type text directly or upload PDF/TXT files
5. **Download Audio**: After conversion, click the download button to save your audio

---

## 📁 Project Structure

```
ai-model/
├── app/               # Web application
│   ├── main.py        # FastAPI backend
│   ├── templates/     # HTML templates
│   └── static/        # CSS styles
├── src/               # Edge TTS library source
├── examples/          # Usage examples
└── requirements.txt   # Python dependencies
```

---

## 🛠️ Troubleshooting

**Port already in use:**
```bash
# Use a different port
uvicorn app.main:app --reload --port 8001
```

**Module not found:**
```bash
# Reinstall dependencies
pip install -r requirements.txt -e .
```

**Windows PowerShell script execution:**
```powershell
# If you get an execution policy error:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 🎨 Available Features

- **Voice Selection**: Choose from English female voices
- **Text Input**: Direct text input or file upload
- **Settings Control**: Adjust rate, pitch, and volume
- **Presets**: Default and Storytelling modes
- **File Upload**: Support for PDF and TXT files

---

Enjoy your text-to-speech application! 🎉

