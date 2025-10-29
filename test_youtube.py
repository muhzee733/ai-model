#!/usr/bin/env python3
"""
Test script for YouTube transcript extraction using yt-dlp and Whisper
"""

import asyncio
from app.main import extract_youtube_transcript, extract_video_id

async def test_youtube_url():
    """Test the YouTube URL extraction"""
    url = "https://www.youtube.com/watch?v=o17CJMSPk_o"
    
    print("=" * 60)
    print(f"Testing YouTube URL: {url}")
    print("=" * 60)
    
    # Extract video ID
    video_id = extract_video_id(url)
    print(f"\n[OK] Extracted Video ID: {video_id}")
    
    if not video_id:
        print("[ERROR] Failed to extract video ID from URL")
        return
    
    print("\n[INFO] Starting transcript extraction...")
    print("   This may take 2-3 minutes on first run (downloads AI model)")
    print("   Please be patient...\n")
    
    try:
        # Extract transcript
        text = await extract_youtube_transcript(url)
        
        print("\n" + "=" * 60)
        print("[SUCCESS] Transcript extracted!")
        print("=" * 60)
        print(f"\nText length: {len(text)} characters")
        print(f"Word count: {len(text.split())} words")
        print(f"\nFirst 500 characters:\n{'-'*60}")
        print(text[:500])
        print(f"\n{'-'*60}")
        
    except Exception as e:
        print(f"\n[ERROR] {str(e)}")
        print(f"Error type: {type(e).__name__}")

if __name__ == "__main__":
    asyncio.run(test_youtube_url())

