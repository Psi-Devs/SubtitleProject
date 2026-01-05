import whisper
from tqdm import tqdm
from .depsCheck import get_device

def format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def generate_subtitles(input_file, srt_file):
    device = get_device()
    model = whisper.load_model("medium", device=device)
    result = model.transcribe(input_file, task="translate")  # force English
    with open(srt_file, "w", encoding="utf-8") as f:
        for i, seg in tqdm(enumerate(result["segments"], start=1),
                           total=len(result["segments"]), desc="Writing subs"):
            start = format_timestamp(seg["start"])
            end = format_timestamp(seg["end"])
            f.write(f"{i}\n{start} --> {end}\n{seg['text'].strip()}\n\n")
    return result["language"]  # return detected language code