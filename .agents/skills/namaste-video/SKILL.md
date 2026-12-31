---
name: namaste-video
description: Locked production system for Namaste Apps 60-day YouTube series videos — 2-character (Kumod + Rohit) Hinglish story Q&A, 100% code visuals, ElevenLabs voiceover at normal speed, alignment lip-sync, beat-locked code-composed BGM, event-matched CC0 SFX. Use for every daily video, Short, thumbnail and metadata in this workspace.
---

# Namaste Video — Locked Skill (2026-12-31, approved by Kumod from demo v7)

Source of truth for content: `60-days-roadmap.md`. Pipeline/gates: `WORKFLOW.md`.
Reference implementation: `reference/` in this folder
(`namaste_lib.py` character/props/captions, `make_bgm.py` beat-locked
BGM composer, `mix_audio.py` voice+BGM+SFX mixer, `gen_voice.py` ElevenLabs
TTS with alignment). Demo that locked this style: `productions/demo-20s/`
(v7, 21.7s vertical).

## Non-negotiables

1. **Format:** 5–7 min main video (1920×1080; 1280×720 render upscaled
   acceptable), 2 characters — Kumod (director/teacher, blue shirt, beard) +
   Rohit (non-tech salon owner, orange shirt) — story form, curiosity Q&A in
   Hinglish. Every concept opens with Rohit's question.
2. **Visuals 100% code.** No image/video model, ever (eats Muse credits).
   PIL/Remotion/HTML animation + real screen recording only.
3. **ElevenLabs ONLY for voiceover.** Music/SFX never from ElevenLabs.
   SFX: CC0 library `.agents/skills/editing-videos/library`. BGM:
   code-composed, beat-locked (below).
4. **Voice speed normal.** No `atempo` speedup, no speed >1.0. Demo felt
   sped-up at 1.12× — Kumod explicitly rejected that (2026-12-31).
   Voices: Kumod = Raghav `4BoDaQ6aygOP6fpsUmJe`, Rohit =
   `35h4XgJYQYdHtGbOCg7x`, model `eleven_v4`, one expressive tag per turn
   (`[worried]`, `[curious]`, `[surprised]`, `[calm]`, `[confident]`,
   `[warmly]`). API key only in project `.env` (`ELEVENLABS_KEY`, TTS-only
   permission); never print/log/commit it.
5. **No shot longer than 2 seconds.** Cut every ~1.4–1.9s: speaker close-up,
   two-shot, listener reaction, prop insert (diary/phone/calendar/app/
   ledger/clapper), scene card. Punch-in zoom on each cut.
6. **NO kinetic/top phrase text (Kumod, 2026-12-31).** The kinetic hero
   phrase + header chip were REMOVED — with bottom captions they read as
   two captions ("why two captions? top captions ko remove kro"). Single
   bottom caption only. No text overlays except bottom captions and
   in-scene prop text (phone UI, scene cards, end-card title, salon sign).
   Energy comes from cuts, gestures, props and BGM accents. Fill the frame:
   characters/props larger and higher so shots don't feel empty.
   **Solid-color text cards (Kumod, 2026-12-31):** "Jab bhi important text
   aayega aur character ka need nahi ho, to us time solid color pe text
   likhna without caption." When an important line/concept lands and the
   character isn't needed, cut to a full-frame SOLID COLOR background
   (brand palette: deep green / dark / deep orange / deep blue by beat
   mood) with the key phrase large, clean and centered — and NO bottom
   caption during those shots. Character shots keep the bottom synced
   caption only, no top text. Card timing comes from alignment word
   timestamps of the key phrase (split shots at phrase boundaries, snap to
   nearby cut within ~0.45s), card max ~6s, shot cuts still ≤2s with BGM
   accent + soft panel SFX on card entrance. Phrase short enough to read
   in the shot; split long phrases across consecutive cards.
7. **Minimal captions, no big box.** One small bottom line, 4-word chunks,
   spoken word highlighted yellow, speaker-colour dot. Captions display in
   written form ("5 baje", "₹5,000") even when TTS text is spoken-form
   ("paanch baje"); word highlight timing comes from alignment word-start
   timestamps, never proportional guessing. Caption sync rules (measured
   Day 2, 2026-12-31): alignment timestamps are absolute in the raw turn mp3
   (no trim offset; voice placement in mix is exact), but alignment word
   starts average ~36ms AFTER actual audio onset — lead the highlight by
   ~80ms so it lands with the sound. Chunks must be STABLE fixed 4-word
   groups (chunk changes every 4 words); a sliding window that shifts every
   word reads as out-of-sync even when timings are right. Drop standalone
   punctuation tokens ("—") from caption words AND their timings, or the
   highlight sits on a dash during pauses. Verify sync by measuring audio
   silence-resumption onsets vs alignment word starts (target delta <100ms)
   and cross-correlating voice turns against the final mix.
8. **Characters act:** expression eyebrows (worried/surprised/happy), pupil
   look direction, blink, sweat drops, pink cheeks; body lean, breathing,
   walk leg-swing; elbow-joint arms with fingers; per-shot gestures (point,
   stop-palm, shrug, both-hands-up, thumbs-up, wave, talk).
9. **Lip-sync from alignment, not guesswork.** ElevenLabs character
   timestamps → mouth shape per letter (a/e/o/i/u/b/m/p/f/v distinct, teeth +
   tongue). Only the speaker's mouth moves.
10. **BGM beat-locked precisely.** Music composed in code so every shot cut
    lands exactly on a musical accent (kick+bass+chord), 2 beats per shot,
    arpeggio+shaker on the grid. Problem section minor key, solution major
    key, clap accents on key beats, final chord ring-out. A library track
    played underneath is NOT sync. Music sidechain-ducked under voice.
11. **SFX matched to on-screen events, with density** — diary→page-turn,
    phone→ring, stamp→thud, clapper→snap, QR→beep, wrong thing→error buzz,
    tick on counters, pop on chips/rows, panel-expand on cards, check-mark
    on ✓/confirm, question sting on curiosity beats, soft tick on shot cuts
    (every other shot, varied, very low volume), slide tick on
    speaker changes, riser into major-key lift. A 5–7 min video needs
    ~90–120 events; ~13 is too sparse (Kumod, 2026-12-31). Random
    whoosh/pop is banned; every SFX stays under voice.
12. **Loudness:** -16 LUFS integrated, true peak below -4 dBFS, measured on
    export. Use two-pass loudnorm (measure mix, then linear apply with
    TP=-4.5); single-pass undershoots (~-17.6 LUFS). BGM present in gaps,
    sidechain ducking smooth (ratio ~6, release ~500ms, no pumping).
13. **Content honesty:** public identity MTech AI, IIT Patna only (no remote
    job/SDE/Exec). Verified numbers only. "6 apps" branding (QuickBill is a
    secret 7th app — never mention). ₹5,000 max total budget, teaching free,
    money only on live-build day (₹2,500–5,000 coding-AI subscription).
    Swift process almost same but Mac required. No Play Store approval
    guarantee (12 testers / 14 days closed testing). Production apps only,
    no toy apps. Native Kotlin main build.

## Production layout

```text
productions/day-NN/
├── script.md        # parsed dialogue (speakers, spoken text)
├── credits.md       # ElevenLabs characters ledger + SFX/BGM credits
├── metadata.md      # title, description, pinned comment, tags
├── voice/           # turnNN-speaker.mp3 + turnNN-alignment.json
├── scenes/          # timeline.json, bgm.wav, stills, contact sheet
└── out/             # dayNN-youtube.mp4, thumbnail.png
```

`productions/` and `.env` are gitignored. This skill folder is the only
`.agents/skills/` folder committed to the public repo.

## Pipeline

1. Parse script dialogue from roadmap (strip `*(stage directions)*` and bold
   markers; convert numerals/₹ to spoken Hinglish for TTS, keep captions
   readable).
2. TTS per dialogue turn at normal speed with alignment
   (`reference/gen_voice.py`); ledger characters in `credits.md`. On
   credit/quota error: stop and report exactly where.
3. Build timeline: turns back-to-back with ~0.35s gaps; split into ≤2s
   shots; assign shot type + expression/gesture per shot (no kinetic phrase).
4. Render frames in parallel chunks (PIL), encode 24fps, upscale to
   1920×1080 if rendered at 720p.
5. Compose BGM beat-locked to the shot cuts (`reference/make_bgm.py`).
6. Mix voice + ducked BGM + event SFX, loudnorm (`reference/mix_audio.py`).
7. Thumbnail (≤3 words, one expression), metadata from roadmap.
8. QA checklist below, contact sheet of stills, update `workflow/state.csv`.

## QA checklist (every video)

- [ ] Duration 5–7 min; no shot >2s; NO top/kinetic text; important-text beats = solid-color card WITHOUT caption, character shots = bottom caption only
- [ ] Voice normal speed, both voices distinct, no clipped words
- [ ] Lip-sync only on speaker; captions synced, word highlight correct
- [ ] BGM accent on every cut; music never drowns dialogue
- [ ] Every SFX matches something on screen; credits file present
- [ ] Numbers/dates match roadmap; ₹5,000/free/Mac lines exact
- [ ] No remote-job/SDE mention; no QuickBill; "6 apps" intact
- [ ] -16 LUFS, TP < -4 dBFS measured; thumbnail readable at mobile size
- [ ] **Gate 2: Kumod approves final video before ANY publish/upload.**
      Publish only via browser at human pace (cursor moving, hover, slow
      clicks), playlist "60 Days — AI Se Production App".
