Run the Edge TTS Web App

1) Create venv (recommended)

```bash
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
```

2) Install

```bash
pip install -r requirements.txt
pip install -e .
```

3) Start server

```bash
uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000


