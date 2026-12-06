# Weh Yuh Seh? sound credits

Most sounds here are Creative Commons 0 (public domain dedication): free to copy,
change and use commercially with no attribution needed. Credited anyway.
Exceptions: the night lobby beat is CC BY 4.0 (credit required, below), the Pull up
voice is used with the creator's permission, and Nick's laughs are all rights reserved.
Licenses checked on each Freesound page, Dec 5 2026. Files are trimmed,
level-matched and converted to mono 96 kbps MP3 for the game.

| Game file | Used for | Source sound | Author | Page | License |
|---|---|---|---|---|---|
| siren.mp3 | Win (dub siren, with dub echo) | dubsiren_processed_stereo-007 | matze73 | https://freesound.org/people/matze73/sounds/266912/ | CC0 1.0 |
| horn.mp3 | Win air horn, Mi Dead | airhorn-short | guitarguy1985 | https://freesound.org/people/guitarguy1985/sounds/68999/ | CC0 1.0 |
| rewind.mp3 | Pull up fallback (if the voice fails to load), long win lead-in, Mi Dead | backspin (Technics SL1200) | il112 | https://freesound.org/people/il112/sounds/182316/ | CC0 1.0 |
| riddim.mp3 | Lobby fallback if a lobby beat fails to load (70 bpm, 6 bars) | Reggae Loop | crislostaudio | https://freesound.org/s/202491/ | CC0 1.0 |
| lobby-day.mp3 | Lobby beat before 6 PM on the player's phone clock (one 5 s bar, looped) | Raga Loop | kejkz | https://freesound.org/people/kejkz/sounds/16443/ | CC0 1.0 |
| lobby-night.mp3 | Lobby beat from 6 PM (8.97 s, looped) | Jamaican Type Rhythm Beat | emceeciscokid | https://freesound.org/people/emceeciscokid/sounds/404915/ | CC BY 4.0 |

## Attribution (CC BY 4.0)

"Jamaican Type Rhythm Beat" by emceeciscokid (https://freesound.org/people/emceeciscokid/sounds/404915/),
licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
Changes: taken from the Freesound preview MP3, volume lowered by 4.8 dB to match the game's other sounds,
re-encoded to 160 kbps MP3, and looped in the game.

## Used with permission

"Pull up!" (voice-pullup.mp3) by Neily Hype (https://freesound.org/people/neilyhype/sounds/555833/).
Its Freesound license is CC BY-NC 4.0 (noncommercial); Nick Stamp confirmed on Dec 5, 2026 that he has
separate permission from the creator to use it in Weh Yuh Seh?. This is not a CC0 file.
Changes: trimmed to the first 3.0 s (the shout, cutting the reverb tail) with a 0.45 s fade-out,
mono 96 kbps MP3. If it fails to load, the game plays rewind.mp3 instead.

## Swapping in family recordings

Drop an MP3 in this folder with one of these names and the game uses it
automatically (no code change). Missing files fall back to the sounds above.

- voice-pullup.mp3: plays on the Pull up button (now Neily Hype's "Pull up!", above)
- voice-midead.mp3: plays on Mi Dead
- voice-wheel.mp3: plays before the horn on the big win

Replacing siren, horn, rewind or riddim works the same way. If a new riddim
is a different length, update RIDDIM_LOOP in index.html (or set it to [0,0]
to loop the whole file).

## Nick's own recordings
- voice-laugh.mp3: Nick Stamp's laugh, short cut (about 2 s), plays during round laughs. Recorded by Nick, all rights reserved.
- voice-laughbig.mp3: the same laugh, long cut (about 3.8 s), plays on the end-of-game finale. Recorded by Nick, all rights reserved.
