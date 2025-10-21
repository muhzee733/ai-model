import asyncio
import os
import sys
import uuid
import aiofiles
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Optional, Dict, Any

from fastapi import FastAPI, Form, HTTPException, Request, UploadFile, File, Depends
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import PyPDF2
from io import BytesIO


# Ensure local package is importable when running without installation
ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import edge_tts  # type: ignore  # noqa: E402
from edge_tts import VoicesManager  # type: ignore  # noqa: E402


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT_DIR / "outputs"
UPLOAD_DIR = ROOT_DIR / "uploads"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Edge TTS Web")

static_dir = BASE_DIR / "static"
templates_dir = BASE_DIR / "templates"

app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
templates = Jinja2Templates(directory=str(templates_dir))


@app.on_event("startup")
async def startup_event():
    """Run cleanup on startup."""
    await cleanup_old_files()


_voices_cache: Optional[List[dict]] = None
_voices_cache_ts: Optional[float] = None
_voices_cache_ttl_seconds = 60 * 60  # 1 hour


async def get_voices_cached() -> List[dict]:
    global _voices_cache, _voices_cache_ts
    now = datetime.utcnow().timestamp()
    if _voices_cache and _voices_cache_ts and (now - _voices_cache_ts) < _voices_cache_ttl_seconds:
        return _voices_cache

    vm = await VoicesManager.create()
    # Filter to English voices only based on Locale like en-US, en-GB, etc.
    english_voices = [v for v in vm.voices if str(v.get("Locale", "")).lower().startswith("en")]
    # Use a simple subset of fields for rendering
    voices = [
        {
            "Name": v.get("Name"),
            "ShortName": v.get("ShortName", v.get("Name")),
            "Gender": v.get("Gender"),
            "Locale": v.get("Locale"),
        }
        for v in english_voices
    ]
    # Sort by Locale then ShortName for a cleaner list
    voices.sort(key=lambda x: (str(x.get("Locale")), str(x.get("ShortName"))))
    _voices_cache = voices
    _voices_cache_ts = now
    return voices


def generate_filename(prefix: str = "tts", ext: str = "mp3") -> Path:
    stamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    uniq = uuid.uuid4().hex[:8]
    return OUTPUT_DIR / f"{prefix}-{stamp}-{uniq}.{ext}"


async def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from PDF file content."""
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to extract text from PDF: {str(e)}")


async def extract_text_from_txt(file_content: bytes) -> str:
    """Extract text from TXT file content."""
    try:
        # Try different encodings
        for encoding in ['utf-8', 'latin-1', 'cp1252']:
            try:
                return file_content.decode(encoding).strip()
            except UnicodeDecodeError:
                continue
        raise HTTPException(status_code=400, detail="Unable to decode text file")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to read text file: {str(e)}")


def chunk_text(text: str, max_chunk_size: int = 5000) -> List[str]:
    """Split text into chunks for processing."""
    words = text.split()
    chunks = []
    current_chunk = []
    current_size = 0
    
    for word in words:
        if current_size + len(word) + 1 > max_chunk_size and current_chunk:
            chunks.append(" ".join(current_chunk))
            current_chunk = [word]
            current_size = len(word)
        else:
            current_chunk.append(word)
            current_size += len(word) + 1
    
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    return chunks


def get_optimized_settings_for_long_doc(text_length: int) -> Dict[str, str]:
    """Get optimized TTS settings for long documents."""
    if text_length > 10000:  # Very long document
        return {
            "rate": "+0%",  # Normal speed
            "pitch": "-10Hz",  # Lower pitch as requested
            "volume": "+0%"
        }
    elif text_length > 5000:  # Long document
        return {
            "rate": "+0%",  # Normal speed
            "pitch": "-8Hz",
            "volume": "+0%"
        }
    else:  # Regular document
        return {
            "rate": "+0%",  # Normal speed
            "pitch": "-5Hz",
            "volume": "+0%"
        }


async def cleanup_old_files():
    """Clean up files older than 1 day."""
    now = datetime.utcnow()
    cutoff_time = now - timedelta(days=1)
    
    # Clean up output files
    for file_path in OUTPUT_DIR.glob("*"):
        if file_path.is_file() and datetime.fromtimestamp(file_path.stat().st_mtime) < cutoff_time:
            try:
                file_path.unlink()
            except Exception:
                pass
    
    # Clean up upload files
    for file_path in UPLOAD_DIR.glob("*"):
        if file_path.is_file() and datetime.fromtimestamp(file_path.stat().st_mtime) < cutoff_time:
            try:
                file_path.unlink()
            except Exception:
                pass


"""
Web app for Edge TTS: core TTS UI and synthesis endpoints only.
"""


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    voices = await get_voices_cached()
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "voices": voices,
        },
    )


@app.post("/synthesize")
async def synthesize(
    request: Request,
    text: str = Form(""),
    voice: str = Form("en-US-AriaNeural"),
    rate: str = Form("+0%"),
    volume: str = Form("+0%"),
    pitch: str = Form("+0Hz"),
    preset: str = Form("default"),
    file: Optional[UploadFile] = File(None),
):
    # Clean up old files first
    await cleanup_old_files()
    
    # Debug: Print what we received
    print(f"Debug - File received: {file}")
    print(f"Debug - File filename: {file.filename if file else 'None'}")
    print(f"Debug - Text received: {text[:100] if text else 'Empty'}")
    
    # Extract text from either form input or uploaded file
    extracted_text = ""
    is_long_document = False
    
    if file and file.filename and file.filename.strip() != "":
        # Handle file upload
        if not file.filename.lower().endswith(('.pdf', '.txt')):
            raise HTTPException(status_code=400, detail="Only PDF and TXT files are supported")
        
        # Check file size (limit to 50MB)
        file_content = await file.read()
        if len(file_content) > 50 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large. Maximum size is 50MB")
        
        # Extract text based on file type
        if file.filename.lower().endswith('.pdf'):
            extracted_text = await extract_text_from_pdf(file_content)
        else:  # .txt
            extracted_text = await extract_text_from_txt(file_content)
        
        is_long_document = len(extracted_text) > 5000
    else:
        # Use form text
        extracted_text = (text or "").strip()
        is_long_document = len(extracted_text) > 5000
    
    if not extracted_text:
        raise HTTPException(status_code=400, detail="No text provided. Please enter text or upload a file.")

    # Apply optimized settings for long documents
    if is_long_document:
        optimized_settings = get_optimized_settings_for_long_doc(len(extracted_text))
        rate = optimized_settings["rate"]
        pitch = optimized_settings["pitch"]
        volume = optimized_settings["volume"]
    elif preset == "storytelling":
        # Apply storytelling preset
        if rate == "+0%":
            rate = "-15%"
        if pitch == "+0Hz":
            pitch = "-2Hz"
        if volume == "+0%":
            volume = "+0%"

    # For very long documents, chunk the text
    if len(extracted_text) > 10000:
        chunks = chunk_text(extracted_text, max_chunk_size=8000)
        out_path = generate_filename(prefix="long-doc")
        
        # Process chunks and combine audio files
        temp_files = []
        try:
            for i, chunk in enumerate(chunks):
                chunk_path = generate_filename(prefix=f"chunk-{i}")
                communicate = edge_tts.Communicate(chunk, voice, rate=rate, volume=volume, pitch=pitch)
                await communicate.save(str(chunk_path))
                temp_files.append(chunk_path)
            
            # Combine audio files (simple concatenation for now)
            # Note: For production, you might want to use a proper audio library like pydub
            with open(out_path, 'wb') as outfile:
                for temp_file in temp_files:
                    with open(temp_file, 'rb') as infile:
                        outfile.write(infile.read())
                    temp_file.unlink()  # Clean up temp file
            
        except Exception as exc:
            # Clean up temp files on error
            for temp_file in temp_files:
                try:
                    temp_file.unlink()
                except:
                    pass
            raise HTTPException(status_code=500, detail=f"Long document synthesis failed: {exc}")
    else:
        # Regular processing for shorter documents
        out_path = generate_filename()
        try:
            communicate = edge_tts.Communicate(extracted_text, voice, rate=rate, volume=volume, pitch=pitch)
            await communicate.save(str(out_path))
        except Exception as exc:
            raise HTTPException(status_code=500, detail=f"Synthesis failed: {exc}")

    # Redirect back to home with query param to show result
    url = request.url_for("index")
    redirect = str(url) + f"?file={out_path.name}"
    return RedirectResponse(redirect, status_code=303)


@app.get("/download/{filename}")
async def download(filename: str):
    safe_name = os.path.basename(filename)
    file_path = OUTPUT_DIR / safe_name
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(
        path=str(file_path),
        media_type="audio/mpeg",
        filename=safe_name,
    )


def _fetch_transcript_items_with_fallbacks(video_id: str) -> List[Dict[str, Any]]:
    """Try to fetch English transcript with multiple fallbacks, raising helpful errors."""
    # Simple retry loop for transient parsing/network issues
    last_exc: Optional[Exception] = None
    for _ in range(3):
        try:
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            # Try human English
            try:
                t = transcript_list.find_transcript(["en"])  # type: ignore[assignment]
                return t.fetch()  # type: ignore[no-any-return]
            except NoTranscriptFound:
                pass
            # Try auto-generated English
            try:
                t = transcript_list.find_generated_transcript(["en"])  # type: ignore[assignment]
                return t.fetch()  # type: ignore[no-any-return]
            except NoTranscriptFound:
                pass
            # Try translating available transcript to EN
            try:
                t = transcript_list.find_manually_created_transcript(transcript_list._translation_languages).translate("en")  # type: ignore[attr-defined]
                return t.fetch()  # type: ignore[no-any-return]
            except Exception as exc:  # noqa: BLE001
                last_exc = exc
                raise NoTranscriptFound(video_id)
        except (NoTranscriptFound, TranscriptsDisabled) as e:
            raise e
        except Exception as exc:  # noqa: BLE001
            # Likely parsing/network error (e.g., "no element found")
            last_exc = exc
            # brief delay without importing time: use a small busy wait via asyncio loop
            try:
                loop = asyncio.get_event_loop()
                loop.run_until_complete(asyncio.sleep(0.2))
            except RuntimeError:
                pass
    # After retries, surface a clearer message
    raise HTTPException(status_code=502, detail=f"YouTube response parse error or temporary block: {last_exc}")




