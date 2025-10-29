"""
Run the Edge TTS server with extended timeout settings for long documents.
"""
import uvicorn
import os

if __name__ == "__main__":
    # Run with extended timeouts for long document processing
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        timeout_keep_alive=7200,  # Keep connections alive for 2 hours
        timeout_graceful_shutdown=30,  # Graceful shutdown time
        log_level="info"
    )

