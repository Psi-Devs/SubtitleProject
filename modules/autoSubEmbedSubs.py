import os
import subprocess
import whisper
from tqdm import tqdm
from .depsCheck import get_device


def format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

def generate_translated_subtitles(input_file, srt_file):
    device = get_device()
    model = whisper.load_model("medium", device=device)
    result = model.transcribe(input_file, task="translate")  # force English
    with open(srt_file, "w", encoding="utf-8") as f:
        for i, seg in tqdm(enumerate(result["segments"], start=1),
                           total=len(result["segments"]), desc="Writing eng subs"):
            start = format_timestamp(seg["start"])
            end = format_timestamp(seg["end"])
            f.write(f"{i}\n{start} --> {end}\n{seg['text'].strip()}\n\n")

def embed_english(input_file, output_file, outdir=None):
    # ✅ Fix naming scheme here

    outdir = os.path.dirname(output_file)
    base, _ = os.path.splitext(os.path.basename(input_file))
    _, ext = os.path.splitext(output_file)


    eng_srt  = os.path.join(outdir, f"{base}_eng.srt")
    final    = os.path.join(outdir, f"{base}_eng_embd{ext}")

    # Step 1: Generate English subtitles directly
    generate_translated_subtitles(input_file, eng_srt)

    # Step 2: Embed only English subs
    subprocess.run([
        "ffmpeg", "-y",
        "-i", input_file, "-i", eng_srt,
        "-map", "0:v", "-map", "0:a", "-map", "1:s",
        "-c:v", "copy", "-c:a", "copy", "-c:s", "srt",
        "-metadata:s:s:0", "language=en",
        final
    ], check=True)