# Daily Video Workflow — 60 Days Roadmap Se End-To-End Video

Ye is workspace ka dedicated production workflow hai. Har din roadmap ka ek Day
input hoga, aur output hoga: ek 5–7 minute ka main video, ek Short, thumbnail,
title/description/pinned comment — review ke liye ready. Publish sirf Kumod ke
approval ke baad hoga.

Source of truth: [`60-days-roadmap.md`](60-days-roadmap.md). Roadmap se bahar
ka koi vaada, number ya date video me nahi jayegi.

## Skills — kaun kya karega

| Stage | Skill | Kaam |
|---|---|---|
| Script + directing | `cinematic-director` | Beat sheet, 2-character story script, shot list, blocking, continuity |
| Cinematic promo shots | `video-shotcraft` | Shot recipe cards, Remotion product shots, beat sync |
| Motion graphics | `motion-broll`, `explainer-*` | Explainer scenes, kinetic type, B-roll cutaways |
| Edit judgment | `editing-videos` | Pacing, cuts, captions, audio, color, thumbnail/title, CC0 sounds/graphics |
| Sound pass | `sound-effects` | Beat-aligned CC0 SFX, LUFS check, credits file |
| **Locked video system** | **`namaste-video`** | **Kumod-approved (2026-12-31) end-to-end system: character/expression/lip-sync, ≤2s shots, kinetic+captions, beat-locked BGM, event SFX, normal-speed voice. Reference code in the skill folder; this is the only skill committed to the repo** |

Skills `.agents/skills/` me local hain (public repo me nahi). Antigravity
project: **Youtube Blueprint**.

## Non-negotiable rules (har video me)

1. **Format:** 5–7 minute, 2 characters — Kumod (Director) + Rohit (non-tech
   salon owner) — story form, curiosity-driven Q&A. Har concept ek sawaal se
   khulega.
2. **Native only:** Android = Kotlin main build. Swift ka process almost same
   hai, lekin uske liye Mac chahiye — ye baat jab iOS aaye tab saaf bolni hai.
3. **Production app only, no toy apps.** Har video me ek production rule
   viewer ko ghar le jana hai.
4. **Paisa bilkul saaf:** ₹5,000 maximum total budget (building, launching,
   testing, initial AI bills). Teaching free hai. Series ke dauraan paisa
   nahi chahiye; live build wale din ₹2,500–5,000 max coding-AI subscription
   ke liye. Zero se start possible hai lekin time zyada + quality compromise;
   goal hai quality se no compromise.
5. **Public identity:** sirf MTech AI, IIT Patna. Remote job / SDE / Exec
   details kabhi nahi.
6. **Sach wale numbers:** downloads, subscribers, dates — jo verified hai
   wahi bolega. Play Store approval ki guarantee kabhi nahi (12 testers /
   14 din closed testing wala sach jab relevant ho).
7. **Scene har 2 second ke andar badlega.** Ek hi shot 2 second se zyada
   nahi rukega — close-up, cutaway, UI zoom, calendar, stamp, reaction,
   aise chhote shots se pace tez rahega (demo v3: 21.7s me 15 shots).
8. **ElevenLabs sirf voiceover ke liye.** Music aur SFX hamesha open-source /
   CC0 (editing-videos library, sound-effects library, Freesound CC0) —
   ElevenLabs se music/SFX kabhi nahi.

## Voiceover — ElevenLabs

- API key `.env` me rahegi (`.env.example` dekho). **Key kabhi commit nahi
  hogi, chat me nahi aayegi, public repo me nahi jayegi.**
- Kumod ki voice: Raghav (`4BoDaQ6aygOP6fpsUmJe`), Eleven v4 expressive tags.
- Rohit ki voice: `35h4XgJYQYdHtGbOCg7x` (demo se lock, 2026-12-31).
- **Voice speed hamesha normal (1.0).** `atempo` speedup kabhi nahi — demo
  1.12× sped-up laga tha, Kumod ne mana kiya (2026-12-31).
- Har character ki lines alag generate hongi, timestamps ke saath, taaki
  captions aur cuts word-level pe sync hon
  (`editing-videos/recipes/narrated-screen-tutorial/` ka gen-voice template
  yahi karta hai).

### Credit hisaab — Day 1 se pehle decide karna hai

Ek 6-minute script ≈ 900 words ≈ 5,500 characters. Eleven v4 API pe
1 credit/character lagta hai.

- 30 din × 5,500 = **~165,000 characters/mahina** (retakes alag)
- Starter plan: 30,000 credits/mahina (API pe ~75,000 v4 characters tak) —
  **daily series ke liye kaafi nahi hai**
- Creator plan ($22/mahina): API pe ~275,000 v4 characters — ek mahina
  aaram se chalega
- Turbo/Flash model aadhe credits leta hai, lekin expressive quality kam hai

Teen raaste hain, Kumod choose karega:

- **A. Creator upgrade** — dono voices ElevenLabs, sabse simple
- **B. Kumod apni asli awaaz record kare, sirf Rohit TTS** — credits ~40%
  reh jayenge, authenticity sabse zyada
- **C. Turbo model** — sasta, lekin v4 wali expressiveness nahi

Workflow har din `productions/day-NN/credits.md` me characters + credits ka
ledger rakhega. Ledger budget se bahar jaye toh agla video rukega, pehle
Kumod ko bataya jayega.

## Daily pipeline (ek din = ek video)

Har din ka kaam `productions/day-NN/` folder me hoga (local, gitignore me —
badi media files public repo me nahi jayengi).

### Stage 0 — Input lock (10 min)
- Roadmap se Day N ke ingredients uthao: title, hook, concept, AI demo,
  production rule, homework.
- Pichhle din ke comments/homework se ek real sawaal uthao — Rohit ka pehla
  sawaal wahi hoga, agar relevant hai.
- Output: `brief.md` — ek line me video ka vaada, ek line me production rule.

### Stage 1 — Script (cinematic-director)
- Beat sheet → 2-character story script, 800–950 spoken words (5–7 minute).
- Hook pehle 30 second me: Rohit ki real problem, koi intro music nahi.
- Har technical shabd pehli baar aane par Rohit poochhega "matlab?" — jawab
  ek line me, example ke saath.
- End: homework + kal ka tease + subscribe/playlist CTA.
- Output: `script.md` (dialogue, timestamps ke target ke saath),
  `shot-list.md`.
- **Gate 1:** Kumod script approve kare tabhi voiceover generate hoga
  (credits bachane ke liye ye gate zaroori hai).

### Stage 2 — Voiceover (ElevenLabs)
- Kumod aur Rohit ki lines alag-alag, timestamps ke saath generate karo.
- Numbers, acronyms aur English terms ki pronunciation pehle check karo
  (Kotlin, API, database jaise shabd script me phonetic note ke saath).
- Output: `voice/kumod.mp3`, `voice/rohit.mp3`, `voice/alignment.json`,
  `credits.md` update.

### Stage 3 — Visuals (video-shotcraft + motion-graphics)
- Shot list ke hisaab se scenes: salon story scenes, phone/UI close-ups,
  blueprint/diagram scenes, code screen (bada font, ek concept ek screen).
- Explainer scenes `explainer-*` / `motion-broll` se; cinematic product
  shots `video-shotcraft` ke shot cards se.
- Screen recording jahan demo hai: asli app/Antigravity screen, demo data,
  koi personal data nahi.
- Render: Remotion/HTML engine, 1920×1080 main video. Is VM pe
  `--concurrency=1` rakho.
- Character animation code se: expression ke hisaab se eyebrows, aankhon ki
  direction, blink, paseena/gulaabi gaal; body lean, saans (breathing),
  chalte waqt pairon ka swing; kohni (elbow) wale haath aur har shot ka
  gesture — point, stop palm, shrug, dono haath upar, thumbs-up, wave.
- Lip-sync andaz se nahi: ElevenLabs ke character-alignment timestamps se
  har akshar par munh ki shape (a/e/o/i/u/b/m/p alag), daant aur jeebh ke
  saath. Jo bol raha hai sirf usi ka munh hilega.
- Output: `scenes/` ke rendered clips.

### Stage 4 — Edit (editing-videos + sound-effects)
- Voiceover timeline pe scenes bithao; cuts beat aur sawaal-jawab ke
  natural pause pe.
- Captions: bada box nahi. Neeche ek chhoti line, 4 shabdon ke chunk me,
  jo shabd bola ja raha hai woh highlight. Screen ka hero motion graphic
  hoga — har shot me ek bada kinetic phrase jo bounce karke aaye, underline
  sweep ke saath (jaise "SYSTEM!", "60 DIN", "DIRECTOR BANO"), taaki bina
  awaaz ke bhi baat samajh aaye. Sajawat wala motion nahi, matlab wala motion.
- SFX sirf CC0 library se, aur har SFX screen par dikhne wali cheez se
  match karega — diary par page-turn, phone par ring, stamp par thud,
  clapper par snap, QR par beep, galat cheez par buzz. Random whoosh/pop
  nahi chalega.
- BGM beat-locked hoga: music code me compose hoga taaki har shot cut
  exactly ek musical accent (kick+bass+chord) par pade, har shot me 2 beats,
  problem section minor key me aur solution section major key me. Library
  track ko andaz se neeche chalana sync nahi kehlata. Music voice ke neeche
  sidechain-duck hoga taaki dialogue kabhi dabe nahi.
  `CREDITS.txt` har video ke saath.
- Loudness: -16 LUFS, true peak -4 dBFS se neeche, export pe measure karke.
- Output: `out/day-NN-main.mp4`.

### Stage 5 — Short + thumbnail + metadata
- Short: main video ka sabse tez 30–45 second ka hook hissa, 1080×1920,
  captions burned-in, end me "poora video channel pe" CTA.
- Thumbnail: ek chehra/expression, 3 shabdon se zyada text nahi, mobile pe
  padhne layak. `editing-videos` ke thumbnail rules follow karo.
- Title, description (roadmap link, homework, credits), pinned comment
  (homework ka sawaal), tags.
- Output: `out/day-NN-short.mp4`, `thumbnail.png`, `metadata.md`.

### Stage 6 — QA (publish se pehle, har baar)
- [ ] Script ke saare numbers/dates roadmap se match karte hain
- [ ] ₹5,000 / free teaching / Mac wali baat jahan aayi, sahi boli gayi
- [ ] Koi remote-job/SDE/Exec mention nahi
- [ ] Dono voices saaf alag sunai de rahi hain, koi shabd kata nahi
- [ ] Captions voice se sync hain, spelling Hinglish ke hisaab se sahi
- [ ] Koi personal data, API key, notification screen pe nahi dikha
- [ ] SFX/BGM credits file ready hai
- [ ] Thumbnail mobile size pe padh sakte hain
- [ ] Video 5–7 minute ke andar hai, Short 60 second ke andar
- **Gate 2:** Kumod final video dekhe aur approve kare tabhi publish hoga.

### Stage 7 — Publish (browser se, human pace pe)
- YouTube Studio browser me khulega — cursor move karke, hover karke, slow
  clicks. Automation jaisa behaviour bilkul nahi.
- Main video + Short upload, metadata paste, thumbnail lagao, pinned
  comment post karo, playlist "60 Days — AI Se Production App" me add karo.
- Upload-Post API use nahi hoga jab tak Kumod alag se na bole.
- Output: `published.md` — dono URLs, publish time.

### Stage 8 — Loop band karo
- `workflow/state.csv` me Day N ki row update: script/voice/render/publish
  status, credits used, URLs.
- Kal ke Day ke ingredients pehle se nikaal ke rakho (buffer: hamesha ek din
  aage ka script ready rakhne ki koshish).
- Hafte me ek baar: views, retention, comments ka review — kaunsa hook chala,
  kaunsa nahi; seekh agle hafte ke scripts me.


### Fully code — koi video/image model nahi
Kumod ka faisla (2026-12-31): saara visual code se banega — Remotion,
motion-graphics, HTML/CSS animation, screen recording. Muse Video / image
model use nahi hoga, kyunki woh Muse credits kha jata hai. Sirf
ElevenLabs voiceover API chalegi (uske credits alag hain, ledger upar hai).

## Folder structure

```text
Youtube Blueprint/
├── 60-days-roadmap.md        # source of truth
├── WORKFLOW.md               # ye file
├── .env                      # ELEVENLABS_KEY etc. (local, kabhi commit nahi)
├── .env.example              # bina key ke template
├── workflow/
│   └── state.csv             # 60 din ka tracker
└── productions/              # local only (gitignore)
    └── day-01/
        ├── brief.md
        ├── script.md
        ├── shot-list.md
        ├── credits.md
        ├── voice/
        ├── scenes/
        └── out/
            ├── day-01-main.mp4
            ├── day-01-short.mp4
            └── thumbnail.png
```

## Pending decisions (Day 1 se pehle)

1. **ElevenLabs plan/voice raasta** — A (Creator), B (Kumod ki asli awaaz +
   Rohit TTS), ya C (Turbo). Upar hisaab diya hai.
2. **Rohit ki voice** lock karni hai (alag distinct voice).
3. **Launch date** — roadmap Day 1 = 1 Jan 2027 assume karta hai; confirm
   ya shift.
4. **QuickBill reveal** ke baad "6 apps" wali proof line badlegi ya nahi —
   Day 1 script shoot/render se pehle final.
5. **Channel rebrand** (banner/description) aur Studio "Verify it's you" —
   Kumod ke approval/action se hoga.
