# Long Document Support (Up to 2 Hours)

## Overview

The application now supports generating audio files for documents that result in up to 2 hours of speech.

## Features Added

✅ **Dynamic Chunk Size**: Automatically adjusts chunk size based on document length
✅ **Per-Chunk Timeout**: Each chunk has a 5-minute timeout to prevent hanging
✅ **Progressive Retry**: If a chunk times out, it's retried with smaller chunks
✅ **Progress Logging**: See detailed progress in the server console
✅ **Extended Timeouts**: Server configured with 2-hour timeout for long documents

## How It Works

### Chunk Size Strategy

The system uses different chunk sizes based on document length:

- **Very Long (100+ minutes)**: 10,000 character chunks
- **Very Long (40-100 minutes)**: 8,000 character chunks  
- **Long (20-40 minutes)**: 6,000 character chunks
- **Regular Long (5-20 minutes)**: 5,000 character chunks

### Processing Flow

1. Document text is split into optimal chunks
2. Each chunk is processed with a 5-minute timeout
3. Progress is logged to console
4. If timeout occurs, the chunk is retried with smaller sub-chunks
5. All chunks are combined into final audio file
6. Temporary files are cleaned up automatically

## Running with Long Document Support

### Recommended Method

```bash
python run_server.py
```

This starts the server with:
- 2-hour connection timeout
- Extended keep-alive settings
- Proper async handling for long tasks

### Alternative Method

```bash
uvicorn app.main:app --reload --port 8000 --timeout-keep-alive 7200
```

## Tips for Long Documents

1. **Be Patient**: Processing 2 hours of speech can take 30-60 minutes
2. **Monitor Progress**: Watch the server console for progress updates
3. **Keep Connection Open**: Don't close the browser during processing
4. **Use Storytelling Preset**: Optimized settings for long-form content
5. **Upload Files**: For very long documents, use PDF/TXT upload instead of text input

## Troubleshooting

### "Timeout on reading data from socket"

**Solution**: Use the `run_server.py` script which has proper timeout settings.

### "Long document synthesis failed: Timeout"

**Solution**: The document might be too long. Try splitting it into smaller parts.

### Connection drops during processing

**Solution**: Ensure you're running with `--timeout-keep-alive 7200` flag.

## Example: Processing a Large Document

```
Server Logs:
Processing long document: 450,000 chars, using chunk size: 8000
Total chunks to process: 56
Processing chunk 1/56 (7,850 chars)
Completed chunk 1/56
Processing chunk 2/56 (7,920 chars)
Completed chunk 2/56
...
Starting to combine 56 audio chunks...
Combining chunk 1/56
Combining chunk 2/56
...
Long document synthesis completed: outputs/long-doc-20240101-120000-abc123.mp3
```

## Performance

- **Small documents (< 5 mins)**: Usually under 30 seconds
- **Medium documents (5-30 mins)**: Usually 1-10 minutes
- **Large documents (30-120 mins)**: Usually 10-60 minutes

Actual processing time depends on:
- Document length
- Voice selection
- Network speed to Microsoft Edge services
- Server resources

## Technical Details

- **Timeout per chunk**: 300 seconds (5 minutes)
- **Overall timeout**: 7200 seconds (2 hours)
- **Chunk combining**: Sequential with progress tracking
- **Error handling**: Automatic retry with smaller chunks
- **Memory management**: Automatic cleanup of temporary files

