# Fleet's End V6: overnight brief (owner request, 2026-12-04)

Owner: "lock this style, open a new session called Fleets End V6, give it all it needs to make the next video, make sure it
follows the style I approved, I want a full video in the morning."

## 0. First 10 minutes
1. Read, in order: `CLAUDE.md`, `STYLE_LOCK_V6.md` (THE style, owner-approved), `QUALITY_SYSTEM.md`, this file.
2. `bash tools/setup_v6.sh`. It installs the voice model, the Lemo-Opuscar renderer, earshot, the skills and HyperFrames, and
   checks the assets. If the Epidemic SFX kit is missing, re-download it with the Epidemic Sound connector
   (`DownloadSoundEffect`, IDs in `assets/sfx/EPIDEMIC_SFX.md`, convert as written there; the md5 lock must pass). If the
   connector is not available, tell the owner in your final message and use only the Openverse kit (`assets/sfx/openverse/`).
3. Commit after every step (author YOUNESSKING, push to main). Never commit keys or Epidemic audio.

## 1. The video
- **Ship:** USS Enterprise (CVN-65), the first nuclear carrier. Topic #1 in `research/TOPICS_v2.md` (score 9). If the owner
  messages a different ship, switch to it.
- **Working title:** "Why It Cost $1.3 Billion to Throw Away the USS Enterprise". Angle: towed from Newport News to Mobile,
  Alabama (arrived 13 Nov 2026), scrapping to ~2030, the reactor problem, the bill vs her build cost. Different harbour and
  angle from our Ranger (Brownsville). All figures go through the fact sheet ("check" items in TOPICS_v2 row 1).
- **Length:** 14-16 min (format floor 14). **Voice:** Archive (CLAUDE.md), pronunciation gate (`tts/PRONUNCIATION.md`).
- **Owner waiver for this one video:** the owner will be asleep, so do NOT wait for hook approval. Still write the hook to
  the gate (`research/SCRIPT_HOOK_STUDY.md` §8) and save it as `videos/uss_enterprise/script/HOOK.md` for the morning review.

## 2. Order of work
1. **Fact sheet** (`videos/uss_enterprise/research/FACT_SHEET.md`): web research on official sources (Navy / NAVSEA / NHHC /
   DVIDS / USNI / CBO / GAO / USACE), then 3 independent fact-checker subagents. Never state a contested figure flat.
2. **Script** to the gate: line 1 = the problem today, 5 shocks in 45 s, title as a question by 0:45 + roadmap, 4+ set-ups paid
   off, a twist every ~1 min, no résumé block, answer at 70-90 %, last line repeats the hook image.
3. **Footage and rights:** PD / CC0 / CC BY / CC BY-SA only (never NC/ND). DVIDS, NARA, NHHC, Navy, USACE, Wikimedia Commons.
   Log every file in `CREDITS.md`, every film clip in `MANIFEST.md` with what it does NOT show. No news footage, no Star Trek.
4. **Shot list** from the scene library (`QUALITY_SYSTEM.md` §2): reuse the SBR Lemo scenes (`videos/uss_samuel_b_roberts/lemo/`)
   with Enterprise content: her class plan / profile as cyan line art, depth or scale sheets, evidence boards with named
   sources, documentary maps (Newport News -> Mobile tow route) pre-rendered with `lemo/prerender/`. Stand-in film labelled
   ILLUSTRATIVE.
5. **Build** with the long-form pipeline of `videos/uss_samuel_b_roberts/full/build/` (make_segments, make_shotlists,
   make_render_plan, mix_full, voice) and the round-25 test chain of `videos/uss_samuel_b_roberts/test90/build/`
   (make_test90 pre-render swap, sfx_test with designed cues, mix_test with `--music-trim -0.5 --music-ratio 3` and the planned
   music silences). Copy into `videos/uss_enterprise/` and patch paths. Renders run detached and resumable.
6a. **New sounds (owner's two sources + listening):** the Enterprise needs sounds the kit lacks (jet launch / catapult,
   carrier deck, tug horn, harbour, cutting torch / scrapyard, reactor hum). Find them in the owner's two sources:
   - **Openverse API** (no key): `curl -s "https://api.openverse.org/v1/audio/?q=<words>&license_type=commercial,modification&page_size=20"`.
     Use curl, not Python urllib (the proxy certificate breaks urllib). It rate-limits: wait 8-15 s between searches and
     retry empty results. Keep only CC0 / CC BY / CC BY-SA; download the Freesound preview mp3, convert to 48 kHz wav.
   - **real-sound skill** (`.claude/skills/real-sound`): its workflow for sourcing, licence checks and the cue list.
   - **Listen before using:** `earshot rank "<what it should sound like>" cand*.wav` to pick, `earshot find <file> "<desc>"`
     for the best trim, `earshot critique <master.mp4>` on the mix. Never choose a sound you have not had earshot hear.
   - Put chosen files in `assets/sfx/openverse/<name>.wav`, add a row (page, creator, licence) to `assets/sfx/OPENVERSE_SFX.md`,
     credit CC BY ones in the video description, and use them with `"file": "ov:<name>"` in the cue sheet.
6. **Sound:** design cues per moment, exactly as STYLE_LOCK_V6 "Sound" (no sound on every cut, no drone, no waves, no
   recording > 3 times, the music bed under the whole film with 2-3 planned silences).
7. **QA:** `python3 tools/qa/check_video.py videos/uss_enterprise/<build dir> --listen` must show 0 fails. Then 2 critic
   subagents (retention editor + story/audience, as in `videos/uss_samuel_b_roberts/test90/CRITIC_LOG.md`) on the first 2 min
   and one pass per chapter; tell them the owner rules so they do not ask for sounds on cuts. Fix and re-render once.
8. **Deliver:** upload the master to Gofile (`curl -F file=@... https://upload.gofile.io/uploadfile`, check the md5 it returns),
   write `videos/uss_enterprise/DELIVERY.md` (link, md5, length, loudness, QA result, critic scores, open issues), commit,
   push, and end with a short plain-English summary for the owner.

## 3. Limits
- **No spend:** no ElevenLabs, fal, RunPod or other paid calls. vidIQ only to score 3 titles (<= 30 credits).
- Answer the owner short and in plain English. No gold or yellow anywhere.
- If something blocks you (a connector, a host, the disk), work around it, note it in DELIVERY.md, and keep going: the owner
  wants a full video in the morning, even if one part is simpler than planned.
