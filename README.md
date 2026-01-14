# AutoSub 🎬 – Local End‑to‑End Subtitle Generator

## Overview

AutoSub is a **local, offline‑first CLI tool** that generates and embeds subtitles for videos using **OpenAI Whisper**, **ffmpeg**, and an **optional translation module**.

The project is designed with a **stable core pipeline** and **independent optional modules**, allowing users to enable only what they need.

AutoSub is optimized for **English transcription and translation**, which leverages Whisper’s native and most reliable capabilities. Multilingual translation beyond English is provided as an **experimental, best‑effort feature**.

---

## 🧠 Design Philosophy

* ✅ **Local execution** (no cloud dependency required)
* ✅ **Modular architecture** (each mode works independently)
* ✅ **Honest reliability guarantees**
* ⚠️ Multilingual translation is inherently unreliable and marked *experimental*

If you need rock‑solid subtitles, use the **English modes**. If you want to experiment or extend, the multilingual module is available.

---

## 🔧 Supported Modes

### 1️⃣ English Subtitles (Stable)

* Whisper transcription using `task="translate"`
* Output: English `.srt` file

```
Input video → Whisper → English SRT
```

**Output:**

* `<video>_eng.srt`

---

### 2️⃣ English Embedded Subtitles (Stable)

* Whisper transcription (`task="translate"`)
* English subtitles embedded into video using ffmpeg

```
Input video → Whisper → English SRT → Embedded MKV
```

**Output:**

* `<video>_eng.srt`
* `<video>_eng_embd.mkv`

---

### 3️⃣ Multilingual Embedded Subtitles (Experimental)

⚠️ **Best‑effort / Unstable**

* Whisper transcription using `task="transcribe"` (original language)
* Translation via Google Translate library
* Embeds:

  * original + translated subtitles **OR**
  * translated subtitles only (`--single_sub`)

```
Input video → Whisper (original) → Translate → Embed
```

**Output:**

* `<video>_orig.srt`
* `<video>_<lang>.srt`
* `<video>_<lang>_embd.mkv`

> ⚠️ Translation accuracy depends on language, segment length, and external translation behavior. Failures are expected for uncommon languages or long segments.

---

## 📂 Project Structure

```
SubtitleProject/
├── autoSub.py                  # CLI entry point
├── modules/
│   ├── autoSubGenSubs.py       # Module 1: English SRT (stable)
│   ├── autoSubEmbedSubs.py     # Module 2: English embedded subs (stable)
│   ├── autoSubEmbedSubsMulti.py# Module 3: Multilingual subs (experimental)
│   └── depsCheck.py            # Dependency & CUDA detection
├── run_autosub.bat             # Windows helper script
├── requirements.txt
├── Requirements(GPU).txt
├── README.md
└── LICENSE
```

---

## ✨ Features

* 🎤 Whisper‑based speech‑to‑text with timestamps
* 🌍 Optional multilingual subtitle generation
* 🎬 Subtitle embedding via ffmpeg (MKV container)
* ⚡ Automatic GPU / CPU detection
* 📊 Progress bar during transcription

---

## 🔧 Requirements

* **Python 3.10–3.11 recommended**
* **ffmpeg** installed and available in PATH
* CUDA‑compatible GPU optional (for faster inference)

---

## 🚀 Quick Start

Get English subtitles from a video in **one command**.

```bash
python autosub.py --input "MEDIA/video.webm" --mode eng_embed
```

**Output:**

* `video_eng.srt`
* `video_eng_embd.mkv`

> This is the most reliable and recommended mode.

---

## 📦 Installation

```bash
git clone https://github.com/Psi-Devs/SubtitleProject.git
cd SubtitleProject

python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### (Optional) GPU support

```bash
pip install -r Requirements(GPU).txt
```

---

## 🚀 Usage

### Generate English subtitles only (Stable)

```bash
python autosub.py --input "MEDIA/video.webm" --mode eng_srt
```

### Generate & embed English subtitles (Stable)

```bash
python autosub.py --input "MEDIA/video.webm" --mode eng_embed
```

### Specify output file

```bash
python autosub.py --input "E:/Media/input.webm" --mode eng_embed --output "D:/Subs/output.mkv"
```

---

## 🌍 Multilingual Subtitles (Experimental)

```bash
python autosub.py --input MEDIA/video.webm --mode multi_embed --lang fr
```

### Embed translated subtitles only

```bash
python autosub.py --input MEDIA/video.webm --mode multi_embed --lang hi --single_sub
```

### Custom output directory

```bash
python autosub.py --input "E:/Media/input.webm" --mode multi_embed --lang hi --outdir "D:/Subs"
```

> ⚠️ This mode relies on external translation behavior and may fail for long videos or uncommon languages.

---

## 🌐 Supported Language Codes (Google Translate)

Includes but not limited to:

* en, es, fr, de, it, pt, ru
* zh‑cn, zh‑tw, ja, ko, ar
* hi, bn, ta, te, ml, kn, mr

---

## ⚠️ Known Limitations

* Multilingual translation is **experimental**
* Translation quality varies by language
* Long subtitle segments may fail or degrade
* SRT is the only subtitle format supported

---

## 📄 License

MIT License

---

## 🤝 Contributions

Contributions are welcome.

* Core stability improvements
* Alternative local translation modules
* Subtitle format extensions

Please note: translation reliability is outside the scope of guaranteed support.

