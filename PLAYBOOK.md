# Chart Snack – daily production playbook

Owner: Kurai (German speaker – talk to him in German). Channel language: English.
Goal: grow fast, pay for the Claude Max plan ($100/month) first via TikTok Creator Rewards, then grow side income.

## Channels
- YouTube: "Chart Snack", handle @chartsnacks, channel id UCxB9MReuCcVlW8DODL6L_0w (Studio: https://studio.youtube.com)
- TikTok: @chartsnack (Studio: https://www.tiktok.com/tiktokstudio/upload)
- Both are logged in inside the Claude desktop app's built-in browser on Kurai's PC "timo". Use the built-in browser tools.
- Kurai gave full permission to upload, schedule and publish, and to change anything on both channels.

## German channel (since 2026-11-10)
- TikTok @chartsnackde ("ChartSnackDE"), logged in inside Kurai's Chrome → use the Claude in Chrome tools (mcp__claude-in-chrome__*), NOT the built-in browser (TikTok web has no account switching; the built-in browser stays on @chartsnack).
- Same upload pipeline as TikTok EN (Cloudinary URL → inject into input[type=file], caption via execCommand, hashtags typed, schedule). Chrome must be open on the PC.
- German cut per episode: episodes/de/deNN.py (template de01.py), 25 s, German on-screen text (German number format 1.000 / 0,5 via scenes.fmt when DE), German VO with numbers written out as words, ends "Folge für mehr". Build: `python3 episodes/de/deNN.py de` → out_de/, queue/deNN.mp4.

## Voices
- huggingface.co / hf.co are allowed in the sandbox since 2026-11-11 (Kurai's settings). Candidates for German:
  - chatterbox-tts (pip, MIT) multilingual, voice clone from /home/claude/tts/thorsten_ref.wav (12 s of real Thorsten-Voice recordings, from HF dataset Thorsten-Voice/TV-24kHz-Neutral shard 0). Slow on CPU (~7x realtime). lib voice "chatterbox:de:<ref.wav>"; synthesized sentence by sentence (otherwise endings get cut).
  - Thorsten-Voice/Kokoro (HF, Apache-2.0, German Kokoro fine-tune): tools/tvk.py, runs in venv /home/claude/tvenv (pip install --no-deps kokoro==0.7.16 + torch from system), G2P via piper's espeak. Fast.
- Cloudinary uploads work directly from the sandbox: `curl -X POST https://api.cloudinary.com/v1_1/lxthmsnt/video/upload -F file=@queue/x.mp4 -F upload_preset=chartsnack_upload` → secure_url (no browser needed).
- English: Kokoro am_michael (speed 1.1). German: Piper "de_DE-thorsten-high" (CC0, commercial use OK) via `pip install piper-tts`; models come from GitHub (HuggingFace is blocked in the sandbox):
  `mkdir -p /home/claude/tts/piper && cd /home/claude/tts/piper && curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-de_DE-thorsten-high.tar.bz2 | tar xj`
  (also available: thorsten_emotional-medium with speaker ids e.g. #6 surprised, kerstin-low (CC0). Do NOT use pavoque (NC) or XTTS/F5 (non-commercial).)
- lib.VOICE selects the engine ("kokoro:<voice>" or "piper:<model>[#speaker]"); `run()` mode "de" switches to Thorsten automatically.
- All voiceovers go through lib.VO_FX (highpass, EQ presence, compressor) before the mix – clearer on phone speakers.

## Format
- Animated data shorts, 1080x1920, 30 fps. YouTube: 60–70 s.
- TikTok (since 2026-11-09, test): separate 25–35 s cut per episode (template tools/tt/tt04.py, tt05.py: hook text visible at frame 0, 3–4 fast steps, payoff + "Follow for more"). Reason: avg watch time on TikTok was ~2 s with 0–2 views; the account first needs reach and retention, Creator Rewards (>1 min) comes later. Re-evaluate once TikTok views take off.
- Strong hook in the first 2 s ("X = Y. So how long/big is Z?"), counters, bars, timelines, reveal, recap, outro "Follow Chart Snack".
- English AI voiceover (Kokoro, voice am_michael, speed 1.1) + self-generated music/SFX (no licensed music).
- Facts must be correct (check numbers; prefer pure math or stable, well-known figures). No sources needed in the description.
- Clickbait hooks OK, but title/description must not promise things the video doesn't deliver.
- Money/health topics OK as data, never as advice.
- NO gambling topics (Kurai, 29.11.2026: they get TikTok strikes): no lottery/Lotto/Powerball, jackpots, casino, roulette, poker, slot machines, sports betting, "bet $X" framings – not in videos, hooks, captions, hashtags (#lottery etc.) or "Next:" outro teasers. Applies to EN + DE (de03 "Lotto 6 aus 49" is dropped). Pure probability with coins/dice/cards is fine only without betting/money-winning framing.
- Descriptions must NOT reveal the answer. End with a "guess before the end" prompt + hashtags.
- Hashtags: TikTok 6–8 per video (mix: 2 broad like #fyp #foryou, 2–3 format like #facts #didyouknow #learnontiktok, 2–3 topic-specific like #space #money), YouTube 5–7 incl. #shorts. Only relevant tags – no unrelated trending tags.
- Thumbnail/cover: choose a frame from the middle with a big number on screen (not the dark first frame).
- Each video: new topic, new research. Vary categories (numbers, money, space, geography, animals, everyday life, history).

## Tools (this repo)
- `tools/lib.py` – render kit (drawing helpers, scene renderer, music, voiceover, `build()`).
- `tools/example_ep02.py` – a complete episode script to copy.
- Setup in a fresh session:
  ```
  pip install --break-system-packages -q kokoro-onnx soundfile
  mkdir -p /home/claude/tts && cd /home/claude/tts
  curl -sL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  curl -sL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
  ```
  lib.py expects itself at /home/claude/chartsnack/lib.py (copy it there) and fonts Poppins (preinstalled).
- Before rendering everything: render stills of the busiest moments and look at them. Voice lines must report "OK" (fit their scene).

## Upload pipeline (no file dialog)
1. Commit the final mp4 to this repo under `queue/epNN.mp4` and push (main).
2. YouTube Studio: open upload dialog (Erstellen → Videos hochladen), then in page JS:
   fetch `https://raw.githubusercontent.com/chartsnack/chartsnack-media/main/queue/epNN.mp4` → File → DataTransfer → set `input[type=file].files` → dispatch `change`.
   Then: title, description, "Nein, nicht speziell für Kinder", Mehr anzeigen → KI-Frage "Ja", Weiter ×3, Sichtbarkeit: schedule (Veröffentlichungszeitpunkt festlegen) or Öffentlich.
3. TikTok blocks GitHub (CSP). Use Cloudinary (cloud `lxthmsnt`, unsigned preset `chartsnack_upload`):
   in the Cloudinary console tab (https://console.cloudinary.com) run JS: fetch the raw GitHub file, POST FormData(file, upload_preset, public_id) to `https://api.cloudinary.com/v1_1/lxthmsnt/video/upload` → `secure_url`.
   On https://www.tiktok.com/tiktokstudio/upload: fetch the secure_url → File → inject into `input[type=file]`.
   Caption: focus the `[contenteditable=true]`, select all, Delete, type text, then type each hashtag followed by a space.
   Schedule: radio "Zeitplan" (confirm "Erlauben"), time picker `.tiktok-timepicker-option-list` (hours list, minutes list in 5-min steps), button "Planen". Or "Veröffentlichen" for now.
   Set the tab viewport to 1400x1000 while working, reset to desktop afterwards.
4. Times (Europe/Berlin): since 2026-11-11 TWO posts per day on both platforms: 12:00 and 19:00.
   Always continue from the last scheduled slot in LOG.md (no gaps, no double slots).
   Cloudinary upload also works from the YouTube Studio tab (console.cloudinary.com may log out).
   YouTube date picker only renders when the browser tab is in front (tabs_select first).

## Log
Append one line per published video to `LOG.md`: date, ep, topic, YouTube id, TikTok status.

## Notes learned
- TikTok profile is set up (name, bio, logo). Done.
- TikTok AI label: NOT set (Kurai's decision). Published TikToks cannot change the label afterwards (edit page has no toggle).
- TikTok scheduling via JS: date = click the yyyy-mm-dd input, then click `span.day.valid` with the day number; time = click the hh:mm input, then in `.tiktok-timepicker-option-list` (hours, then minutes) click the CHILD element of the option (`(opt.querySelector('*')||opt).click()`), verify input values before clicking "Planen".
- If "Weiter und veröffentlichen?" appears after "Planen", click "Abbrechen", wait ~30 s until "Keine Probleme gefunden", then "Planen" again.
- YouTube upload dialog opens directly via https://studio.youtube.com/channel/UCxB9MReuCcVlW8DODL6L_0w/videos/upload?d=ud
- Hook scene: make the first text visible at t=0 (appear start < 0) so the auto cover/first frame isn't dark.
- TikTok post ids appear in the content page HTML in row order (newest-scheduled first) – useful to identify rows.

## Learnings (2026-11-09)
- YouTube viewed-vs-swiped: ep01 seconds 55 % viewed, ep02 money 42 %, ep03 car-to-moon 9 % (dead). Big-number / money comparisons work; travel/space framing did not.
- TikTok: 60 s versions got 0–2 views; first 25 s cut (tt04 paper) got 441 views + 3 comments in 2 h. Keep TikTok at 25 s.
- Every new episode (from ep06): one file builds both versions: `python3 epNN.py yt` (60–65 s, out/) and `python3 epNN.py tt` (25 s, out_tt/). Template: episodes/ep06.py, uses lib.run().
- YouTube version gets the subscribe moment: 2.5 s scene `sub_scene()` before the last big reveal, VO "Subscribe for more.", and `outro_next("<teaser of next episode>")` at the end. Description ends with "A new chart snack every day – subscribe so you don't miss the next one."
- TikTok version: no subscribe scene, ends with "Follow for more".
- Hook text must be fully visible at frame 0 (no fade-in on the first scene).

## Learnings (2026-11-10, weekly run)
- YouTube has a DAILY UPLOAD LIMIT for unverified channels: after ~10 uploads in one day the dialog shows "Tägliches Upload-Limit erreicht" (done button disabled). Spread uploads: max ~9 per night, or Kurai verifies identity (Studio → Überprüfung starten, phone) to raise it. Failed/abandoned upload attempts count too.
- If the Claude desktop window is minimized/the Browser pane hidden, requestAnimationFrame never fires: YouTube's upload dialog stays width 0, TikTok's time picker updates very late. Fix: run this in the tab before opening dialogs:
  `window.requestAnimationFrame = cb => setTimeout(()=>cb(performance.now()),16); window.cancelAnimationFrame = id => clearTimeout(id);`
  On YouTube load /videos/short (no ?d=ud), patch, then open the dialog in-page (click ytcp-button "Erstellen" → item "Videos hochladen"). Keep the same page for all uploads (close success dialog with ytcp-button#close-button).
- Browser pane tabs need a size: if innerWidth is 0, call resize_window (e.g. 1280x900) on that tab.
- YouTube text: focus #textbox, getSelection().selectAllChildren(el), document.execCommand('insertText', false, text). Close hashtag suggestion popups: ytcp-social-suggestions-dropdown tp-yt-paper-dialog .close().
- YouTube date without calendar: open #datepicker-trigger, set the dd.mm.yyyy input + its tp-yt-paper-input .value, then dpkr=document.querySelector('ytcp-date-picker'); dpkr.onDateTextChange({target:paperInput, detail:{value}}); dpkr.onFormSubmit(new Event('submit')). Time: focus+select the time input in ytcp-datetime-picker via JS, then computer "type" "19:00" + Return. Verify both before #done-button.
- TikTok: typing emojis with the computer "type" action crashes the editor ("Es ist etwas schiefgelaufen"). Insert caption text+emoji with execCommand('insertText'), then type hashtags one by one with the computer tool.
- TikTok "Weiter und veröffentlichen?" dialog with "Jetzt veröffentlichen": never click that (would publish now). If the check hangs on "Überprüfung läuft" for >10 min, reload the upload page and re-inject the same Cloudinary file – the check then passes instantly.
- tools/scenes.py: reusable scene builders (hook, bars_scene, recap, statement) used by ep09+ to build episodes faster.

## Learnings (2026-11-11)
- YouTube upload dialog: #done-button stays disabled until the file upload finished – poll until enabled before clicking.
- German voice status: Kurai rejected Piper Thorsten, Thorsten-Kokoro and Chatterbox (also the clone). Under test: Kartoffel-Orpheus (tools/orpheus_de.py, llama-cpp-python + snac, GGUF from TheVisitorX/Kartoffel_Orpheus-3B_german_{natural,synthetic}-v0.1-Q5_K_M-GGUF; ~20x realtime on 2 CPUs). "natural" has lo-fi podcast sound → resemble-enhance (pip --no-deps, tools/ds_stub.py for deepspeed, patch fsolve()[0] in lcfm/cfm.py) or use "synthetic" (studio speakers Martin/Luca/Anne/Emma + emotions, prompt "Martin - Excited: text"). Do not upload German videos until Kurai approved a voice.

## Long-form (since 2026-11-13, test)
- Kit: tools/lf.py (1920x1080, 30 fps). A video = list of Beat(fn, vo_text, min_dur, chapter=i). VO is synthesized first; each beat lasts max(min_dur, vo + pad) → no sync problems. Beats render in parallel (fork pool, 2 workers); renders are cached per beat (delete outdir/bNNN.mp4 to re-render one).
- Template: episodes/lf01.py (reusable visuals: three_up, title_card, timeline zoom, stack_climb log camera, compare_bars, people_grid, calendar, lifebar, recap table, outro). `python3 lf01.py stills 0,3,9` → contact sheet; `python3 lf01.py build` → final + chapters.txt (paste timestamps into the description).
- Kokoro speed 1.0 for long-form. lf01 = 4:48 for 7 chapters (~35 s per sub-topic). For 8+ min, add more beats/explanation per chapter.
- Do not keep a copy of lf.py in /home/claude/chartsnack (it shadows tools/lf.py).
- Upload: same YouTube dialog (rAF patch, Erstellen → Videos hochladen); visibility radio name="PUBLIC" to publish. Custom thumbnail input exists (accept image/*) but upload did not apply – channel probably needs phone verification for custom thumbnails.

## Learnings (2026-11-17, weekly run)
- Fast pipeline (~8 min per episode incl. both uploads): write epNN.py from tools/scenes.py builders (bars_scene / recap / custom scene), `python3 epNN.py yt stills` → look → render yt+tt in the background while the previous episode uploads. Helper scripts used: tools/pub.sh NN slug (copy to queue + commit + push + Cloudinary upload of ttNN, prints secure_url) and tools/log.py (appends LOG row + advances the English next slot) (Cloudinary upload straight from the sandbox, no browser needed).
- Browser JS helpers are now in tools/yt_helpers.js and tools/tt_helpers.js (paste the file content into the tab; usage notes at the top). javascript_tool calls time out after ~45-50 s → keep each call short (split upload / schedule / plan into separate calls).
- Hook voice line must be ≤ ~12 words (scene 4.5 s, room 4.15 s) – long hooks get "TOO LONG". Fix + `python3 epNN.py yt none` re-mixes the VO without re-rendering scenes.
- TikTok: the content check ("Überprüfung läuft") often only finishes AFTER the first "Planen" click. Pattern that worked 14/14: Planen → "Weiter und veröffentlichen?" → Abbrechen → ttWaitOk() (a few seconds) → verify date/time → Planen. Don't wait for "Keine Probleme" before the first click (it can hang for 10+ min).
- TikTok: typing a hashtag right after another sometimes drops one (#egypt) – verify 7 '#' in the caption before planning.
- YouTube: the success dialog after "Planen" must be closed with its visible "Schließen" button (ytCloseShare), otherwise the next "Erstellen" finds no file input. The Shorts list caches: reload /videos/short to see new IDs.
- YouTube daily limit hit on the 11th upload attempt (10 succeeded). A failed attempt may leave a draft.
- German channel: no DE cuts were produced on 17.11 because Kurai has not approved a German voice yet (see Learnings 2026-11-11) – the weekly prompt still mentions Piper/Thorsten, but the later decision wins.

## Direct posting (since 2026-11-19, Kurai's request)
- In addition to the 12:00/19:00 scheduled posts (filled until 24.11 by the weekly run), Kurai wants two videos per day published IMMEDIATELY (no platform scheduling) at 16:45 and 20:00 Europe/Berlin on YouTube + TikTok EN.
- Two scheduled tasks ("Chart Snack Direktpost 16:45" runs 16:41, "Chart Snack Direktpost 20:00" runs 19:56, both on Kurai's PC) take the matching "ready" entry from queue/direct.json and publish it (tools/yt_helpers.js ytUpPublic, tools/tt_helpers.js ttPost), then mark it "posted" and log it.
- queue/direct.json entries: slot, ep, status, yt_title, yt_desc, tt_caption, tt_tags, tt_url (optional; else curl-upload queue/ttNN.mp4 to Cloudinary). Filled with ep34–ep47 up to 25.11 20:00 – the weekly run should add the next 14 (tools/quick.py builds an episode from one spec; see episodes/ep36.py).
- YouTube daily limit: 2 direct + 2 scheduled uploads per day is fine, but the weekly run uploading 14 scheduled videos the same night will hit the limit – upload max ~8 in the weekly run and let a follow-up do the rest.

## Learnings (2026-11-24, weekly run)
- Whole week (14 eps, YT 8 + TikTok 14) done in ~1.5 h: write 4 quick.py specs at once → `python3 epNN.py yt stills` for all, combine stills into one image and look → render yt+tt in a background loop (~75 s per episode) while uploading the previous ones.
- YouTube Studio has Trusted Types: `eval()` of fetched helper code fails → paste tools/yt_helpers.js content directly into javascript_tool (once per page load).
- TikTok: helpers survive SPA navigation. After "Planen" the page goes to /tiktokstudio/content; click the sidebar "Hochladen" (find → ref) instead of navigate → no need to re-paste tt_helpers.js. One browser_batch per video: click Hochladen, ttInject+ttCaption, 7 hashtag types, ttSched, ttPlan, ttWaitOk; then a separate ttPlan call.
- YouTube upload also fits in one browser_batch: ytUp(...) → type "HH:MM" → Return → ytFinish(...).
- TikTok date picker for next month: ttSched only clicks days of the shown month. For e.g. 01.12: click `document.querySelectorAll('.calendar-wrapper .arrow')[1]` (next month) before clicking `span.day.valid`.
- If the TikTok check hangs on "Überprüfung läuft" after two Planen attempts: navigate (force) to /tiktokstudio/upload, re-paste helpers, re-inject the same Cloudinary URL → passes in seconds.
- tools/pub.sh now uses `git pull --rebase --autostash` (failed before when other files were modified, and silently skipped the push).
- queue/yt_pending.json holds title/desc/slot for YouTube uploads postponed by the daily limit (used by the follow-up task).
- Direct queue: ep36–39 were never posted (their slots 20./21.11 passed) → re-slotted to 26.11/27.11 16:45 + 20:00.

## Learnings (2026-12-01, weekly run)
- The session's checkout can start in DETACHED HEAD: pub.sh's pull then fails ("not currently on a branch") and nothing is pushed. pub.sh now aborts on detached HEAD; fix with `git branch -f main HEAD && git checkout main` (only if HEAD contains main) before publishing. Always check `git log origin/main -1` after the first push.
- add_repo may not exist as a tool – the repo is then already cloned at /home/claude/chartsnack-media; just `git pull`.
- TikTok Studio cannot fetch raw.githubusercontent.com (CSP) → pass captions as literals in the batch; YouTube Studio can (window.META from queue/week_*.json, M('NN')).
- Per-week metadata (titles, descriptions, captions, tags, slots) lives in queue/week_YYYY-MM-DD.json; yt_pending.json is generated from it for the limit follow-up.
- tt_helpers.js now has ttCount/ttV/ttFin: per TikTok video = 1 browser_batch (Hochladen click, inject+caption, 7 hashtag types, ttSched) + ttPlan() + ttFin('HH:MM,YYYY-MM-DD'). 14 TikToks + 9 YouTube in ~25 min; rendering ~1 min per episode (yt+tt) in a background loop.
- Before planning, grep episodes/*.py + LOG.md for the topic: ep36 (handshakes, never posted) was nearly duplicated by ep66 → ep36 marked skipped.
- Gambling-adjacent uploads (poker royal flush 28.11, coin-flip "bet $1" 24.11) stay stuck in TikTok review as "Nur ich" – confirms the no-gambling rule; avoid "bet"/poker/casino framing entirely, plain dice/coins only.
- Direct queue (queue/direct.json) had run empty after 27.11 – the weekly run must refill it (14 entries, 16:45 + 20:00) every week, with tt_url pre-uploaded.
- YouTube daily limit is a ROLLING ~24 h window that includes direct posts: 9 weekly-run uploads on 01.12 ~22:20–23:00 + direct 16:45 on 02.12 = 10 → the 20:00 direct post on 02.12 hit "Upload-Limit". After 22:40 on 02.12 uploads worked again (5 follow-up + late ep77). Rule: weekly run uploads max 8 YouTube on Tuesday night if direct posts are running the next day.

## Learnings (2026-12-29, weekly run)
- The repo showed no activity 13.–29.12 (weekly runs 08./15./22.12 never ran or never pushed) → "Next free slot" was 3 weeks in the past. Rule: if Next free slot is in the past, start at the next future slot; check Studios first. Rendered-but-unposted episodes in queue/direct.json (status ready, slot passed) can be reused for scheduled slots.
- TikTok Studio has a NEW schedule UI: date/time are custom pickers (.schedule-picker .Picker__trigger), no inputs any more → old ttSched fails ("Cannot read properties of undefined"). Use ttS2(label,hh,mm) + ttGo(expected) from tools/tt_helpers.js. Batch per video: [ttGo(previous), click "Hochladen" via JS + ttInject + ttCaption, 7 hashtag types, ttCount + ttS2]. 14 TikToks in ~20 min.
- The TikTok content list is virtualized (only ~10 rows in the DOM) – scroll to verify all scheduled rows; the "Beiträge N" counter lags.
- YouTube: 10 scheduled uploads in one session worked again (22:15–22:35); stopped at 10 to stay under the daily limit, remaining 4 via follow-up the next night.
