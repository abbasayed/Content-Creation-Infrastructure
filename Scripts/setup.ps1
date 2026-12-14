$ErrorActionPreference = "Stop"

Write-Host "Preparing the open-source content workspace..."

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "Python is required. Install Python, reopen PowerShell, and run this script again."
}

if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install moviepy openai-whisper rembg opencv-python ffmpeg-python pydub

Write-Host "Setup completed. Use .\.venv\Scripts\python.exe for project scripts."
