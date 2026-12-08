# setup-shorts.ps1
# Pre-install for the video Short exercise (03-video-short).
#
# Default: installs ffmpeg only and creates C:\shorts.
# The instructor provides bengio mp4 + English SRT, so Python / faster-whisper
# are NOT needed for class. See the optional block at the bottom.
#
# How to run (in PowerShell, from the folder where this file is saved):
#   powershell -ExecutionPolicy Bypass -File .\setup-shorts.ps1
#
# [待講師確認] winget package IDs differ between articles
# (e.g. Gyan.FFmpeg vs yt-dlp.FFmpeg). Verify with `winget search ffmpeg`
# on a clean Windows machine before sending this script to students.

$ErrorActionPreference = "Stop"

Write-Host "== Step 1/3: install ffmpeg via winget =="
if (Get-Command ffmpeg -ErrorAction SilentlyContinue) {
    Write-Host "ffmpeg already installed, skipping."
} else {
    winget install -e --id Gyan.FFmpeg
}

Write-Host "== Step 2/3: create working folder C:\shorts =="
# Work in C:\shorts to avoid Chinese usernames and OneDrive-synced paths.
New-Item -ItemType Directory -Force C:\shorts | Out-Null
Write-Host "C:\shorts is ready."

Write-Host "== Step 3/3: smoke test =="
# Refresh PATH for this session so a fresh winget install is visible.
$env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" +
            [System.Environment]::GetEnvironmentVariable("Path", "User")

if (Get-Command ffmpeg -ErrorAction SilentlyContinue) {
    ffmpeg -version | Select-Object -First 1
    Write-Host "OK: ffmpeg works."
} else {
    Write-Host "ffmpeg not found yet. Close this window, open a NEW PowerShell, and run: ffmpeg -version"
    Write-Host "Still failing? See troubleshooting.md section 1 (PATH)."
}

$freeGb = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
Write-Host "Free space on C: $freeGb GB (need at least 5 GB)."

Write-Host ""
Write-Host "Done. Please close and reopen PowerShell and VS Code before class."

# ---------------------------------------------------------------------------
# OPTIONAL (not needed for class): make your own transcripts with faster-whisper.
# Only uncomment if you want to transcribe your own videos after class.
# The first run downloads a speech model (several hundred MB).
#
# winget install -e --id Python.Python.3.12
# py -3.12 -m pip install -U faster-whisper
# py -3.12 -c "import faster_whisper; print('faster-whisper OK')"
#
# OPTIONAL: only if you want to download your own YouTube material later
# (check the license first, see 03-video-short/license-check.md):
# winget install -e --id yt-dlp.yt-dlp
# winget install -e --id DenoLand.Deno
# ---------------------------------------------------------------------------
