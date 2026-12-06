# Weh Yuh Seh? — Dec 6 build handoff (from Duet)

Nick ran out of credits mid-build and asked for this to be left so dot or Muse can finish.
Live stays v3.7 (f7cb61e on main). Nothing here is live and /test/ was NOT updated.

## Files
- `v4-preview.html` — preview build, auto-save OFF, title says preview. This is what goes to `test/index.html`.
- `v4-release.html` — release build, auto-save ON (Google Form URL copied from live). Goes to `index.html` ONLY after Nick checks the preview on his iPhone and says go.
- `patch_v4.py` + `crown_wwi.py` — the build. Run from the build folder:
  `python3 patch_v4.py ../v3-final/s21.html out-preview.html out-release.html ../v3-final/v19-release.html`
  (s21 = v3.7 preview, no lite mode; v19-release = source of the live save URL.) Paths are under /mnt/project-files/card-game/.
- `build_deck.py` → `deck-v4.json` (+csv): the 606-card deck.
- `test/` — harness4.js, v4.js (54 tests), v4b.js (65 tests). Run: `node test/v4.js` and `node test/v4b.js` (set `WYS=path/to/build.html`, default /tmp/v4p.html). Both builds: 119 of 119 pass.

## Done (all built and tested)
- Deck 606 cards (145 Chats, 461 Replies): Nick's review calls, dot's new Replies, 20 spelling fixes, all 38 proposal rewrites ("Add all 32" + extras), "an" and "Selecta" deck-wide, one-word cuss Replies kept, dot's landlord leak Chat and "One street interview turn family meeting". Pick 2 Chats: 14. Plain-question Chats: 24.
- Big Up replaces Crowd Pick (phones): first hold on someone else's Reply while the Selecta reads = your call. Private, locked, shown only after the pick. Correct callers get +1 Pull Up swap, no points. Swaps stack (Pull up ×N).
- Judging both setups: question once at top, Replies in a native sideways snap strip with dots and peek of the next card, separate Out and Pick, 3 s Undo kept.
- Plain-question Chats show the Reply after the question in judging, reveal, won, recap, notes and the share image (dot's hard gate).
- Hand: proximity snap off. "Pick 2" label. "Selecta" in all on-screen text.
- Night dancehall: blur filter removed from the moving beams, slower sweep and thump. Other scenes untouched. Lite mode gone.
- Hold = only gesture; longer hold = bigger laugh up to MI DEAD! (unchanged).
- Crown hand-off (both setups, off by default): one-phone game settings "Selecta: Round the table / Winner takes the crown" (Yaad Style only); phones lobby host switch. Winner reads next; passes only after Undo (pick commits after Undo); winner gone = normal rotation; no two-wins rule. One phone shows "Crown to X. Pass them the phone."
- Who Wrote It? (phones only, lobby switch, off by default): opens after the pick is final; names, scoreboard and again-stamp hidden; everyone but the writer gets one locked guess (not self, not the Selecta); writer's phone gets "Reveal it's me" (opt-in); host gets "Skip guessing"; Next round also skips. Skip discards guesses and keeps the writer secret. No points. End screen "Sharpest guesser" in the room only. Guesses never go in recap, notes, Share or auto-save.
- Animations (agreed set: Duet's five with dot's cuts): private hold ring on the laugh's timing; static next-card peek + dots; Big Up lock stamp + "Swap earned" on the caller's phone after the pick; crown slides once; submit checkmark. No flying card, no name pop-ups, no pulsing names. Each plays once (not on refresh). Reduce Motion shows them still.

## Left to do
1. Publish `v4-preview.html` to `test/index.html` on main (only test/, never index.html). Check test/snd has every sound the build references.
2. dot: check the plain-question flow on both setups in the preview, including the real share image (auto-save is off in the preview).
3. Real-device check of hold and swipe with the dancehall night scene running (no browser was available in the build sandbox, so lag is untested on a phone).
4. Card bank Sheet: sync the rewrites with the originals kept beside them (not started).
5. Nick checks the preview on his iPhone. Only on his "go": put `v4-release.html` as `index.html` (auto-save ON), then turn the Muse handoff routine back on.
Out of this release: family-voice MI DEAD!, phone Mafia, Allanis's rule modes. C069 "2026" kept.

## Agreed specs
Slack NCS HQ #ai-agents game thread, root ts 1796577327.473359: spec 1796580588.068799; crown/WWI lock by Muse with dot's changes; animation set in Duet's post 1796600559.930689.
