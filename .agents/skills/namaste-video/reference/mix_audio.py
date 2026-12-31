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
    filters.append(f"[{n}]volume=0.19[musicraw]")
    filters.append("[musicraw][voicekey]sidechaincompress="
                   "threshold=0.03:ratio=6:attack=60:release=500[music]")
    labels = ["[voice]", "[music]"]
    for j, (st, f, vol) in enumerate(sfx):
        inputs += ["-i", f]
        filters.append(f"[{n+1+j}]adelay={int(st*1000)}|{int(st*1000)},volume={vol}[s{j}]")
        labels.append(f"[s{j}]")
    filters.append("".join(labels) +
                   f"amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.45:level=false[a]")
    # pass 1: render mix to wav and measure loudness
    tmp = out_path + ".mix.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video_in, *inputs,
                    "-filter_complex", ";".join(filters),
                    "-map", "[a]", "-t", str(total), tmp], check=True)
    import json, re
    r = subprocess.run(["ffmpeg", "-i", tmp, "-af",
                        "loudnorm=I=-16:TP=-4.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr).group(0))
    print("loudnorm measured:", m["input_i"], "LUFS TP", m["input_tp"])
    ln = (f"loudnorm=I=-16:TP=-4.5:LRA=11:measured_I={m['input_i']}:"
          f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    # pass 2: apply measured loudnorm, mux with video
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video_in, "-i", tmp,
                    "-filter_complex", f"[1:a]{ln},volume=2.2dB,alimiter=limit=0.59:level=false[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-t", str(total), out_path], check=True)
    import os; os.remove(tmp)
    return out_path
