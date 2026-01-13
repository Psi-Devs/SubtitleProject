# AutoSub 🎬 – End-to-End Subtitle Generator

## Overview
AutoSub is a Python-based CLI tool that automatically generates and embeds subtitles for videos using [Whisper](https://github.com/openai/whisper), `ffmpeg`, and `googletrans`.

It supports three modes:

1. **English Subtitles (.srt only)**  
   - Whisper transcription with `task="translate"` → English `.srt` file.

2. **English Embedded Subtitles**  
   - Whisper transcription with `task="translate"` → English `.srt` → embedded into video.  
   - Output: `<video>_eng.srt`, `<video>_eng_embd.mkv`.

3. **Multilingual Embedded Subtitles**  
   - Whisper transcription with `task="transcribe"` → original `.srt`.  
   - Translated into target language via Google Translate.  
   - Embedded into video with both original + target OR only target (using `--single_sub`).  
   - Output: `<video>_orig.srt`, `<video>_<lang>.srt`, `<video>_<lang>_embd.mkv`.

The tool automatically checks for dependencies and detects whether a CUDA GPU is available.  
If CUDA is present, Whisper runs on GPU; otherwise, it falls back to CPU.

---

## 📂 Project Structure

SubtitleProject/
├── autoSub.py                  # CLI entry point
├── modules/
│   ├── __init__.py
│   ├── autoSubGenSubs.py       # Whisper → English .srt only (Module 1)
│   ├── autoSubEmbedSubs.py     # Whisper → English .srt → embed (Module 2)
│   ├── autoSubEmbedSubsMulti.py# Whisper → original .srt → translate → embed (Module 3)
│   └── depsCheck.py            # Dependency + CUDA check
├── run_autosub.bat             # Activates venv + runs autosub.py
├── requirements.txt            # Dependencies
├── README.md                   # Documentation
└── LICENSE                     # MIT license



---

## ✨ Features
- 🎤 **Transcription**: Converts speech to text with timestamps using Whisper.
- 🌍 **Translation**: Supports multilingual subtitles via Google Translate.
- 🎬 **Embedding**: Muxes subtitles directly into the video file using ffmpeg.
- ⚡ **GPU/CPU Auto-detection**: Runs on CUDA GPU if available, otherwise CPU.
- 📊 **Progress Bar**: Real-time progress display during subtitle generation.

---

## 🔧 Requirements
- **Python 3.10–3.11 recommended** (newer versions may not support all ML libraries reliably).
- [ffmpeg](https://ffmpeg.org/download.html) installed and available in PATH.
- Dependencies (install via `requirements.txt`):
  ```bash
  pip install -r requirements.txt


## Usage
git clone https://github.com/yourusername/autosub.git
cd autosub

python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # Linux/Mac

## Install dependencies based on your Hardware 
```
pip install -r requirements.txt
pip install -r Requirements(GPU).txt
```

## Run autoSub module 1 and 2 stable and generate eng subs
```
`python autosub.py --input "MEDIA/video.webm" --mode eng_srt`
# → video.srt

`python autosub.py --input "MEDIA/video.webm" --mode eng_embed`
# → video_eng.srt, video_eng_embd.mkv

# select output location
`python autosub.py --input "E:\Media\input.webm" --mode eng_embed --output "D:\Subs\output.mkv`
# → video_eng.srt, video_eng_embd.mkv 
```

## Run autoSub module 3 unstable due to the use of google translate liberary but not consistant

# 🌍 Language Codes for AutoSub (Google Translate)

## Top 25 Common Languages
- en → English
- es → Spanish
- fr → French
- de → German
- it → Italian
- pt → Portuguese
- ru → Russian
- zh-cn → Chinese (Simplified)
- zh-tw → Chinese (Traditional)
- ja → Japanese
- ko → Korean
- ar → Arabic
- hi → Hindi
- bn → Bengali
- ur → Urdu
- tr → Turkish
- fa → Persian (Farsi)
- nl → Dutch
- pl → Polish
- sv → Swedish
- no → Norwegian
- da → Danish
- fi → Finnish
- el → Greek
- he → Hebrew

## 🇮🇳 7 Indian Regional Languages
- hi → Hindi
- bn → Bengali
- ta → Tamil
- te → Telugu
- ml → Malayalam
- kn → Kannada
- mr → Marathi

---

## 🚀 How to Run with Any Language 

### Example 1: Embed French subtitles (both original + French)
```bash
python autosub.py --input MEDIA/video.webm --mode multi_embed --lang fr
# → video_orig.srt, video_fr.srt, video_fr_embd.mkv

python autosub.py --input MEDIA/video.webm --mode multi_embed --lang hi --single_sub
# → video_hi.srt, video_hi_embd.mkv

# Save outputs to a custom folder
python autosub.py --input "E:/Media/input.webm" --mode multi_embed --lang hi --outdir "D:/Subs"
# → D:/Subs/input_orig.srt, input_hi.srt, input_hi_embd.mkv

# Note: --output changes the final video filename only.
# Use --outdir to control where all files (.srt + .mkv) are saved.
