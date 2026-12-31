"""Mix voice turns + beat-locked BGM (sidechain-ducked) + event SFX.
Loudnorm -16 LUFS, TP -4. Voice at natural speed, never time-stretched."""
import subprocess

def mix(video_in, voice, bgm_path, sfx, total, out_path):
    """voice: [(start_s, mp3)], sfx: [(start_s, wav_path, volume)]"""
    inputs, filters = [], []
    for i, (st, f) in enumerate(voice):
        inputs += ["-i", f]
        filters.append(f"[{i+1}]adelay={int(st*1000)}|{int(st*1000)}[v{i}]")
    filters.append("".join(f"[v{i}]" for i in range(len(voice))) +
                   f"amix=inputs={len(voice)}:normalize=0,asplit=2[voice][voicekey]")
    n = len(voice) + 1
    inputs += ["-i", bgm_path]
    filters.append(f"[{n}]volume=0.15[musicraw]")
    filters.append("[musicraw][voicekey]sidechaincompress="
                   "threshold=0.02:ratio=8:attack=40:release=350[music]")
    labels = ["[voice]", "[music]"]
    for j, (st, f, vol) in enumerate(sfx):
        inputs += ["-i", f]
        filters.append(f"[{n+1+j}]adelay={int(st*1000)}|{int(st*1000)},volume={vol}[s{j}]")
        labels.append(f"[s{j}]")
    filters.append("".join(labels) +
                   f"amix=inputs={len(labels)}:normalize=0,"
                   "loudnorm=I=-16:TP=-4:LRA=11[a]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", video_in, *inputs,
           "-filter_complex", ";".join(filters),
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
           "-b:a", "192k", "-t", str(total), out_path]
    subprocess.run(cmd, check=True)
    return out_path
