# earshot listening report, SBR test90 round 20 (2026-12-03)
Skills installed: earshot + real-sound (github.com/Leonxlnx/earshot, MIT; ~/.claude/skills; venv /home/user/leonxlnx/venv, `earshot` on PATH;
listening models CLAP + AudioSet AST cached). Command: `earshot critique <film.mp4>` (profile = 7 pro launch films, so music-heavy).

OK: -14.0 LUFS, TP -1.6, realness 0.91 (reads as real/pro), no dead air, onset density 4/s, salient hits 1.7/s, opening/closing levels.
Flags:
- music presence 45 % (refs >= 62 %): the bed drops out too often (documentary context: voice 95 %; still, keep a bed under every stretch).
- sync: only 44 % of 45 picture cuts/changes have a new sound onset within 100 ms; no sound at 0:08.83, 0:13.90, 0:34.73, 0:38.23, 0:45.80,
  0:47.73, 0:50.43 (+6): add a whoosh peaking on the cut, a hit or a click.
- nearly mono (side -23.5 dB, L/R corr 0.99; refs -15.5..-4): stereo music/ambience, pan SFX with the motion.
- thin bottom (sub 20-60 Hz -21.7 dB; refs -17.7..-2.6): sub layer under reveals (sub drop / low boom).
- harsh 4-8 kHz (-11.2 dB; refs <= -11.6): cut 5-7 kHz / de-ess the brightest layer.
- tip: voice 95 %: duck music 3-6 dB under it; keep SFX out of 1-4 kHz under speech.
