"""Transcribe audio/video files with faster-whisper and export TXT + SRT.

Usage: python transcribe.py lecture.mp3 --lang uz --model small
"""
import argparse, os

from faster_whisper import WhisperModel


def ts(t: float) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


def load(model="small", device="auto"):
    compute = "float16" if device == "cuda" else "int8"
    return WhisperModel(model, device=device, compute_type=compute)


def transcribe(model, path, lang=None):
    segments, info = model.transcribe(path, language=lang, vad_filter=True, beam_size=5)
    return list(segments), info


def to_srt(segments) -> str:
    return "\n".join(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n" for i, s in enumerate(segments, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio", nargs="+")
    ap.add_argument("--lang", default=None, help="uz, ru, en ... (auto-detect if omitted)")
    ap.add_argument("--model", default="small", help="tiny | base | small | medium | large-v3")
    ap.add_argument("--device", default="auto")
    ap.add_argument("--out", default="output")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    model = load(a.model, a.device)
    for path in a.audio:
        segs, info = transcribe(model, path, a.lang)
        base = os.path.join(a.out, os.path.splitext(os.path.basename(path))[0])
        open(base + ".txt", "w", encoding="utf-8").write(" ".join(s.text.strip() for s in segs))
        open(base + ".srt", "w", encoding="utf-8").write(to_srt(segs))
        print(f"{path}: language={info.language} ({info.language_probability:.2f}), {len(segs)} segments -> {base}.srt")


if __name__ == "__main__":
    main()
