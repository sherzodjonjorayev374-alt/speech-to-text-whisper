"""Gradio UI: record or upload audio, get text + downloadable subtitles."""
import tempfile

import gradio as gr

from transcribe import load, to_srt, transcribe

MODEL = load("small")
LANGS = {"Auto": None, "O'zbek": "uz", "Русский": "ru", "English": "en", "Türkçe": "tr"}


def run(audio, lang):
    if not audio:
        return "", None
    segs, info = transcribe(MODEL, audio, LANGS[lang])
    srt = tempfile.NamedTemporaryFile(delete=False, suffix=".srt", mode="w", encoding="utf-8")
    srt.write(to_srt(segs))
    srt.close()
    text = " ".join(s.text.strip() for s in segs)
    return f"[{info.language}] {text}", srt.name


gr.Interface(
    run,
    [gr.Audio(sources=["microphone", "upload"], type="filepath"), gr.Dropdown(list(LANGS), value="Auto", label="Language")],
    [gr.Textbox(label="Transcript", lines=10), gr.File(label="Subtitles (.srt)")],
    title="🎙️ Speech to Text",
).launch()
