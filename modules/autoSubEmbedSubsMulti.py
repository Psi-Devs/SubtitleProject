import os
import subprocess
from tqdm import tqdm
import whisper
from googletrans import Translator
from .depsCheck import get_device

def format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

# Local transcription function (original language)
def generate_original_subtitles(input_file, srt_file):
    device = get_device()
    model = whisper.load_model("medium", device=device)
    result = model.transcribe(input_file, task="transcribe")  # keep original language
    with open(srt_file, "w", encoding="utf-8") as f:
        for i, seg in tqdm(enumerate(result["segments"], start=1),
                           total=len(result["segments"]), desc="Writing orig subs"):
            start = format_timestamp(seg["start"])
            end = format_timestamp(seg["end"])
            f.write(f"{i}\n{start} --> {end}\n{seg['text'].strip()}\n\n")
    return result["language"]

def embed_multilang(input_file, output_file, lang, single_sub=False, outdir=None):
    # Always derive base name from input video
    base, _ = os.path.splitext(os.path.basename(input_file))
    _, ext = os.path.splitext(output_file)

    # Decide target directory
    target_dir = outdir or os.path.dirname(output_file) or "."

    # Step 1: Generate original subs
    orig_srt = os.path.join(target_dir, f"{base}_orig.srt")
    orig_lang = generate_original_subtitles(input_file, orig_srt)

    # Step 2: Translate original subs into target language
    translated_file = os.path.join(target_dir, f"{base}_{lang}.srt")
    translator = Translator()
    with open(orig_srt, "r", encoding="utf-8") as f_in, open(translated_file, "w", encoding="utf-8") as f_out:
        block = []
        for line in f_in:
            if line.strip() == "":
                if block:
                    idx, time, *text_lines = block
                    text = " ".join(text_lines)
                    translated = translator.translate(text, dest=lang).text
                    f_out.write(f"{idx}\n{time}\n{translated}\n\n")
                    block = []
            else:
                block.append(line.strip())

    # Step 3: Embed subtitles
    final = os.path.join(target_dir, f"{base}_{lang}_embd{ext}")

    if single_sub:
        # Only target language
        subprocess.run([
            "ffmpeg", "-y",
            "-i", input_file, "-i", translated_file,
            "-map", "0:v", "-map", "0:a", "-map", "1:s",
            "-c:v", "copy", "-c:a", "copy", "-c:s", "srt",
            "-metadata:s:s:0", f"language={lang}",
            final
        ], check=True)
    else:
        # Both original + target
        subprocess.run([
            "ffmpeg", "-y",
            "-i", input_file, "-i", orig_srt, "-i", translated_file,
            "-map", "0:v", "-map", "0:a", "-map", "1:s", "-map", "2:s",
            "-c:v", "copy", "-c:a", "copy", "-c:s", "srt",
            "-metadata:s:s:0", f"language={orig_lang}",
            "-metadata:s:s:1", f"language={lang}",
            final
        ], check=True)