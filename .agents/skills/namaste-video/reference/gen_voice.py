"""ElevenLabs TTS per dialogue turn, NORMAL speed (no atempo ever),
with character alignment for lip-sync. Key from project .env only."""
import json, os, sys, urllib.request, urllib.error

VOICES = {"KUMOD": "4BoDaQ6aygOP6fpsUmJe", "ROHIT": "35h4XgJYQYdHtGbOCg7x"}

def load_key(project_root):
    for line in open(os.path.join(project_root, ".env")):
        if line.startswith("ELEVENLABS_KEY="):
            return line.strip().split("=", 1)[1]
    raise SystemExit("ELEVENLABS_KEY not in .env")

def tts(key, speaker, text_with_tag):
    body = json.dumps({
        "text": text_with_tag,
        "model_id": "eleven_v4",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75,
                           "style": 0.35, "speed": 1.0},
    }).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICES[speaker]}/with-timestamps"
        "?output_format=mp3_44100_128",
        data=body, method="POST",
        headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        raise SystemExit(f"ElevenLabs HTTP {e.code} for {speaker}: {detail}")
