# 60 Days Roadmap — AI Se Production App, Idea Se Play Store Tak

**Series promise:** Coding nahi aati? Koi baat nahi. 60 din me fundamentals itne clear karenge ki AI se apna production-level app bana sako — bina toy app banaye, bina quality se compromise kiye.

**Tagline:** AI code likhega. Tum director banoge. Hum toy app nahi, real user ki problem solve karne wala product banayenge.

**Kiske liye hai:** Non-tech log — creator, dukaan/salon wala, student, job wala — jiske paas app ka idea hai lekin coding nahi aati. Tech log bhi dekh sakte hain, lekin bhasha non-tech ke hisaab se simple Hinglish hogi. Technical words English me rahenge, pehli baar aane par simple meaning aur real-life analogy ke saath.

**Proof:** Mere 6 apps already Google Play pe live hain — Confident Creator, Wireless Mic Recorder, Sunbo, UOAI Keyboard, UOAI Provider aur EdgeMesh LLM. Series me har concept inhi real apps se jod ke samjhaya jayega. Har mention se pehle current listing/screen verify hogi, private data blur hoga.

## Sabse pehle — 5 baatein bilkul saaf

Ye paanchon baatein Day 1 pe hi viewer ko bolni hain, taaki baad me koi surprise ya dhokha feel na ho:

1. **Swift app ka process almost same hai, lekin uske liye Mac chahiye.** Director wali soch, blueprint, UI, API, database, login — sab waisa hi. Fark sirf itna hai ki iOS ki native language Swift hai aur Swift app banane ke liye Mac chahiye. Is series ka main build Android hai, Kotlin me, kyunki woh sabke paas available hai. Jiske paas Mac hai, wohi process Swift me apply kar payega. Dono ek saath ghusa ke quality compromise nahi karenge.
2. **₹5,000 maximum total budget hai** — app building, launching, testing aur initial AI bills, sab mila ke. **Main koi paisa charge nahi kar raha, meri teaching bilkul free hai.** Ye paisa meri jeb me nahi jayega, tools/store/AI me lagega.
3. **Tum zero se bhi start kar sakte ho** — lekin usme time bahut dena padega aur quality se compromise karna padega. **Mera goal hai quality se no compromise**, isliye paid coding AI wala rasta dikhaunga.
4. **Paisa abhi nahi chahiye.** Jab 60 din ke baad 5 ghante ka live app build hoga, us din tumhare paas **₹2,500–₹5,000 max** ready hona chahiye — sirf coding AI ke subscription ke liye, taaki tum mere saath-saath apna app bana sako. Usse pehle seekho, samjho, blueprint banao. Teaching tab bhi free hogi.
5. **Ye poori series fundamentals samajhne ke liye hai**, taaki live build wale din tum ekdum blank feel na karo. Beech-beech me kuch chhote apps bhi bana ke dikhaunga, jahan concept project se hi samajh aayega.

> Budget ka hisaab saaf rakho: total max ₹5,000 ke andar rehna hai, isliye live day wala subscription (₹2,500–₹5,000) plan karke rakhenge, taaki launching/testing/initial AI bills ke liye bhi jagah bache. Agar subscription hi poora ₹5,000 le gaya, toh total usse upar jayega — ye baat viewer ko pehle din hi bolni hai.

## Dates aur milestones

| Milestone | Date |
|---|---|
| Day 1 — Series start | Friday, 1 January 2027 |
| Day 7 — One-page app blueprint ready | Thursday, 7 January 2027 |
| Day 14 — Setup + safe AI workflow ready | Thursday, 14 January 2027 |
| Day 30 — Android core prototype + 1K subscribers target | Saturday, 30 January 2027 |
| Day 37 — Supabase backend integrated | Saturday, 6 February 2027 |
| Day 40 — Closed testing start (12 testers, 14 din) | Tuesday, 9 February 2027 |
| Day 44 — Firebase + Google Cloud foundation ready | Saturday, 13 February 2027 |
| Day 54 — Production access apply (eligible ho toh) | Tuesday, 23 February 2027 |
| Day 60 — Release-ready milestone | Monday, 1 March 2027 |
| 5-hour live build session | Sunday, 7 March 2027 |

**Honest launch rule:** Day 60 ka promise tested, release-ready app hai. Public Play Store availability tabhi claim hogi jab Google review/production access approve kare. Naye personal account ko pehle 12 testers ke saath 14 din closed test karna padta hai, isliye testing Day 40 se shuru hogi. Approval ki exact date hamare control me nahi hai — guarantee koi nahi dega.


## Series ke non-negotiable rules

1. **Tum director ho, AI tumhara developer hai.** App banane se pehle viewer ko ye convince karna hai. Director vague bolega toh AI toy banayega. Director clear blueprint, rules aur test dega toh AI production app banayega. Pehla hafta sirf isi mindset pe hai.
2. **Native only, framework war khatm.** Android ke liye Kotlin, iOS ke liye Swift. Devs framework pe ladte rahenge, user ko framework nahi, kaam karta hua app chahiye. Camera, mic, keyboard, background work aur on-device AI jaise features me production quality native hi deta hai. Main build Android/Kotlin hoga; Swift ka process almost same hai, bas Mac chahiye.
3. **Production apps only. No toy apps.** Sirf screen dikhna app nahi hai. Production app matlab real user, login, data save, error/offline handling, privacy, crash-free experience, store policy aur update ka rasta — sab kuch.
4. **AI sab karega, lekin samajh tumhari hogi.** Code AI likhega. Lekin security, privacy aur Play Store policy director ko samajhni padegi. Blind copy-paste is series me nahi chalega.
5. **Quality se no compromise.** Series ke demos me paid frontier AI model use hoga, free model se code nahi likhwayenge — code ki quality wahi se aati hai. Viewer ko paisa abhi nahi lagana hai; woh sirf samjhega ki sahi tareeka kya hai. Subscription live build wale din lagega.
6. **Honest proof.** Prototype, internal test, closed test, production access application aur public release — sab alag-alag label honge. Jo sach hai, wahi dikhega.

## Fixed stack — kaun kya karega

| Layer | Tool | Role | Kya iske liye use nahi hoga |
|---|---|---|---|
| AI development workspace | **Google Antigravity** | AI agent ko brief dena, plan review, code generate/edit, diffs inspect karna | Blindly poora project rewrite karwana |
| Coding model | **Paid frontier model** (Antigravity ke through) | Real code generation, architecture reasoning, debugging | Free-tier model se app ka code likhwana |
| Android toolchain | **Android Studio + SDK + real phone/emulator** | Build, run, test, signing, release artifact | Antigravity ko SDK/emulator ka replacement samajhna |
| Backend/data | **Supabase** | PostgreSQL database, Auth, Row Level Security, Storage, Realtime, selected Edge Functions | Wahi data dusri jagah duplicate rakhna |
| App operations | **Firebase** | Push notification (FCM), Crashlytics, Analytics, Performance, Remote Config | Dusra login system ya dusra database banana |
| Cloud | **Google Cloud** | Project/IAM/billing samajhna, Secret Manager, Cloud Run pe secure AI endpoint | API key app ke andar rakhna |
| Distribution | **Google Play Console** | Testing tracks, store listing, Data safety, production access, rollout | Test build ko public launch bolna |
| iOS (transfer) | **Swift + Mac** | Wahi blueprint/process iOS pe apply karna | Bina Mac ke Swift build ka jhootha promise |

**Architecture rule — tools ke roles overlap nahi honge:** Supabase data aur identity ka source of truth hai. Firebase app-quality aur engagement layer hai. Google Cloud control plane aur secure compute hai — AI API key Secret Manager me rahegi, Cloud Run ke server-side endpoint se call hogi, kabhi app ke andar nahi. Android app me sirf public/client-safe configuration jayegi.

## ₹5,000 budget — poora sach

- **Total maximum ₹5,000** — app building, launching, testing aur initial AI bills mila ke. Ye max hai, isse kam me ho toh aur achha.
- **Teaching bilkul free hai.** Main koi course fee nahi le raha. Ye paisa tools, store aur AI ko jayega, mujhe nahi.
- **Zero se start possible hai**, lekin time bahut lagega aur quality se compromise hoga. Mera goal no-compromise quality hai, isliye paid coding AI wala rasta main rasta hoga.
- **Paisa abhi nahi chahiye.** 60 din fundamentals samajhne ke liye hain. Live build wale din (7 March) ₹2,500–₹5,000 max ready rakho, sirf coding AI subscription ke liye. Total ₹5,000 ke andar rehna hai toh subscription wala hissa pehle se plan karo.
- **Do kharche alag samjho:** (1) Development AI spend — code likhwane/debug karne ka subscription/usage. (2) In-app AI runtime spend — jab tumhare app ke user AI feature use karenge, har request ka ongoing bill usage ke hisaab se chalega. Ye ₹5,000 me lifetime cover nahi hoga; per-user limits aur rate limits se control karna seekhenge.
- **Ledger har video me dikhega:** kitna kharch hua, kitna bacha. Prices recording wale din official source pe verify honge, evergreen fact ki tarah nahi bolenge.
- **Guardrails:** ek task = ek clear prompt, ek bounded change, ek verification. Poora app baar-baar regenerate nahi. Budget alert ko hard cap mat samjho — quota, limits aur pause switch bhi rakho. Cap cross hone ka risk ho toh paid calls pause karke review karo, chupke se free model pe switch mat karo.
- Mac aur Apple side ke kharche is ₹5,000 ke bahar hain — Swift ke liye Mac chahiye, ye pehle din saaf bolenge.


## Har video ka format — 5–7 minute, 2 characters, story form

Har script me **2 characters** honge, story form me, curiosity wale question-answer ke saath:

- **Kumod (Director/Teacher)** — jo samjhata hai, AI ko direct karta hai, galti pakadta hai.
- **Rohit (Salon owner, non-tech)** — viewer ka chehra. Wohi sawaal poochta hai jo viewer ke mann me hai: "Paisa kitna lagega?", "iPhone wala app?", "Error aaya toh?"

Target length **6:15–6:45**, taaki video 5–7 minute range me rahe bina concept rush kiye.

| Time | Hissa | Kya hoga |
|---|---|---|
| 0:00–0:25 | Cold open | Seedha problem/bug/confusing screen. Generic intro nahi |
| 0:25–1:00 | Human story | Rohit kis problem me hai, stakes kya hain |
| 1:00–1:50 | Concept | Ek analogy, ek key idea. Jargon pehli baar define |
| 1:50–4:50 | AI build/demo | Antigravity me prompt, plan/diff inspect, build run, ek real test |
| 4:50–5:55 | Production truth | Ek galti jo toy app banati hai — security/privacy/cost/policy rule |
| 5:55–6:40 | Proof + homework + cliffhanger | Before/after, chhota task, kal ka open loop |

**Writing standards:** Pehle 10 second me visual proof ya strong question. Har video ek line me define ho: "Aaj ke baad viewer ___ kar payega." Prompt screen pe readable rakho aur uske hisse samjhao, sirf paste karke wait mat karo. Error aaye toh chhupao mat — diagnose karke dikhao, wahi trust banata hai. Homework 10–20 minute ka, specific aur measurable.

**Roz ek Short (40–60 sec):** ek sharp problem, kyun hoti hai, quick fix/proof, full episode ka next step. Short trailer nahi, apne aap me ek lesson. Instagram, X aur Threads pe cross-post, playlist link ke saath.

## Demo app + beech-beech me chhote apps

**Ek main app poori series chalega:** local service booking app (salon/clinic/repair type business ke liye) — services ki list, time slot booking, login, booking history, owner ke liye bookings manage karna, reminder notification, aur AI jo service/slot choose karne me help kare (final decision user ka). Ye isliye chuna hai kyunki isme sab aata hai — UI, API, database, auth, notification, payment ka rasta, store launch. Viewer saath-saath apne idea pe wahi steps apply karega. MVP scope chhota rahega — ek core journey perfect, har feature pehle version me nahi.

**Beech-beech me chhote apps** bhi bana ke dikhaunga, jahan concept project se hi samajh aayega. Ye main app ko replace nahi karenge, concept ko pakka karenge:

| Kab | Chhota app/project | Concept jo pakka hoga |
|---|---|---|
| Phase 2 (Day 8–14) | Ek-screen "Hello" app phone pe live | Setup, build, run — pehli jeet |
| Phase 3 (Day 15–22) | Menu/list app (services + prices) | UI, list, form, empty/error states |
| Phase 4 (Day 23–30) | Offline notes / permission demo app | Local data, camera/mic permission, background reminder |
| Phase 5 (Day 31–37) | Login + apna data wala mini app | API, database, auth, har user ka data alag |
| Phase 7 (Day 45–50) | AI feature + notification demo | Secure AI call, useful push, cost control |

Har chhote app ke baad ek line repeat hogi: "Dekha? Wahi director wala process. Ab yehi apne idea pe lagega — aur live wale din tum blank nahi hoge."

## Toy app vs production app checklist

Ye checklist har video me repeat hogi:

| Toy app | Production app |
|---|---|
| Sirf screen dikhta hai | Real user ka real kaam hota hai |
| Data app band karte hi gayab | Data save hota hai, dusre phone pe bhi milta hai |
| Internet gaya toh crash | Offline/error pe saaf message |
| Login nahi, sabka data sabko | Auth hai, har user ka data alag |
| Permission bina soche maangi | Permission sirf jab chahiye, wajah ke saath |
| Play Store reject kar dega | Policy, privacy aur testing pehle se ready |


## 30 din me 1K subscribers ka plan

Channel zero se start hai, target Day 30 (30 January) tak 1,000 subscribers — average lagbhag 33 roz. Ye stretch goal hai, guarantee nahi; technical honesty number se upar rahegi.

- Roz **1 Short** (hook/problem) + roz ka **5–7 minute main video**, dono linked
- Short Instagram, X, Threads pe cross-post; pinned comment me 60-day roadmap + 7 March live ki date
- Day 30 pe Android core prototype complete hoga — sabse bada milestone video
- Har video ke end me homework comment karne ko bolo; best ideas Day 7 aur recap videos me review honge — comment hi community banayega

## Phase overview

| Phase | Days | Dates | Focus | Viewer milestone |
|---|---:|---|---|---|
| 1 — Director bano | 1–7 | 1–7 Jan | Problem, idea validation, blueprint, prompts | One-page product brief |
| 2 — Antigravity + paid frontier AI | 8–14 | 8–14 Jan | AI workspace, paid model samjho (paisa abhi nahi), code review, debugging, Git | Working setup + safe AI workflow |
| 3 — UI/UX | 15–22 | 15–22 Jan | Compose screens, design system, navigation, forms, states, accessibility | Tested screen flow |
| 4 — Android core app | 23–30 | 23–30 Jan | State, local data, permissions, files, background work, performance | Working Android prototype |
| 5 — Supabase backend | 31–37 | 31 Jan–6 Feb | Postgres, Auth, RLS, Storage, Realtime, Edge Functions, costs | Connected backend |
| 6 — Firebase + Google Cloud + Play testing | 38–44 | 7–13 Feb | Analytics, closed testing start, Crashlytics, Performance, Remote Config, IAM, Cloud Run | Operational services + test clock running |
| 7 — AI + production features | 45–50 | 14–19 Feb | Secure AI feature, push, payments, privacy, security, identity | Feature-complete candidate |
| 8 — Testing + release readiness | 51–55 | 20–24 Feb | Crash QA, devices, feedback, production access, Play Console | Release candidate + status |
| 9 — Google Play publishing | 56–60 | 25 Feb–1 Mar | Listing, screenshots, declarations, final checks, release/status | Submission ya public launch (approval mile toh) |
| Live build | — | 7 Mar (Sunday) | 5 ghante me fresh idea, blueprint se closed testing tak | Apna app saath-saath banana |

---

# Day 1 — Full Script (5–7 minute)

**Title:** Coding Nahi Aati? 60 Din Me Apna App Banao | Day 1
**Thumbnail text:** CODING NAHI AATI?
**Characters:** Kumod (director/teacher) aur Rohit (salon owner, non-tech — viewer ka chehra)
**Spoken length:** lagbhag 950 words — natural pace pe 6–6.5 minute
**Shoot note:** Salon/desk setup, phone aur diary props. Screen pe roadmap, 6 live apps aur budget ledger ke visuals. "6 apps" wali line shoot se pehle current Play Store listing se verify kar lena.


### [0:00–0:40 — Cold open. Salon. Phone baj raha hai, Rohit diary ke panne palat raha hai]

**ROHIT:** Bhaiya, ek minute... aapki booking 4 baje thi ya 5 baje? Diary me naam hi nahi mil raha!

**KUMOD:** *(camera ki taraf)* Ye ek booking miss hui. Rohit ke salon me ye roz hota hai — kabhi WhatsApp pe booking, kabhi diary me, kabhi phone call pe. Aur aaj se agle 60 din, hum is problem ka ek real app banayenge. Rohit ko coding nahi aati. Shayad aapko bhi nahi aati. Phir bhi app banega — lekin ek shart par.

### [0:40–1:35 — Dono baithte hain]

**ROHIT:** Shart? Mujhe toh laga AI ko bolunga "app bana do" aur app ban jayega.

**KUMOD:** Wahi sabse badi galti hai. AI ko "app bana do" bologe, woh apni marzi se kuch bhi bana dega — sundar screen, lekin andar kuch kaam nahi karega. Use hum kehte hain **toy app**.

**ROHIT:** Aur real app?

**KUMOD:** Real app matlab customer booking kare, booking save ho, tumhe dusre phone pe bhi dikhe, galat aadmi dusre ki booking na dekh paye, app crash na ho, aur Play Store ke rules pass kare. Toy aur production me yahi farak hai. Is series me toy nahi banega. **Production apps only.**

### [1:35–2:35 — Proof aur director wala role]

**ROHIT:** Tumhe kaise pata ye sab hota hai?

**KUMOD:** Kyunki mere 6 apps Google Play pe already live hain — Wireless Mic Recorder, Confident Creator, Sunbo, UOAI Keyboard jaise. *(screen pe apps dikhao)* Main MTech AI kar raha hoon IIT Patna se, lekin is series me main tumhe coding ratta nahi marwaunga. Main tumhe woh role sikhaunga jo asal me kaam karta hai.

**ROHIT:** Kaunsa role?

**KUMOD:** **Director ka.** Film me director camera nahi chalata, acting nahi karta — lekin poori film uske vision se banti hai. Yahan AI tumhara developer hai, tum director ho. Tum bataoge app kya karega, kiske liye karega, kya nahi karega — aur AI ka kaam check karke approve karoge. Director vague bolega toh toy banega. Director clear bolega toh production app banega.


### [2:35–3:45 — 60 din me hoga kya]

**ROHIT:** Toh 60 din me hoga kya, exactly?

**KUMOD:** *(screen pe roadmap)* Pehle 7 din sirf soch — problem, blueprint, AI ko sahi brief dena. Phir hum Android app banayenge **Kotlin** me, jo Android ki apni native language hai. Framework ki ladai me nahi padenge — devs ladte rahen, user ko kaam karta app chahiye. Phir database, login, notifications, AI feature, testing — aur aakhir me Play Store submission. Ek main app hum step by step banayenge — tumhare salon jaisa booking app. Aur beech-beech me kuch chhote apps bhi bana ke dikhaunga, jahan concept project se hi samajh aayega.

**ROHIT:** Aur iPhone wala app? Mere aadhe customer iPhone wale hain.

**KUMOD:** Achha sawaal, aur jawab imaandaari se dunga. Swift app banane ka **process almost same hai** — director wali soch, blueprint, UI, API, database, login, sab waisa hi. Fark sirf itna hai ki iOS ki language Swift hai, aur **Swift app banane ke liye Mac chahiye**. Is series ka main build Android hai, Kotlin me, kyunki woh sabke paas available hai. Jiske paas Mac hai, wohi process Swift me apply kar payega. Dono ek saath ghusa ke quality compromise nahi karenge.

### [3:45–5:15 — Paisa wala sawaal. Ye hissa bilkul saaf bolna hai]

**ROHIT:** Ek baat batao — isme paisa kitna lagega?

**KUMOD:** Pehle ye sun lo — **meri teaching bilkul free hai, main koi paisa charge nahi kar raha.** Aur abhi tumhe paisa chahiye bhi nahi. Ye 60 din fundamentals samajhne ke liye hain.

**ROHIT:** Matlab zero se start kar sakta hoon?

**KUMOD:** Kar sakte ho. Lekin sach ye hai ki zero se start karoge toh time bahut dena padega aur quality se compromise karna padega. **Mera goal hai quality se no compromise.** Isliye maine ek **maximum budget rakha hai — ₹5,000 total**. App banane, launch karne, testing aur shuruaati AI bills ke liye, sab mila ke. Ye paisa meri jeb me nahi jayega, tools aur store me lagega. Aur har video me main ledger dikhaunga — kitna kharch hua, kitna bacha.

**ROHIT:** Toh paisa kab chahiye?

**KUMOD:** Jab 60 din ke baad main **5 ghante ka live app build** karunga, us din tumhare paas **₹2,500 se ₹5,000 max** ready hona chahiye — sirf coding AI ke subscription ke liye, taaki tum mere saath-saath apna app bana sako. Usse pehle seekho, samjho, blueprint banao. Paisa tab, jab banana shuru karna hai. Aur total ₹5,000 ke andar rehna hai, isliye subscription wala hissa hum pehle se plan karke rakhenge.


### [5:15–6:00 — Play Store wala sach]

**ROHIT:** Aur Play Store pe app 60ve din pakka live hoga?

**KUMOD:** Pakka koi nahi bol sakta, aur jo bole usse bachna. Naye account ko pehle 12 testers ke saath 14 din testing karni padti hai, phir Google review karta hai. Isiliye hum testing beech me hi shuru kar denge. Day 60 pe humare paas tested, release-ready app hoga — approval Google ke haath me hai, aur main wohi dikhaunga jo sach hoga.

### [6:00–6:45 — Decision, homework, CTA]

**ROHIT:** Matlab mujhe coding nahi seekhni. Mujhe director banna seekhna hai.

**KUMOD:** Exactly. Coding AI karega, samajh tumhari hogi. Ye 60 din isiliye hain taaki live build wale din tum ekdum blank feel na karo — director banke mere saath apna app banao. Aur jis din tum AI ke kaam ko check karna seekh gaye, us din tum ek nahi, kitne bhi apps bana sakte ho.

**ROHIT:** Toh kal se shuru?

**KUMOD:** Kal Day 2 hai, aur pehla sawaal wahi hoga jispe har developer ladta hai — kaunsa framework? Uska jawab hum user se poochhenge, Twitter se nahi.

**KUMOD:** *(camera ki taraf)* Aaj ka homework ek line ka hai. Comment me likho: **tumhara app kiski, kaunsi problem solve karega?** "Sabke liye sab kuch" wala idea reject hoga — director ki tarah specific bano. Best ideas Day 7 pe review karunga. Aur 7 March ko 5 ghante ka live session hoga, jahan hum ek fresh idea ko shuru se banayenge. Series miss na ho, isliye subscribe karke playlist save kar lo. Main Kumod, ye Rohit — aur ye hai Day 1.

---

**Day 1 description (pinned comment ke saath):** Coding nahi aati? 60 din me AI se production app banana seekho — fundamentals pehle, paisa sirf live build wale din (₹2,500–₹5,000 max, coding AI subscription ke liye). Teaching bilkul free hai. Total budget max ₹5,000. Homework: comment me apna app idea ek line me likho — kiski, kaunsi problem?
**Day 1 Short hook:** "AI ko 'app bana do' bola toh toy milega. Director bano, production app milega — Day 1 live hai."

---

# 60 Din Ke Ingredients (har video 5–7 minute, 2 characters, story form)

Script har video ki shoot se pehle banegi. Neeche har din ke ingredients hain — story beat, hook, concept, AI demo, production check, homework. Har script me Rohit curiosity wala sawaal poochega, Kumod jawab dega aur screen pe dikhayega.


## Phase 1 — Director bano (Day 1–7)

Is phase me code nahi likha jayega. Pehle viewer ko convince karna hai ki woh director hai, AI uska developer hai. Yahi conviction poori series ki neev hai.


### Day 1 — Fri, 01 Jan 2027 — Coding nahi aati? Phir bhi apna app bana sakte ho — lekin plan ke saath
**Story beat:** Ek salon owner apni bookings WhatsApp, diary aur calls mein manage kar raha hai. Ek customer ki booking miss ho jaati hai — yahi hamare app ka reason hai.
**Hook:** Maine apne 6 apps Play Store par publish kiye hain. Ab agle 60 din hum ek real app banane ka process step-by-step dekhenge — bina coding background ke.
**Viewer outcome:** Viewer ko samajh aaye ki series ke end tak woh kya bana payega, kya nahi, aur uska role kya hoga.
**Concept:** Series ka roadmap; app idea se user problem, blueprint, development, testing aur store submission tak ka safar. Director aur AI developer ka role.
**Antigravity demo:** Apne 6 live apps — Confident Creator, Wireless Mic Recorder, Sunbo, UOAI Keyboard, UOAI Provider aur EdgeMesh LLM — ke real screens dikhao. Booking app ka target experience dikhao, lekin ise pehle din bana hua product mat batao.
**Production check:** Full script upar diya hai. Day 1 pe 5 baatein saaf bolni hain — Swift ka process almost same hai lekin Mac chahiye; ₹5,000 max total budget (building/launching/testing/initial AI bills), teaching bilkul free; zero se start possible hai lekin time + quality compromise, hamara goal no compromise; paisa abhi nahi, sirf live build wale din ₹2,500–₹5,000 max coding AI subscription ke liye; series fundamentals ke liye hai taaki live day pe blank feel na ho. Demos me paid frontier model use hoga, free model nahi. AI output tabhi approve hoga jab requirements, Supabase RLS, privacy, errors aur tests clear hon. Play Store approval guarantee nahi hota.
**Homework:** Comment mein apna app idea ek line mein likho: kis user ki kaunsi problem solve karega?
**Next episode:** Kal hum decide karenge ki Android ke liye native Kotlin workflow kyun use kar rahe hain.


### Day 2 — Sat, 02 Jan 2027 — Framework ki debate chhodo: pehle user ka kaam samjho
**Story beat:** Customer ko salon ka framework nahi chahiye; use bas available slot aur confirmation chahiye. Product choice user ke kaam se shuru hoti hai.
**Hook:** User ko Kotlin, Flutter ya React Native se matlab nahi. Use bas chahiye ki app uska kaam sahi se kare.
**Viewer outcome:** Viewer technology choose karne se pehle platform, user aur core task identify kar sake.
**Concept:** Native Android (Kotlin) kya hai; native vs cross-platform ka balanced comparison; is series mein Android-first build kyun choose kiya gaya.
**Antigravity demo:** Wireless Mic Recorder aur UOAI Keyboard mein platform capabilities ke real examples dikhao. Is series ka main build Kotlin + Jetpack Compose Android app hoga. Rohit ke iPhone wale sawaal ka jawab: Swift app ka process almost same hai — blueprint, UI, API, DB, auth sab waisa hi — bas Swift ke liye Mac chahiye, isliye main build Android hai.
**Production check:** Native har situation mein automatically better nahi hota. Is series mein native choose karna teaching aur direct platform integration ka decision hai, universal rule nahi.
**Homework:** Apne app ka primary platform chuno aur user ka sabse important kaam ek sentence mein likho.
**Next episode:** Kal dekhenge ki vague AI instruction se toy app aur clear brief se useful product kyun banta hai. Yaad rakho: Swift ka process almost same hai, lekin uske liye Mac chahiye.


### Day 3 — Sun, 03 Jan 2027 — Tum director ho, AI tumhara developer
**Story beat:** Owner kehta hai 'app bana do', AI apni marzi se features bana deta hai. Director jab exact scene batata hai tab result control mein aata hai.
**Hook:** AI ko 'mere liye app bana do' kahoge toh woh assumptions banayega. Use clear brief doge toh result review kar paoge.
**Viewer outcome:** Viewer director mindset samjhe: requirement dena, output inspect karna, test karna aur approve karna.
**Concept:** Film director analogy; requirements, constraints, acceptance criteria aur feedback loop.
**Antigravity demo:** Same booking screen ke liye ek vague prompt aur ek structured prompt do. Results side-by-side compare karo aur gaps mark karo.
**Production check:** AI confident galat jawab de sakta hai. Output ko run, inspect aur test kiye bina approve mat karo.
**Homework:** Apne app ke liye 5 lines likho: user, problem, core action, expected result aur success ka measure.
**Next episode:** Kal AI se apne idea ko challenge karwayenge — sirf tareef nahi lenge.


### Day 4 — Mon, 04 Jan 2027 — App idea ko 5 minute mein validate karo
**Story beat:** Owner ko lagta hai sabko app chahiye, lekin teen potential customers alag-alag workaround batate hain. Idea ko test karna zaroori hai.
**Hook:** Har idea app banane layak nahi hota. Build shuru karne se pehle pata karo ki problem sach mein hai ya nahi.
**Viewer outcome:** Viewer apne idea ko problem, current workaround, differentiation aur business model ke through test kar sake.
**Concept:** Four-question idea validation: problem kitni frequent hai, user abhi kya karta hai, kyun switch karega, aur value/revenue kahan se aayegi.
**Antigravity demo:** Booking app par AI se tough questions poochho. AI ke positive assumptions ko challenge karo aur unknowns ko list karo.
**Production check:** AI se market validation ka final verdict mat lo. Real potential users se baat karo; AI sirf questions aur hypotheses banane mein madad karta hai.
**Homework:** Kam se kam 3 potential users se baat karo ya unke real workflow observe karo; 3 problems note karo.
**Next episode:** Kal idea ko screens aur data ke blueprint mein badlenge.


### Day 5 — Tue, 05 Jan 2027 — Screens se pehle app ka blueprint banao
**Story beat:** Diary ke pages ko screen mein badalne se pehle booking ka poora route map karte hain — customer se owner tak.
**Hook:** Bina nakse ke ghar banega toh todna padega. App mein bhi pehle flow, users aur data clear karo.
**Viewer outcome:** Viewer ek-page app blueprint bana sake jise AI aur developer dono samajh saken.
**Concept:** User roles, core user journey, screens, data entities, permissions, server dependencies aur out-of-scope features.
**Antigravity demo:** Booking app ka blueprint live banao: customer, service provider/owner, services, slots, booking aur booking status.
**Production check:** Pehle version mein ek primary journey perfect karo. Har idea ko first release mein ghusana scope creep hai.
**Homework:** Apne app ke liye user roles, 5–7 screens aur 5 main data items likho.
**Next episode:** Kal blueprint ko AI ke liye testable prompt mein badlenge.


### Day 6 — Wed, 06 Jan 2027 — AI prompt likhne ka 5-part formula
**Story beat:** Ek vague prompt se AI service list ki jagah random dashboard bana deta hai. Five-part prompt se same screen ka result improve hota hai.
**Hook:** Prompt lamba hona zaroori nahi; prompt testable aur specific hona zaroori hai.
**Viewer outcome:** Viewer repeatable prompt template bana sake.
**Concept:** Prompt ke 5 parts: task, context, constraints, example/reference aur acceptance tests.
**Antigravity demo:** Booking screen ka weak prompt vs strong prompt. AI se pehle plan, files aur assumptions batane ko kaho; phir implementation lo.
**Production check:** Prompt mein security secret, real customer data ya private credentials kabhi paste mat karo. AI se code ke saath tests aur explanation bhi maango.
**Homework:** Apni app ki first screen ka prompt 5 parts mein likho; output ke liye 3 acceptance checks add karo.
**Next episode:** Kal pehle hafte ka recap hoga aur viewer ideas par live blueprint review karenge.


### Day 7 — Thu, 07 Jan 2027 — Week 1 review: idea se blueprint tak
**Story beat:** Ek week baad owner ka idea ab one-page blueprint hai. Ab humein pata hai pehla version kya karega aur kya nahi karega.
**Hook:** Saat din mein humne code nahi likha — lekin ab humare paas ek clear product brief hai.
**Viewer outcome:** Viewer apne idea ki clarity audit kar sake aur next phase ke liye ready ho.
**Concept:** Mindset, validation, user journey, scope aur prompting ka recap.
**Antigravity demo:** Comments se 2–3 ideas chuno. Har idea par problem, user, core flow aur biggest risk identify karo.
**Production check:** Clear blueprint bhi product-market fit guarantee nahi karta. Assumptions ko user feedback se validate karte raho.
**Homework:** Apna one-page blueprint final karo aur ek potential user se verify karwao.
**Next episode:** Kal development environment set karenge — aur Mac requirement bhi clear karenge.


## Phase 2 — Antigravity + paid frontier AI (Day 8–14)

Goal code likhna nahi, code padhna aur review karna hai. Viewer ko paisa abhi nahi lagana hai — woh sirf samjhega ki paid model kyun aur kaise use hota hai. Subscription live build wale din lagega. Phase ke end me ek-screen chhota app phone pe live hoga.


### Day 8 — Fri, 08 Jan 2027 — Google Antigravity setup: AI workspace ready karo
**Story beat:** Aaj set par director ke tools aate hain: Antigravity, Android Studio aur ek phone. Pehla blank app real device par run hoga.
**Hook:** “AI se app banane se pehle ek reliable workspace chahiye. Aaj Antigravity ko Android toolchain ke saath set karte hain.”
**Viewer outcome:** Viewer Antigravity, Android Studio, Android SDK, emulator aur real phone ke roles samajhkar basic project run kar sake.
**Concept:** Antigravity AI-first coding workspace/agent environment hai. Android Studio + Android SDK actual Android build, emulator, Gradle, signing aur device debugging ke liye rahenge. Dono ek doosre ke replacement nahi.
**Antigravity demo:** Antigravity install/sign in; project folder open; agent permissions review; Android Studio/SDK setup check; blank Kotlin + Jetpack Compose app build/run. Antigravity se setup checklist aur first screen ka plan banwao.
**Production check:** Agent ko terminal/file access dene se pehle permission prompts samjho. Unknown command approve mat karo. Build ka final proof Android Studio/emulator/phone par do.
**Homework:** Antigravity aur Android Studio ready karo; blank app real device/emulator par run karke screenshot share karo.
**Next episode:** Kal dekhenge Antigravity agent ka plan, context, file edits aur diff kaise review karne hain.


### Day 9 — Sat, 09 Jan 2027 — Antigravity ko sahi brief do: plan, context aur agent permissions
**Story beat:** AI agent ek change ke saath doosri file bhi edit kar deta hai. Hum dekhte hain ki plan, permissions aur diff check kyun zaroori hain.
**Hook:** “AI agent fast hai, lekin bina boundaries ke woh galat files bhi badal sakta hai.”
**Viewer outcome:** Viewer task ko plan-first workflow mein dena aur modified files/diff inspect karna seekhe.
**Concept:** Workspace context, project instructions, plan vs execution, agent tool permissions, terminal approval aur code diff.
**Antigravity demo:** Booking home screen ke liye pehle plan-only prompt do. Scope approve karne ke baad implementation karwao. Modified files, diff aur assumptions screen par inspect karo. Agent se har changed file ka reason explain karwao.
**Production check:** Agent ko poore repository par unlimited destructive access mat do. Small task, bounded files, explicit acceptance criteria aur human approval rakho.
**Homework:** Apne app ke liye ek task ka plan banwao; implementation se pehle plan aur expected files ka review karo.
**Next episode:** Paid frontier model samjhenge — aur ye bhi ki viewer ko paisa abhi kyun nahi lagana hai, subscription sirf live build wale din lagega.


### Day 10 — Sun, 10 Jan 2027 — Free model nahi: paid frontier AI ko budget mein kaise use karein
**Story beat:** Ek builder har chhoti baat par model se poora code likhwata hai aur budget burn karta hai. Doosra focused tasks aur paid frontier model ko smartly use karta hai.
**Hook:** “AI coding free nahi honi chahiye agar hum frontier-level reasoning chahte hain. Lekin iska matlab unlimited kharcha bhi nahi.”
**Viewer outcome:** Viewer paid frontier model access, subscription vs API credits, token usage aur budget guardrails ka difference samjhe.
**Concept:** Antigravity workspace aur model alag cheezein hain. Antigravity mein selected paid frontier model / supported paid tier use hoga; code generation ke liye free-tier model par switch nahi karenge. Model access, subscription, API usage aur runtime inference ke bills alag ho sakte hain.
**Antigravity demo:** Available paid models/plans ko current account mein inspect karo; ek small coding task par model response quality compare nahi, balki plan/usage information, context size aur billing dashboard samjhao. ₹5,000 series AI spend ledger create karo. Provider pricing ko filming day par verify karo.
**Production check:** ₹5,000 total maximum hai — building, launching, testing aur initial AI bills mila ke. Teaching bilkul free hai, main koi paisa charge nahi kar raha. Zero se start possible hai lekin time zyada lagega aur quality compromise hogi; hamara goal no compromise hai. Ye unlimited app development ya public AI traffic ka lifetime budget nahi hai. Budget alerts ko hard cap na samjho; request limits, quota controls, usage logs aur pause switch bhi rakho.
**Homework:** Abhi koi subscription mat lo — paisa sirf live build wale din lagega (₹2,500–₹5,000 max). Aaj sirf ₹5,000 max total budget ka ledger template banao: subscription, launching, testing aur initial AI bills ki alag lines, taaki total cap ke andar rahe.
**Next episode:** Kal code AI likhega, lekin Kotlin ko read aur review tum karoge.


### Day 11 — Mon, 11 Jan 2027 — Kotlin padhna seekho: code AI likhe, review tum karo
**Story beat:** App ki screen chal rahi hai, lekin developer ko nahi pata code kya kar raha hai. Aaj code padhna aur AI se explanation lena seekhenge.
**Hook:** “Code type karna AI ka kaam ho sakta hai. Code samajhkar approve karna tumhari responsibility hai.”
**Viewer outcome:** Viewer Kotlin ke variable, function, condition, class aur Compose screen ka basic structure pehchan sake.
**Concept:** Code ko movie script ki tarah read karna: input kya hai, change kya hota hai, output kya hai. Android project mein file locations aur UI/state ka simple overview.
**Antigravity demo:** Paid frontier model se ek small Kotlin/Compose component banwao. Phir usse line-by-line explain, edge cases identify aur ek small change implement karwao. Diff inspect karo; Android Studio mein build/run karo.
**Production check:** Jo code explain nahi ho raha usko approve mat karo. Generated code ko tests, build aur manual device check ke bina production-ready na bolo.
**Homework:** Apne project ki ek Kotlin file choose karo; AI se explanation lo aur khud 5 sentences mein uska role likho.
**Next episode:** Kal ek actual build error ko isolate karke fix karenge.


### Day 12 — Tue, 12 Jan 2027 — AI coding error aaye toh panic nahi: smallest safe fix
**Story beat:** Build fail hota hai aur agent ek saath das files badalne lagta hai. Hum error isolate karke smallest safe fix karenge.
**Hook:** “Error ka matlab project khatam nahi. Error ka matlab hai ab evidence ke saath debug karna hai.”
**Viewer outcome:** Viewer compile error, runtime issue aur logic bug ko alag karke targeted fix verify kar sake.
**Concept:** Reproduce → read error → locate file/line → one hypothesis → smallest change → rebuild → regression test.
**Antigravity demo:** Deliberate simple build error introduce karo; exact error log agent ko do; plan maango; one focused patch approve karo; Android Studio se rebuild aur test karo.
**Production check:** “Fix everything” prompt avoid karo. Unrelated refactor, large rewrites aur unreviewed dependency upgrades is debugging task ka part nahi.
**Homework:** Apne demo project mein ek harmless issue reproduce/fix karo; before/after build proof save karo.
**Next episode:** Kal AI ka change bigad jaaye toh Git se working version wapas laayenge.


### Day 13 — Wed, 13 Jan 2027 — Git: AI ke changes se project ko safe rakho
**Story beat:** Naya feature purana working flow tod deta hai. Git checkpoint se hum known-good version par lautenge.
**Hook:** “AI ne code improve kiya ya app tod diya — Git ke bina tumhe pata hi nahi chalega kaise wapas jaana hai.”
**Viewer outcome:** Viewer repository, commit, diff, branch aur rollback ka practical workflow follow kar sake.
**Concept:** Git ko project ki time machine aur commit ko known-good checkpoint samjho. GitHub remote backup/collaboration ka role.
**Antigravity demo:** Working build commit karo; Antigravity se small feature add karwao; `git diff` inspect karo; build fail karne wala change intentionally introduce karke revert/restore demonstrate karo.
**Production check:** API keys, Supabase service-role key, model keys, service-account JSON aur signing credentials commit mat karo. `.gitignore` aur secret scanning ka basic use dikhao.
**Homework:** Project Git repository mein save karo, meaningful commit banao aur ek previous version restore karke verify karo.
**Next episode:** Kal complete Antigravity → Android Studio → Git workflow ka week review hoga.


### Day 14 — Thu, 14 Jan 2027 — Week 2 review: Antigravity se safe, repeatable build workflow
**Story beat:** Ab ek mini task ko brief se commit tak le jayenge — Antigravity plan, code review, Android Studio build aur Git save.
**Hook:** “Ab tumhare paas sirf AI tool nahi, AI ke saath kaam karne ka process hai.”
**Viewer outcome:** Viewer ek bounded task ko plan, implement, inspect, build, test aur commit kar sake.
**Concept:** Repeatable workflow: requirement → plan → approval → diff → build → test → commit. Paid frontier model usage ko focused rakhna.
**Antigravity demo:** Booking app ka ek small screen improvement live complete karo. Agent plan, changed files, build result, one manual test aur Git commit dikhhao. Spend ledger update karo.
**Production check:** Agent ke “done” kehne se task complete nahi hota. Build + acceptance test + human review required hai.
**Homework:** Apne project mein one small improvement is workflow se complete karo aur commit hash/screenshot share karo.
**Next episode:** Kal customer ki problem se first useful UI screen design karenge.


## Phase 3 — UI/UX (Day 15–22)

Screens jo user bina soche samajh jaye. Beech me menu/list wala chhota app bana ke UI concepts pakke honge.


### Day 15 — Fri, 15 Jan 2027 — Good UI: ek screen, ek primary kaam
**Story beat:** Customer home screen kholta hai aur samajh nahi paata booking ka button kahan hai. Design ka pehla kaam confusion hatana hai.
**Hook:** User ko screen samajhne ke liye manual padhna na pade. Har screen ka ek clear purpose hona chahiye.
**Viewer outcome:** Viewer apni screen ka primary action, hierarchy aur next step identify kar sake.
**Concept:** Visual hierarchy, readable typography, primary/secondary actions, spacing aur accessibility basics.
**Antigravity demo:** Kharab vs improved booking home screen compare karo; Confident Creator ki screen ko example banao.
**Production check:** Beauty se pehle clarity. Text readable ho, buttons understandable hon, aur color hi akela meaning na de.
**Homework:** Apni first screen ka one-line purpose aur primary action likho; rough sketch banao.
**Next episode:** Kal sketch ko Compose mein working screen banayenge.


### Day 16 — Sat, 16 Jan 2027 — AI se first Android screen banao — sketch se Compose tak
**Story beat:** Paper sketch ko working Compose screen mein badlenge; salon owner pehli baar apni service list phone par dekhega.
**Hook:** Design expert hona zaroori nahi. Tum layout describe karo, AI implementation mein madad karega.
**Viewer outcome:** Viewer services list wali home screen ko Jetpack Compose mein run kar sake.
**Concept:** Compose screen structure, reusable components aur preview/run cycle.
**Antigravity demo:** Demo booking app ki home screen generate karo; services cards, empty/loading state placeholder aur primary CTA include karo.
**Production check:** Generated UI ko multiple screen sizes aur font scaling par check karo. Sirf emulator screenshot ko final proof mat samjho.
**Homework:** Apni first screen banao aur ek real person se 10-second usability test karwao.
**Next episode:** Kal consistent colors, typography aur button styles set karenge.


### Day 17 — Sun, 17 Jan 2027 — Design system: rang, font aur components consistent rakho
**Story beat:** Har screen alag color ki hogi toh brand inconsistent lagega. Ek mini design system is problem ko solve karega.
**Hook:** Har screen alag app jaisi lagegi toh user ka trust kam hoga. Consistency se product polished lagta hai.
**Viewer outcome:** Viewer small reusable design system define kar sake.
**Concept:** Color roles, typography scale, spacing tokens, button variants aur reusable components.
**Antigravity demo:** Booking app ke liye 2–3 core colors, typography styles aur buttons define karke home screen par apply karo.
**Production check:** Contrast aur readability check karo; color sirf decoration nahi, information ko support kare.
**Homework:** Apne app ke colors, font scale aur 3 reusable components define karo.
**Next episode:** Kal user ko screen-to-screen sahi route denge.


### Day 18 — Mon, 18 Jan 2027 — Navigation: user ko app mein kabhi lost mat hone do
**Story beat:** Customer service select karta hai, lekin booking screen tak pahunchne ka route unclear hai. Navigation story ko simple banayega.
**Hook:** Agar user ko samajh hi na aaye next kahan tap karna hai, toh beautiful UI bhi fail hai.
**Viewer outcome:** Viewer core navigation flow draw aur implement kar sake.
**Concept:** Navigation stack, back behavior, deep link ka basic idea aur screen transitions.
**Antigravity demo:** Home → service detail → select slot → booking form → confirmation flow Compose mein connect karo.
**Production check:** Back button, app restart aur incomplete form ke cases test karo. Navigation state ko accidental data loss na banne do.
**Homework:** Apne app ke screens arrows ke saath map karo aur back behavior likho.
**Next episode:** Kal user input ke liye short, validated forms banayenge.


### Day 19 — Tue, 19 Jan 2027 — Form jo user ko irritate na kare: input aur validation
**Story beat:** Booking form mein unnecessary fields dekh kar customer chala jaata hai. Hum shortest useful form banayenge.
**Hook:** Long form aur unclear error message user ko booking se pehle hi rok sakte hain.
**Viewer outcome:** Viewer usable form, suitable keyboard aur field-level validation create kar sake.
**Concept:** Input types, required/optional fields, inline validation, date/time selection aur error copy.
**Antigravity demo:** Booking form banao: name, contact, date aur available time slot; invalid input par clear message dikhao.
**Production check:** Client-side validation user experience ke liye hai; important data server par dobara validate hona chahiye.
**Homework:** Apne app ka most important form banao aur 3 invalid cases test karo.
**Next episode:** Kal list ki loading, empty aur error states ko handle karenge.


### Day 20 — Wed, 20 Jan 2027 — Production UI ke 4 states: loading, data, empty, error
**Story beat:** Service list empty ho ya network fail ho, app ko user ko agla step batana chahiye. Chaar states ki story dekhenge.
**Hook:** Sirf data loaded hone wali screen banana half work hai. Real users ko chaaron situations milti hain.
**Viewer outcome:** Viewer list screen ke loading, populated, empty aur error states implement kar sake.
**Concept:** Loading indicators, empty-state guidance, retry action aur useful error messages.
**Antigravity demo:** Services list mein network delay simulate karo; no services aur server error ke states show karo.
**Production check:** Error ko silently hide mat karo. Retry tab do jab retry meaningful ho; error message user ko next step bataye.
**Homework:** Apni main list ke chaar states ka screenshot/recording banao.
**Next episode:** Kal screen ko accessibility settings aur real user ke lens se review karenge.


### Day 21 — Thu, 21 Jan 2027 — Accessibility: app har customer ke liye usable honi chahiye
**Story beat:** Elderly customer ko chhota text aur low contrast samajh nahi aata. Accessibility ko afterthought nahi, screen design ka part banayenge.
**Hook:** “App sirf creator ke phone par nahi, alag age, eyesight aur settings wale users ke liye bhi kaam karna chahiye.”
**Viewer outcome:** Viewer text scaling, contrast, touch target aur content description ka basic review kar sake.
**Concept:** Readable typography, sufficient contrast, accessible labels, screen reader semantics, touch target size aur font scaling.
**Antigravity demo:** Current booking screen ka accessibility review prompt do; agent se suggestions ka plan lo; Compose UI mein labels, content descriptions aur sizing improve karo; emulator mein large font test karo.
**Production check:** AI ka accessibility score proof nahi. Real device settings aur manual screen-reader checks zaroori hain.
**Homework:** Apni screen large font setting aur accessibility scanner/screen reader ke saath review karo; 3 changes note karo.
**Next episode:** Kal real users ko screen dekar usability review karenge.


### Day 22 — Fri, 22 Jan 2027 — UI review day: apni screen ki 5 galtiyan pakdo
**Story beat:** Owner aur ek first-time customer app ko 30 seconds use karte hain. Unke behavior se UI ki asli problems pakdenge.
**Hook:** Aaj naya feature nahi. Aaj hum product ko user ki nazar se dekhenge.
**Viewer outcome:** Viewer UI checklist se usability issues identify aur fix prioritize kar sake.
**Concept:** Review criteria: screen purpose, information hierarchy, navigation, four states, form errors and accessibility.
**Antigravity demo:** Booking app ke flow ko checklist se audit karo; top 3 blockers fix karo aur before/after dikhhao.
**Production check:** AI se design feedback lo, lekin users ke actual behavior ko final evidence mano.
**Homework:** Apni 3 UI problems likho, priority do aur kam se kam ek fix karo.
**Next episode:** Kal app ko interactive state aur persistent local data dena shuru karenge.


## Phase 4 — Android core app (Day 23–30)

Kotlin me core app production level pe. Offline notes / permission demo wala chhota app isi phase me aayega. Day 30 milestone + 1K subscribers target.


### Day 23 — Sat, 23 Jan 2027 — State: button tap ke baad app ko kya yaad rehna chahiye?
**Story beat:** Customer slot select karta hai, screen highlight hoti hai, lekin submit mein doosra slot chala jaata hai. State consistency ka test karenge.
**Hook:** Button ka rang badalna magic nahi. App ko selection ya current status yaad rakhna hota hai.
**Viewer outcome:** Viewer selected service/slot ko state mein represent karke UI update kar sake.
**Concept:** UI state, source of truth, recomposition ka simple idea aur state restoration ka overview.
**Antigravity demo:** Slot select karne par selection highlight karo; total, selected service aur continue button ko state se update karo.
**Production check:** Screen par dikhne wala selected slot aur submit hone wala data same source se aana chahiye.
**Homework:** Ek selected item ki state implement karo aur app restart/rotation ke behavior ko inspect karo.
**Next episode:** Kal booking ko phone par save karenge taaki app band hone par gayab na ho.


### Day 24 — Sun, 24 Jan 2027 — Local database: app band hone par bhi data bacha rahe
**Story beat:** App force-close hone ke baad booking draft gayab ho jaata hai. Local persistence se user ka kaam bachayenge.
**Hook:** Agar app band karte hi booking gayab ho jaaye toh user dobara bharosa nahi karega.
**Viewer outcome:** Viewer ek booking local storage mein save karke restart ke baad read kar sake.
**Concept:** Room database ka role, entity, DAO aur local persistence ka simple mental model.
**Antigravity demo:** Booking ko Room mein save karo; app force-close/reopen ke baad history mein dikhao.
**Production check:** Sensitive data ko bina soch local storage mein mat rakho. Data minimization, retention aur secure storage requirements assess karo.
**Homework:** Ek local record save/read flow banao aur persistence test record karo.
**Next episode:** Kal permissions sirf sahi waqt par maangna seekhenge.


### Day 25 — Mon, 25 Jan 2027 — Permissions: user se access maangne ka sahi tareeka
**Story beat:** App pehli baar khulte hi notification permission maangta hai aur customer deny kar deta hai. Permission ko right moment par maangna seekhenge.
**Hook:** Bina context ke permission maangoge toh user mana karega. Pehle batao feature ko access kyun chahiye.
**Viewer outcome:** Viewer permission timing, rationale aur denial flow plan kar sake.
**Concept:** Runtime permissions, contextual request, denial handling aur platform behavior.
**Antigravity demo:** Wireless Mic Recorder ka microphone permission flow dikhao; booking app mein relevant notification permission flow plan/implement karo.
**Production check:** Sirf feature ke liye zaroori permission maango. Permission deny hone par app crash ya dead-end na bane.
**Homework:** Permission inventory banao: permission, feature, request timing aur denial behavior.
**Next episode:** Kal profile photo, file selection aur sharing add karenge. Push notification ka server-delivered flow Firebase FCM phase mein aayega.


### Day 26 — Tue, 26 Jan 2027 — Photo, file aur share: phone ke common actions
**Story beat:** Customer profile photo upload karta hai aur app slow ho jaata hai. File handling aur image size ka practical impact dekhenge.
**Hook:** Photo add karna simple lagta hai, lekin file size, permission aur privacy ka dhyan bhi rakhna hota hai.
**Viewer outcome:** Viewer photo choose/display aur share action ka safe basic flow implement kar sake.
**Concept:** System photo picker, content URI, image resizing/compression aur Android share sheet.
**Antigravity demo:** Booking app mein profile photo choose karo aur booking details ka privacy-safe share summary banao.
**Production check:** Unnecessary full gallery access mat maango. Share karte waqt private contact, tokens ya internal IDs expose mat karo.
**Homework:** Photo select aur share action test karo; shared content ko review karo.
**Next episode:** Kal background reminder aur scheduled work ko samjhenge.


### Day 27 — Wed, 27 Jan 2027 — Background work aur booking reminders
**Story beat:** Customer booking bhool jaata hai kyunki reminder nahi aaya. Local scheduling aur background work ki limitations samjhenge.
**Hook:** App close hone ke baad bhi useful reminder deliver ho sakta hai — lekin battery aur system limits ka respect zaroori hai.
**Viewer outcome:** Viewer scheduled reminder ka user value aur implementation path samjhe.
**Concept:** WorkManager vs exact alarm ka high-level difference, notification channel, scheduling limits aur cancellation.
**Antigravity demo:** Demo booking se pehle reminder schedule/cancel flow banao; demo purpose ke liye timing short rakho.
**Production check:** Guaranteed exact timing ka promise mat karo jab platform behavior guarantee na kare. Battery optimization aur permissions samjho.
**Homework:** Ek reminder schedule karo aur booking cancel/reschedule par uska behavior test karo.
**Next episode:** Kal performance: app slow kyun hota hai aur kaise measure karna hai. Firebase FCM push notifications ko baad mein separately samjhenge.


### Day 28 — Thu, 28 Jan 2027 — App slow kyun hota hai? Guess nahi, measure karo
**Story beat:** Naye phone par screen smooth hai, lekin low-end phone par lag karti hai. Guess ke bajay measurement karenge.
**Hook:** User ko loading ka reason nahi chahiye. Use fast, responsive experience chahiye.
**Viewer outcome:** Viewer slow screen ko profile/measure karke ek measurable improvement kar sake.
**Concept:** Large images, main-thread work, repeated requests aur inefficient lists ka beginner overview.
**Antigravity demo:** Booking screen ka slow path identify karo; image size/cache ya unnecessary recomposition/request ko improve karo.
**Production check:** Performance claim before/after measurement ke saath karo. Ek device par fast hona universal proof nahi.
**Homework:** Apne app ki ek slow interaction measure karo aur one improvement note karo.
**Next episode:** Kal saare app flows ko ek connected experience mein test karenge.


### Day 29 — Fri, 29 Jan 2027 — Core user journey: app ke saare parts jodo
**Story beat:** Alag screens individually sahi hain, par complete booking flow mein ek step break hota hai. End-to-end test hoga.
**Hook:** Feature checklist pass hona kaafi nahi. User ko start se finish tak kaam bina rukawat karna chahiye.
**Viewer outcome:** Viewer complete booking journey execute aur major blockers identify kar sake.
**Concept:** End-to-end flow, navigation/data consistency, validation, loading/error and recovery states.
**Antigravity demo:** Home → service → slot → customer details → confirmation → history complete run karo. Known bugs list karo.
**Production check:** Happy path ke saath invalid input, back navigation, offline, repeat tap aur app restart bhi test karo.
**Homework:** Poora flow record karo; 3 issues rank karo: blocker, important, polish.
**Next episode:** Kal Android core milestone ka honest review hoga.


### Day 30 — Sat, 30 Jan 2027 — Day 30 milestone: Android prototype ready — kya complete hai, kya baaki?
**Story beat:** 30 din baad pehla Android prototype ready hai. Hum success dikhayenge, saath hi honestly batayenge ki server aur production safety abhi baaki hai.
**Hook:** 30 din pehle idea tha. Aaj ek working Android journey hai — lekin hum ise production bolne se pehle gaps bhi dikhayenge.
**Viewer outcome:** Viewer prototype aur production app ka difference samjhe aur next half ke priorities dekhe.
**Concept:** Days 1–30 recap: product brief, setup, UI, local state/storage, permissions and core flow.
**Antigravity demo:** Complete Android prototype tour; viewer progress showcase; open bug list aur remaining backend/auth work show karo.
**Production check:** Local demo complete hona production readiness nahi. Authentication, server-side access control, privacy, reliability and testing abhi baaki hain.
**Homework:** Apne prototype ka 30-second walkthrough share karo aur ek biggest gap batao.
**Next episode:** Kal Supabase ko backend ke roop mein use karna shuru karenge.


## Phase 5 — Supabase backend: API, database, auth (Day 31–37)

Login + apna data wala mini app bana ke backend concepts pakke honge.


### Day 31 — Sun, 31 Jan 2027 — Supabase kya hai? App ka backend ek jagah samjho
**Story beat:** Owner ko customer ki booking har phone par chahiye. Supabase app aur server ke beech data ka reliable raasta banega.
**Hook:** “Ab tak booking phone mein thi. Ab owner ko wahi data dusre phone par bhi chahiye — yahan backend aata hai.”
**Viewer outcome:** Viewer Supabase project create karke app aur backend ke roles samajh sake.
**Concept:** Supabase ek managed backend platform hai: PostgreSQL database, Auth, Storage, Realtime aur Edge Functions. Is series mein ye product data aur identity ka source of truth hoga.
**Antigravity demo:** Supabase project create karo; project URL aur client-safe anon/publishable configuration ko samjho; Android app mein Supabase client setup ka plan/generation karwao; test request se connection verify karo.
**Production check:** Supabase service-role key app mein kabhi nahi. Client-side public key RLS ke bina safe data access guarantee nahi karti. RLS policies agle episodes mein set hongi.
**Homework:** Supabase project create karo; app ke liye required data entities ka list aur project region note karo.
**Next episode:** Kal Postgres tables aur booking relationships banayenge.


### Day 32 — Mon, 01 Feb 2027 — Supabase Postgres: booking data ka sahi structure
**Story beat:** Server ek slot ko 'available' bhejta hai, app us field ko galat parse karta hai. JSON aur data contract ko samjhenge.
**Hook:** “Database sirf data rakhne ka dabba nahi. Galat structure future mein bugs aur duplicate bookings create kar sakta hai.”
**Viewer outcome:** Viewer table, row, column, primary key, foreign key aur relationship ka basic model bana sake.
**Concept:** Postgres relational database. Users, providers, services, availability aur bookings ke relations. SQL types, timestamps, status aur constraints.
**Antigravity demo:** Paid model se schema ka first draft banwao; Supabase SQL editor/Table Editor mein tables aur relationships create karo; sample booking insert/read karo.
**Production check:** Money/time/status ke fields ko thoughtful types do. Client se bheje gaye values ko blindly trust mat karo. Schema change ke liye migration/checkpoint rakho.
**Homework:** Apne app ka entity relationship diagram banao aur Supabase mein core tables create karo.
**Next episode:** Kal Row Level Security se har user ki booking private rakhenge.


### Day 33 — Tue, 02 Feb 2027 — Supabase RLS: har user ko sirf apna data dikhe
**Story beat:** Do customers ek hi time slot book karne ki koshish karte hain. Database design ko real booking consistency ke through samjhenge.
**Hook:** “Login hona kaafi nahi. Server ko har request par decide karna hai ki user kaunsa record dekh sakta hai.”
**Viewer outcome:** Viewer Row Level Security policy ka purpose samjhe aur customer/owner access rules test kar sake.
**Concept:** RLS policies, authenticated role, `auth.uid()`, ownership rules aur server-side authorization. Authentication ka matlab identity; authorization ka matlab permission.
**Antigravity demo:** Customer ke bookings table ke liye select/insert/update policy ka draft AI se banwao; Supabase policy editor/SQL mein inspect karke apply karo; two test users se positive/negative tests run karo.
**Production check:** RLS enabled hai ya nahi verify karo. UI se button hide karna security nahi. Admin/service-role secret client app mein mat rakho.
**Homework:** Customer aur owner ke liye read/write access matrix banao; two accounts se cross-user access test karo.
**Next episode:** Kal Supabase Auth se login, session aur logout implement karenge.


### Day 34 — Wed, 03 Feb 2027 — Supabase Auth: login, session aur identity
**Story beat:** Customer app uninstall/reinstall karta hai aur login identity lose nahi honi chahiye. Supabase Auth ka role dekhenge.
**Hook:** “Login screen ek form hai. Authentication woh system hai jo server ko prove karta hai ki user kaun hai.”
**Viewer outcome:** Viewer Supabase Auth ke through signup, login, session persistence aur logout ka flow bana sake.
**Concept:** Email/password ya selected sign-in method, session/JWT, token refresh aur authentication vs authorization. Supabase Auth Postgres/RLS ke saath kaise connect hota hai.
**Antigravity demo:** Demo app mein one auth method integrate karo; signup, login, logout, wrong password aur expired-session states run karo.
**Production check:** Password khud database mein store mat karo. Tokens logs/screenshots mein expose mat karo; RLS policies auth ke saath verify karo.
**Homework:** Signup/login/logout ke 4 scenarios test karo aur result checklist complete karo.
**Next episode:** Kal profile images aur files ko Supabase Storage mein secure rakhenge.


### Day 35 — Thu, 04 Feb 2027 — Supabase Storage: profile photo aur files securely upload karo
**Story beat:** Customer profile photo upload karta hai aur owner live status update chahta hai. Supabase Storage aur Realtime ka practical use samjhenge.
**Hook:** “Photo ko database text field mein bhar dena solution nahi. Files ka apna storage aur access rule chahiye.”
**Viewer outcome:** Viewer file bucket, upload/download flow aur storage access policy ka basic design kar sake.
**Concept:** Supabase Storage buckets, public vs private files, object path, file size/type limits aur storage RLS policies.
**Antigravity demo:** Booking app ka private profile-photo bucket create karo; authenticated user upload kare; owner/customer ke access rules verify karo; file URL/path ko profile record se link karo.
**Production check:** Private photo ko public bucket mein mat daalo. File type/size validate karo aur unnecessary personal documents collect mat karo.
**Homework:** Ek test image upload karo; unauthorized user se access deny hona verify karo.
**Next episode:** Kal Realtime aur Edge Functions ka use-case samjhenge.


### Day 36 — Fri, 05 Feb 2027 — Supabase Realtime aur Edge Functions: kab kya use karein?
**Story beat:** Owner ko nayi booking ka status jaldi dikhna chahiye, aur payment/AI jaise external calls ko secret ke saath server par chalna chahiye.
**Hook:** “Har update ke liye app ko baar-baar refresh karna zaroori nahi. Lekin har kaam realtime bhi nahi hona chahiye.”
**Viewer outcome:** Viewer Realtime event aur server-side function ka suitable use case choose kar sake.
**Concept:** Supabase Realtime database changes sun sakta hai. Edge Functions server-side integration/webhook logic aur secrets ke liye use ho sakte hain. Dono ka role aur limits.
**Antigravity demo:** Owner dashboard mein booking status update observe karo. Ek simple Edge Function ka plan/code generate karo jo server-side validation ya webhook-style task kare; function secrets configure karo.
**Production check:** Realtime ko authorization ka substitute mat banao. Edge Function mein secret rakho, app bundle mein nahi. Long-running AI endpoint ke liye Cloud Run choose karne ka reason next GCP segment mein aayega.
**Homework:** Decide karo tumhare app mein kaunsa event realtime hona chahiye aur kaunsa server-side function.
**Next episode:** Kal Supabase ke production setup, backup, offline behavior aur cost ka review hoga.


### Day 37 — Sat, 06 Feb 2027 — Supabase production checklist: backup, cost, offline aur secrets
**Story beat:** Prototype ke baad owner poochta hai: backups, offline, API keys aur monthly bill ka kya? Supabase production checklist banayenge.
**Hook:** “Database create karna backend ka end nahi. Ab data loss, access, cost aur network failure ki planning karo.”
**Viewer outcome:** Viewer production se pehle Supabase project ki risk/cost checklist bana sake.
**Concept:** Free vs paid limits, project pausing/availability, backup/restore options, database migrations, connection pooling, client configuration vs service-role secret, offline cache and sync truth.
**Antigravity demo:** Supabase dashboard mein usage/limits/backups settings inspect karo; sample cost assumptions banao; app ko flight mode mein test karke cached data aur unavailable booking action ka behavior dikhao.
**Production check:** Pricing, backup retention aur quota current plan/region ke hisaab se verify karo. Offline state mein unavailable slot ko confirmed booking mat dikhao. API secret APK mein nahi.
**Homework:** Supabase data backup/restore plan, expected usage aur offline behavior ka one-page note banao.
**Next episode:** Kal Firebase aur Google Cloud ka connection samjhenge — dono kyun dikhte hain?


## Phase 6 — Firebase + Google Cloud + Play testing (Day 38–44)

Day 40 se closed testing shuru — 12 testers, 14 din ka clock chalega taaki Day 60 launch realistic rahe.


### Day 38 — Sun, 07 Feb 2027 — Firebase aur Google Cloud: dono ka connection kya hai?
**Story beat:** Team Firebase console kholti hai aur Google Cloud project bhi dikhta hai. Dono ka relationship clear karenge taaki tools random na lagen.
**Hook:** “Firebase aur Google Cloud do alag random accounts nahi. Firebase project asal mein Google Cloud project ke saath linked hota hai.”
**Viewer outcome:** Viewer Firebase vs Google Cloud ka role samjhe aur existing Google Cloud project mein Firebase add/setup kar sake.
**Concept:** Firebase app-development services ka layer hai; Firebase project ek Google Cloud project hota hai jisme Firebase-specific configuration/APIs enable hote hain. Google Cloud Console se IAM, billing, APIs aur infrastructure manage hote hain.
**Antigravity demo:** Existing/new Google Cloud project aur Firebase console ka relationship walkthrough karo; Android app add karo; `google-services` config file/SDK setup explain karo. Project naming, environment separation aur package name verify karo.
**Production check:** Ek hi backend ka duplicate create mat karo. Firebase ke saath Supabase ka clear division maintain karo: Supabase data/Auth; Firebase operational SDKs.
**Homework:** Firebase project ko Android app se link karo; list likho ki Supabase kya handle karta hai aur Firebase kya.
**Next episode:** Kal Analytics events se samjhenge users booking flow mein kahan rukte hain.


### Day 39 — Mon, 08 Feb 2027 — Firebase Analytics: user app mein kya kar raha hai?
**Story beat:** Owner ko pata nahi customers booking flow mein kis step par drop kar rahe hain. Firebase Analytics events se product decisions samjhenge.
**Hook:** “Downloads dekhkar product improve nahi hota. Humein samajhna hai user app ke andar kaunsa kaam complete kar pa raha hai.”
**Viewer outcome:** Viewer meaningful analytics events define aur Android app se log kar sake.
**Concept:** Event vs user property, screen/feature funnel, consent/privacy considerations and event naming. Analytics ko surveillance nahi, product measurement ki tarah use karo.
**Antigravity demo:** `view_service`, `select_slot`, `start_booking`, `booking_confirmed` jaise events plan karo; Firebase Analytics SDK integrate karwao; DebugView/console mein event proof show karo.
**Production check:** Phone, email, booking notes ya sensitive personal data ko event name/parameters mein mat bhejo. Data minimization and consent/disclosure requirements verify karo.
**Homework:** Apne app ke 5 events ka event dictionary banao: name, trigger, purpose, allowed parameters.
**Next episode:** Kal Play Console mein app register karke closed test ka clock start karenge.


### Day 40 — Tue, 09 Feb 2027 — Closed testing start: 12 testers aur 14 continuous days
**Story beat:** App build ready hai, lekin Play Store ke naye personal account ke liye tester condition hai. Aaj Play Console closed test ka clock shuru karenge.
**Hook:** Play Store par publish karne ke liye kuch naye personal accounts ko pehle closed testing complete karni hoti hai. Is clock ko late start mat karo.
**Viewer outcome:** Viewer account eligibility check, app setup aur closed-test invitation process samjhe.
**Concept:** Google Play requirement for eligible new personal accounts: minimum 12 testers continuously opted in for at least 14 days before applying for production access. Account eligibility and dashboard instructions verify karo.
**Antigravity demo:** Play Console app setup, signed build upload, closed testing track aur tester opt-in steps show karo. Testers ko clear task sheet do.
**Production check:** 12 logon ki list banana enough nahi: testers ko continuously opted in rehna hai; current official requirements aur account dashboard check karo. Production approval guaranteed nahi.
**Homework:** Eligible account ho toh closed test launch karo; 12+ testers ki active opt-in status and feedback channel verify karo.
**Next episode:** Kal Crashlytics se test build ke crashes ko evidence ke saath diagnose karenge.


### Day 41 — Wed, 10 Feb 2027 — Firebase Crashlytics: app crash ko evidence se fix karo
**Story beat:** Beta tester bolta hai app achanak band ho gaya, lekin creator reproduce nahi kar pa raha. Crashlytics crash report se clues milenge.
**Hook:** “User bolta hai 'app band ho gaya'. Crashlytics batata hai crash kis build aur kis code path mein hua.”
**Viewer outcome:** Viewer Crashlytics add karke test crash/non-fatal error report dekh sake.
**Concept:** Crash report, stack trace, non-fatal error aur ANR ka beginner overview. Crashlytics product reliability ko observe karne mein help karta hai.
**Antigravity demo:** Firebase Crashlytics SDK integrate karo; controlled test crash bhejo; console mein report open karo; AI se stack trace explain karwao, phir Android Studio mein fix/test karo.
**Production check:** Production user data, tokens ya private booking detail logs mein mat bhejo. Test crash clearly label karo; crash-free percentage ko absolute zero-crash guarantee mat bolo.
**Homework:** Test crash verify karo aur ek sample error ke reproduce/fix steps likho.
**Next episode:** Kal Performance Monitoring aur Remote Config se app ko measure aur tune karenge.


### Day 42 — Thu, 11 Feb 2027 — Firebase Performance + Remote Config: measure karo, safely change karo
**Story beat:** App slow open hota hai aur owner ko har baar store update ke bina banner text badalna hai. Performance Monitoring aur Remote Config ka use dekhenge.
**Hook:** “App slow hai toh pehle measure karo. Har chhoti setting ke liye naya APK publish karna bhi zaroori nahi.”
**Viewer outcome:** Viewer basic performance trace dekhe aur safe Remote Config parameter create/test kar sake.
**Concept:** Performance Monitoring app start/network traces aur latency samajhne mein help karta hai. Remote Config selected parameters ko remotely change kar sakta hai; ye arbitrary new code download karne ka system nahi.
**Antigravity demo:** Performance SDK integrate karo; one slow network request measure karo; Remote Config se home banner/feature flag ka value change karke app refresh behavior dikhao.
**Production check:** Remote Config ke through security rules ya secret expose mat karo. Critical flows ke default safe values aur staged rollout rakho.
**Homework:** One measurable performance trace capture karo aur one harmless Remote Config parameter define karo.
**Next episode:** Kal Google Cloud Console mein billing, IAM, service accounts aur API enablement samjhenge.


### Day 43 — Fri, 12 Feb 2027 — Google Cloud basics: project, billing, IAM aur Secret Manager
**Story beat:** AI provider key ko app mein rakhna aasaan hai, par unsafe hai. Google Cloud IAM, service accounts, billing aur Secret Manager ka role samjhenge.
**Hook:** “Google Cloud sirf ek extra console nahi. Yahin se hum decide karte hain kaun kya access kar sakta hai aur bill kahan se aayega.”
**Viewer outcome:** Viewer Cloud project, enabled APIs, billing account, IAM role, service account aur Secret Manager ka purpose samjhe.
**Concept:** Least privilege IAM; user vs service account; API enablement; billing account; secrets and environment separation. Budget alerts warning hain, automatic spend stop nahi.
**Antigravity demo:** Cloud Console mein project, billing, required API aur limited service account setup walkthrough karo; Secret Manager mein demo secret add karo; secret access permission inspect karo.
**Production check:** Owner/admin access sab agents/services ko mat do. Service-account JSON ko git ya APK mein mat rakho. Cloud budget alert ko hard cap mat samjho; quota, instance limit aur alerting combine karo.
**Homework:** Project resource map banao: kaun sa service account kis resource ko access karta hai; AI spend ledger update karo.
**Next episode:** Kal Cloud Run par secure AI endpoint deploy karenge taaki API key app mein na aaye.


### Day 44 — Sat, 13 Feb 2027 — Google Cloud Run: AI API ke liye secure server-side endpoint
**Story beat:** Android app directly AI provider ko call kare toh key APK se leak ho sakti hai. Cloud Run secure server-side endpoint banayega.
**Hook:** “APK se API key chhupayi nahi ja sakti. Secret ko server par rakho aur app ko controlled endpoint do.”
**Viewer outcome:** Viewer Cloud Run ka role samjhe aur ek basic protected HTTPS endpoint ka architecture follow kar sake.
**Concept:** Cloud Run managed serverless platform hai jo HTTP service/container run kar sakta hai. Android client → Cloud Run → Secret Manager se API key → paid AI provider. User identity/token validation, rate limiting aur request validation server-side honge.
**Antigravity demo:** Minimal endpoint ka code plan/generate karo; Secret Manager secret binding, service account permissions aur Cloud Run deploy flow show karo. Test request bhejo; API key output/logs mein visible na ho.
**Production check:** Public unauthenticated AI endpoint unlimited spend create kar sakta hai. Auth, quotas, per-user rate limits, request validation, timeout aur max instances configure karo. Cloud Run billing/quotas current settings par depend karte hain.
**Homework:** AI request ka architecture draw karo aur batao key kahan stored hai, kaun endpoint call kar sakta hai aur spend kaise limit hoga.
**Next episode:** Kal isi secure endpoint ke through app ka first useful AI feature banayenge.


## Phase 7 — AI + production features (Day 45–50)

AI feature + notification demo wala chhota app isi phase me aayega.


### Day 45 — Sun, 14 Feb 2027 — App mein AI feature: paid model, real user value
**Story beat:** Customer ko pata nahi kaunsa service/slot choose kare. AI suggestion uski help karega, lekin booking decision user ke control mein rahega.
**Hook:** “App mein AI badge lagana feature nahi. AI tab valuable hai jab user ka real kaam aasaan ho.”
**Viewer outcome:** Viewer ek scoped AI feature ko paid model API se securely call kar sake aur cost/quality test kare.
**Concept:** In-app AI runtime vs AI coding assistant ka difference. Development ke liye Antigravity mein paid frontier model; app ke users ke liye server-side AI API request. Prompt input, output schema, latency, privacy and token budget.
**Antigravity demo:** Booking app ke liye “service/slot suggestion” feature implement karo. Android app request Cloud Run endpoint ko bheje; endpoint Secret Manager key se paid model call kare; structured suggestion wapas de. User accept/edit kare, AI direct booking create na kare.
**Production check:** AI model ko phone mein API key ke saath call mat karo. PII minimize/redact karo; per-user quota, max output, timeout, fallback aur spend log rakho. ₹5,000 max total budget ke ledger ko monitor karo; production traffic ka future bill usage ke hisaab se alag hoga.
**Homework:** AI feature ka input/output contract likho; 10 test prompts, 3 failure cases aur per-user limit define karo.
**Next episode:** Kal Firebase Cloud Messaging se reminder aur owner alert deliver karenge.


### Day 46 — Mon, 15 Feb 2027 — Firebase Cloud Messaging: useful push notifications
**Story beat:** Customer ko reminder aur owner ko new booking alert chahiye. FCM se relevant push notifications bhejenge, spam nahi.
**Hook:** “Notification tab value deti hai jab user ko sahi waqt par useful information mile.”
**Viewer outcome:** Viewer FCM registration token, server-side send path aur notification preference ka basic flow samjhe.
**Concept:** Firebase Cloud Messaging client SDK message receive karta hai; trusted server environment message send karta hai. Notification permission, topic/token targeting, deep links and user preference.
**Antigravity demo:** Booking reminder aur owner new-booking alert ka flow implement karo. Cloud Run/server-side function se test message send karo; foreground/background behavior aur deep link verify karo.
**Production check:** Server credentials APK mein nahi. Duplicate alerts, spam, wrong recipient aur sensitive content lock screen par dikhne ka risk test karo. User preferences and notification policy respect karo.
**Homework:** Har push ke liye trigger, recipient, payload, deep link, frequency and opt-out behavior likho.
**Next episode:** Kal payment flow ka policy-safe plan banayenge.


### Day 47 — Tue, 16 Feb 2027 — Payment flow: paisa lene se pehle rules samjho
**Story beat:** Owner advance payment lena chahta hai. Payment button se pehle category, policy, failure aur refund flow samjhenge.
**Hook:** Payment button lagana easy hai. Sahi payment route choose karna policy aur business decision hai.
**Viewer outcome:** Viewer payment categories aur test-mode flow plan kar sake, policy guess na kare.
**Concept:** Digital goods/services vs physical goods/real-world services; platform billing rules, payment provider and refunds at a conceptual level.
**Antigravity demo:** Booking app ke real-world service advance payment ka test-mode flow map karo; success, failure, cancel and refund states dikhao.
**Production check:** Google Play aur Apple payment policies category, region aur program ke hisaab se change ho sakti hain. Implementation se pehle current official rules aur provider terms check karo; legal/tax advice assume mat karo.
**Homework:** Apne app ke payment category, payer, refund path aur compliance questions ka one-page note banao.
**Next episode:** Kal privacy policy aur data collection ko user ke haq ke lens se review karenge.


### Day 48 — Wed, 17 Feb 2027 — Privacy: kam data lo, clear reason do
**Story beat:** Customer poochta hai: mera phone number aur booking history kyun le rahe ho? Data inventory aur deletion path transparent banayenge.
**Hook:** Jo data kaam ka nahi, use collect karna unnecessary risk create karta hai.
**Viewer outcome:** Viewer data inventory, purpose and deletion path define kar sake.
**Concept:** Data minimization, purpose limitation, retention, privacy policy, account/data deletion and third-party SDK disclosures.
**Antigravity demo:** Booking app ka data inventory banao; draft privacy policy ko checklist se review karo. Sunbo ka privacy-first approach example ke roop mein dikhao.
**Production check:** AI-generated policy ko legal guarantee mat samjho. App ke actual SDK/data flows se match karo; regional law and store policies verify karo.
**Homework:** Har collected field ke liye purpose, storage location, retention aur deletion method likho.
**Next episode:** Kal basic app security checklist run karenge.


### Day 49 — Thu, 18 Feb 2027 — Full-stack security checklist: Supabase + Firebase + Google Cloud
**Story beat:** Doosre user ki booking access ya public API key ka risk checklist mein pakda jaata hai. Supabase, Firebase aur Cloud Run ko saath review karenge.
**Hook:** “Security ek toggle nahi. Database, app, cloud endpoint aur logs — har layer ka apna rule hota hai.”
**Viewer outcome:** Viewer apne stack ka simple threat review karke top security gaps fix prioritize kar sake.
**Concept:** Supabase RLS and least privilege; Firebase config vs private credentials; Google Cloud IAM/service accounts; Secret Manager; Cloud Run authentication/rate limits; client validation vs server authorization.
**Antigravity demo:** Security review prompt se checklist generate karo; Supabase RLS policy tests, exposed-secret search, Cloud Run auth/limits aur log hygiene inspect karo. Sirf local/test environment par safe checks run karo.
**Production check:** Supabase service-role key, Firebase service-account private key, paid model API key kabhi APK/repository mein nahi. UI checks security boundary nahi; server enforce karega.
**Homework:** 15-point stack security checklist run karo aur top 3 issues ke fixes/owners likho.
**Next episode:** Kal app ka name/icon aur Play Store identity final karenge.


### Day 50 — Fri, 19 Feb 2027 — App name aur icon: pehli nazar mein value clear karo
**Story beat:** Store par user pehle icon dekhega, app ke andar ka code nahi. Brand ka first impression design karenge.
**Hook:** Store listing se pehle user icon aur naam dekhta hai. Confusing identity download ko rok sakti hai.
**Viewer outcome:** Viewer app name, icon concept aur first impression ko user benefit se align kar sake.
**Concept:** Name clarity, icon recognition at small sizes, brand consistency and accessibility.
**Antigravity demo:** Demo app ke 3 icon directions generate/compare karo; small-size preview aur name clarity test karo.
**Production check:** Icon asli product ko represent kare. Copyright/trademark conflicts check karo; misleading visual promises mat karo.
**Homework:** 3 icon concepts banao; 5 logon se poochho ki app kya karta hai aur kaunsa icon yaad rehta hai.
**Next episode:** Kal Crashlytics ke saath release-candidate crash QA aur regression testing karenge.


## Phase 8 — Testing + release readiness (Day 51–55)

Tod ke dekho — crash, har phone, tester feedback, production access.


### Day 51 — Sat, 20 Feb 2027 — Release candidate crash QA: Crashlytics se regression tak
**Story beat:** Tester ka app crash hua; creator ke paas vague complaint hai. Crashlytics evidence se reproduce/fix/regression test karenge.
**Hook:** “Launch se pehle crash ko hide nahi karna. Evidence collect karke reproduce aur fix karna hai.”
**Viewer outcome:** Viewer crash report, reproduction steps, fix verification aur regression test follow kar sake.
**Concept:** Crash severity, stack trace, ANR, non-fatal issue, release build vs debug build and known-issue log.
**Antigravity demo:** Crashlytics mein controlled test issue open karo; paid model se explanation maango; root cause verify karo; one fix implement karke release candidate build retest karo.
**Production check:** AI ka proposed fix automatically approve mat karo. Crash reporting mein sensitive data/token log na ho; critical crash/data-loss issues release blocker hain.
**Homework:** 10 failure scenarios run karo; issue, reproduction steps, severity, fix and regression result record karo.
**Next episode:** Kal low-end device, screen size aur slow network par app tod ke dekhenge.


### Day 52 — Sun, 21 Feb 2027 — Har phone par test: low-end device bhi real user hai
**Story beat:** App creator ke phone par chalta hai lekin slow network aur low memory par fail hota hai. Realistic device matrix test karenge.
**Hook:** Tumhare naye phone par app chalna enough nahi. Small screens, slow internet aur old devices bhi test karo.
**Viewer outcome:** Viewer device matrix bana sake aur compatibility issues prioritize kar sake.
**Concept:** Screen sizes, OS/API levels, memory/performance, font scaling, network latency and accessibility.
**Antigravity demo:** Demo app ko small screen, larger font, slow network aur available lower-end device/emulator par test karo.
**Production check:** Sirf apne flagship phone se compatibility claim mat karo. Supported device/OS range document karo.
**Homework:** At least 3 distinct device/profile combinations par core flow test karo.
**Next episode:** Kal testers ke feedback se release blocker identify karenge.


### Day 53 — Mon, 22 Feb 2027 — Tester feedback + Analytics: kaunsa bug pehle fix karna hai?
**Story beat:** Testers ke feedback mein bug, confusion aur feature requests mix hain. Analytics aur evidence se release blockers choose karenge.
**Hook:** “Har suggestion feature nahi banta. Pehle woh fix karo jo user ko booking complete karne se rokta hai.”
**Viewer outcome:** Viewer tester feedback ko reproducible bug, usability issue aur feature request mein classify karke priorities choose kar sake.
**Concept:** Severity, frequency, funnel drop-off, expected vs actual behavior and release blocker vs later improvement.
**Antigravity demo:** Anonymized tester reports aur Firebase Analytics event summary ko AI se categories mein sort karwao; top 3 fixes choose karo; one fix implement/verify karo.
**Production check:** Tester email, phone, private booking notes ya personal data prompts mein paste mat karo. Analytics events useful evidence hain, lekin small sample se universal conclusion mat nikalo.
**Homework:** Five feedback items anonymize karo; issue type, severity, proof and next action likho.
**Next episode:** Kal closed-test evidence ke saath Play Console production access apply karenge.


### Day 54 — Tue, 23 Feb 2027 — Production access ke liye apply: test proof aur honest answers
**Story beat:** 14 din ki tester condition poori ho chuki hai, lekin production access automatic nahi milta. Play Console par evidence ke saath apply karenge.
**Hook:** 14 din complete hone par apply kar sakte ho — lekin approval automatic nahi. Test quality aur app readiness explain karni hogi.
**Viewer outcome:** Viewer production access application ke questions aur evidence prepare kar sake.
**Concept:** Eligible new personal account testing requirement; 12 testers continuously opted in for 14 days; app/testing/readiness questions.
**Antigravity demo:** Play Console dashboard par eligibility verify karo; testing summary, feedback, bug fixes aur app purpose ke honest answers prepare karo.
**Production check:** Application review often takes around seven days or less but can take longer; additional testing may be requested. Never promise a fixed approval date.
**Homework:** Eligible ho toh apply karo; warna current status, remaining requirement aur next action document karo.
**Next episode:** Kal Play Console ke testing tracks, app signing aur production rollout ko samjhenge.


### Day 55 — Wed, 24 Feb 2027 — Google Play Console deep dive: test tracks se production rollout tak
**Story beat:** Creator sochta hai APK upload kar diya toh publishing ho gayi. Play Console signing, testing reports, release tracks aur rollout steps samjhenge.
**Hook:** “APK banana aur Play Store par release manage karna do alag skills hain. Aaj Play Console ka full route samjhenge.”
**Viewer outcome:** Viewer Play Console ke core areas aur release sequence ko samajh sake.
**Concept:** App setup, package name, app signing/Play App Signing, internal/closed/open testing tracks, release artifact, version code, pre-launch report, store listing, policy declarations, production access and staged rollout. Current account par available options verify karo.
**Antigravity demo:** Console ke relevant pages walkthrough karo; release checklist aur notes AI se organize karwao; test track build status aur pre-launch report review karo. Production rollout ko approval/eligibility status ke mutabik explain karo.
**Production check:** Track/status ko galat label mat karo. New personal account ki testing requirement aur production access separate approval step hai; review timeline guaranteed nahi.
**Homework:** Apne Play Console app ke liye release checklist banao: signing, testing, report, listing, declarations, access and rollout.
**Next episode:** Kal store listing ko customer ke outcome ke around likhenge.


## Phase 9 — Google Play publishing (Day 56–60)

Listing, screenshots, declarations, final checklist, release-ready milestone.


### Day 56 — Thu, 25 Feb 2027 — Play Store listing: features nahi, user ka outcome becho
**Story beat:** App achha hai, par listing padhkar user ko nahi samajhta ki fayda kya hai. Description ko customer outcome ke around likhenge.
**Hook:** Listing mein user ko samajh aana chahiye ki app kiski problem solve karta hai.
**Viewer outcome:** Viewer accurate title, short description aur full description draft kar sake.
**Concept:** Audience, primary benefit, proof, feature-to-benefit copy and keyword clarity.
**Antigravity demo:** Booking app ki listing AI se draft karwao; har claim ko actual working feature se match karo.
**Production check:** Unsupported claims, fake ratings, exaggerated promises aur feature misrepresentation avoid karo.
**Homework:** App ka title, short description aur 3 benefit-led bullets draft karo.
**Next episode:** Kal real screenshots ko ek short product story mein arrange karenge.


### Day 57 — Fri, 26 Feb 2027 — Store screenshots aur video: asli product dikhao
**Story beat:** Screenshot sirf app ka photo nahi, product story ka visual sequence hai. Real build se four-to-six screenshots banayenge.
**Hook:** Screenshot user ko product ka proof deta hai. Mockup mein woh feature mat dikhana jo app mein hai hi nahi.
**Viewer outcome:** Viewer 4–6 purposeful store screenshots plan kar sake.
**Concept:** Screenshot story, sequence, readable captions, device framing and truthful representation.
**Antigravity demo:** Demo app ke screenshots capture karo; first screenshot par main benefit, baaki par core flow explain karo.
**Production check:** Current store asset dimensions and policy requirements upload se pehle Play Console mein verify karo. Screenshots real build se match hon.
**Homework:** At least 4 clean screenshots prepare karo aur har ek ke liye one-line benefit likho.
**Next episode:** Kal Data safety aur policy declarations ko actual data practice se match karenge.


### Day 58 — Sat, 27 Feb 2027 — Data safety aur policy forms: har jawab sach hona chahiye
**Story beat:** Data Safety form mein galat tick user trust aur app review dono ko affect kar sakta hai. SDK/data inventory se truthful answers banayenge.
**Hook:** Ek galat declaration trust aur approval dono ko risk mein daal sakta hai. Form ko code aur SDK ke against verify karo.
**Viewer outcome:** Viewer store disclosures ko actual data collection/sharing behavior se map kar sake.
**Concept:** Data types, collection, sharing, security practices, deletion links, permissions and privacy URL.
**Antigravity demo:** Demo app ka data inventory aur SDK list use karke relevant declarations walkthrough karo; uncertainty clearly mark karo.
**Production check:** Form ko AI se blindly fill mat karwao. App behavior, third-party SDKs aur current official policy ke basis par developer khud verify kare.
**Homework:** Apne app ka data safety worksheet complete karo aur each answer ka evidence note karo.
**Next episode:** Kal launch se pehle feature freeze aur final release checklist hogi.


### Day 59 — Sun, 28 Feb 2027 — Launch se ek din pehle: feature freeze aur final checklist
**Story beat:** Launch ke ek din pehle naya feature add karne ka temptation hai. Feature freeze aur go/no-go checklist apply karenge.
**Hook:** Launch se ek din pehle naya feature add karna risk badhata hai. Aaj sirf known issues aur release evidence check karo.
**Viewer outcome:** Viewer go/no-go checklist apply kar sake.
**Concept:** Crash/stability, login, access control, data persistence, privacy, store listing, support contact and rollback/update plan.
**Antigravity demo:** Demo app par full checklist chalao; known issue register, release notes aur monitoring plan show karo.
**Production check:** Unresolved critical security/data-loss issues ke saath launch mat karo. Production access pending ho toh release ko wait state mein rakho.
**Homework:** Final checklist complete karo; go/no-go decision aur blockers publish karo.
**Next episode:** Kal outcome share karenge: public release approved ho toh release, warna transparent status and next steps.


### Day 60 — Mon, 01 Mar 2027 — Day 60: app launch — ya production approval tak ka honest milestone
**Story beat:** 60 din pehle sirf idea tha. Aaj hum actual release status, proof, pending approvals aur next maintenance steps ke saath journey close karenge.
**Hook:** 60 din pehle sirf idea tha. Aaj humare paas tested app, store assets aur production release ka clear next step hai.
**Viewer outcome:** Viewer ko complete journey, delivered artifact, actual store status aur next maintenance steps dikhein.
**Concept:** End-to-end recap: product decision, native app, backend, auth, privacy, testing, store preparation and release operations.
**Antigravity demo:** Agar production access/review approve ho chuka hai toh production rollout karo. Agar pending hai toh closed-test/prod-access status, submitted build aur next steps transparently dikhao.
**Production check:** Public Play Store availability sirf tab claim karo jab listing live ho. Launch ke baad crash, reviews, support, analytics aur updates monitor karo.
**Homework:** Apna app/link share karo jab publicly live ho; warna tester/launch update share karo aur next release date status ke basis par announce karo.
**Next episode:** 7 March ke 5-hour live mein ek fresh idea ko audience ke saath blueprint se closed testing tak le jayenge.



---

## 5-hour live build — Sunday, 7 March 2027

Ye din poori series ka final exam hai. Viewer ko pehle se bolna hai: **is din ₹2,500–₹5,000 max ready rakho, sirf coding AI subscription ke liye. Teaching free hai. Total budget ₹5,000 max ke andar plan karke aana.**

| Hour | Segment | Deliverable |
|---:|---|---|
| 1 | Idea + blueprint | Audience idea select; user, problem, core flow, scope, acceptance criteria |
| 2 | UI screens | Antigravity + paid model se Compose screens, navigation, form, loading/empty/error states |
| 3 | API + database + auth | Supabase schema, Auth, RLS, ek real booking flow |
| 4 | Testing + polish | Core flow run, ek bug fix, permission/privacy/security checklist; Firebase/Cloud ka overview |
| 5 | Play Console + Q&A | Signing, closed-test track, listing checklist, eligibility, sawaal-jawab |

**Live-session truth:** Naya eligible personal account ho toh app usi 5 ghante me publicly live hoga, ye promise nahi karna. Closed testing tak ka result promise karo — 12 testers, 14 din continuous opt-in, phir production-access review. Swift/Mac wala sawaal aaye toh wahi jawab: process almost same, Mac chahiye.

## Creator production system

- Har episode se pehle: one-sentence outcome, cold open, Rohit ka sawaal, analogy, Antigravity prompt, expected diff, verification test, production rule, cliffhanger — sab ready.
- Batch record karo, minimum 3-video buffer rakho. Day 1 kal launch ho toh buffer impossible hai — ya launch shift, ya pehla hafta roz shoot-edit ka pressure accept karo.
- Har episode known-good Git commit/tag se shuru. Random uncommitted state se record mat karo.
- Real work dikhao: agent ka plan, diff, Android Studio build, phone pe test, result. Fake success nahi. Error aaye toh diagnose karke dikhao.
- **Cost ledger har video me:** paid model/subscription, runtime AI requests, launching/testing kharcha — alag-alag lines, total ₹5,000 max ke against.
- Secrets protect karo: API keys, service-role keys, tester emails, personal data, billing details blur.
- Ek hi vocabulary: Supabase = backend/data, Firebase = app services, Google Cloud = project/IAM/secure compute, Antigravity = AI workspace, paid frontier model = code generation. Roz tool mat badlo.

## Weekly viewer deliverables

| Checkpoint | Viewer ke paas kya hona chahiye |
|---|---|
| Day 7 | One-page problem statement, user story, blueprint, screen list |
| Day 14 | Setup ready, AI workflow samajh aa gaya, budget ledger template (paisa abhi nahi lagaya), Git checkpoint |
| Day 22 | Compose screens, navigation map, validated form, UI review |
| Day 30 | Working Android prototype + known-gap list |
| Day 37 | Supabase schema, Auth, RLS, cost/backup note |
| Day 44 | Firebase services setup, Cloud Run endpoint architecture, closed test status |
| Day 50 | AI feature, push, payment/privacy/security decisions, app identity |
| Day 55 | Release candidate, crash/device evidence, production access status |
| Day 60 | Release-ready build, sachhi store listing, actual launch status |
| 7 March live | ₹2,500–₹5,000 max ready (coding AI subscription), apna blueprint saath me |



## Metrics that matter

- **Learning:** homework comments, viewer builds/screenshots, specific sawaal, repeat participation.
- **Content:** first-30-second retention, average view duration, returning viewers, saves/shares.
- **Community:** relevant comments, tester volunteers, feedback quality, live attendance.
- **Product:** core booking flow completion, RLS negative tests, unresolved critical bugs, crash reports, tester opt-in continuity, review status.
- **Budget:** total spend ₹5,000 max ke against, per-feature AI runtime usage, unexpected bill alerts.
- Subscriber target goal hai, guarantee nahi. Technical honesty number se upar.

## Policy checkpoints (filming/submission se pehle re-check)

- Eligible naye personal Play Console accounts (13 November 2023 ke baad bane) ko production access se pehle kam se kam 12 testers ke saath 14 din continuous closed test chahiye. Production-access review aam taur pe 7 din ya kam me hota hai, zyada bhi lag sakta hai. Apne account ki eligibility Play Console dashboard me confirm karo.
- Swift/iOS ke liye Mac chahiye; Apple side ke fees/kharche ₹5,000 budget ke bahar hain, alag se verify karo.
- Model availability, plan limits, pricing aur Play rules badal sakte hain — recording se pehle official docs/pricing re-check karo.

**Sources:**
- Google Play — App testing requirements for new personal developer accounts: https://support.google.com/googleplay/android-developer/answer/14151465
- Google Play — Prepare and roll out a release: https://support.google.com/googleplay/android-developer/answer/9859348
- Google Antigravity: https://antigravity.google/ aur pricing: https://antigravity.google/pricing/
- Android Studio: https://developer.android.com/studio
- Supabase Auth: https://supabase.com/docs/guides/auth
- Firebase products: https://firebase.google.com/products
- Google Cloud Run: https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run
- Google Cloud Secret Manager: https://docs.cloud.google.com/secret-manager/docs/overview
- Apple Developer Program enrollment: https://developer.apple.com/help/account/membership/program-enrollment/

## Day 1 se pehle lock karne wale decisions

1. **Launch date confirm karo** — roadmap Day 1 = 1 January 2027 assume karta hai. Kal launch hai toh announcement Short aur 3-video buffer ka plan aaj hi fix hoga.
2. **Paid coding AI route lock karo** — Antigravity me kaunsa paid frontier model/plan, INR pricing aur usage limits verify karke. Viewer ke liye live day pe ₹2,500–₹5,000 ke andar kaunsa subscription recommend hoga, ye pehle se pata ho.
3. **Budget ledger format** — ₹5,000 max total ke against har kharcha kis line me jayega (subscription, launching, testing, initial AI bills).
4. **Demo app scope lock** — booking flow fixed, non-essential features pehle release se bahar. Day 1 pe final app nahi bana hoga, toh blueprint dikhana hoga, final app ka jhootha demo nahi.
5. **Channel rebrand** — banner/description abhi cross-platform bolte hain; native-only + director wali positioning se match karo, approval ke baad hi change.
6. **Play Console eligibility** — account type, creation date, identity verification, dashboard requirements check karke launch promise lock karo.
7. **Rohit ka character lock** — kaun play karega, tone kaisa hoga. Yahi character 60 din chalega.

## Core message

**AI se code generate karna skill ka ek part hai. Real skill hai sahi problem choose karna, AI ko director ki tarah brief dena, output verify karna, data secure rakhna, kharcha control karna aur Play Store pe sachha product publish karna — quality se bina compromise kiye, aur viewer se bina ek paisa liye.**
