<h1 align="center">🎙️ Speech-to-Text (Whisper)</h1>
<p align="center">
  <img src="https://img.shields.io/badge/faster--whisper-CTranslate2-412991?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Languages-99-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
</p>

<p align="center">Turn lectures, interviews and voice messages into text and subtitles — including <b>Uzbek</b>.</p>

## ✨ Features
- 🌍 99 languages, auto language detection
- ⚡ faster-whisper (CTranslate2): fast on CPU with int8, GPU with float16
- 🔇 Voice-activity filter skips silence
- 🎬 Exports `.txt` and `.srt` subtitles
- 🌐 Web UI with microphone recording

## 🚀 Usage
```bash
pip install -r requirements.txt
python transcribe.py interview.mp3 --lang uz --model small
python app.py                     # web UI
```
Bigger models (`medium`, `large-v3`) are more accurate for Uzbek, at the cost of speed. Audio decoding uses FFmpeg via PyAV (bundled).

## 📄 License
MIT © Sherzodjon Jorayev
