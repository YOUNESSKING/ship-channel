# Film windows vs burned-in labels (pre-render check, 2026-12-07)

Method: 3 frames per row (ss-1.5, mid, end-0.3) on contact sheets, ffmpeg scene-cut scan over [ss-4, ss+dur+1], and dense 0.25-1.5 s strips of every source region with a suspected problem. Every proposed ss was chosen from those strips and cut lists. Sheets: `/tmp/claude-0/s/623066379249/scratchpad/filmcheck/` (`sheet_*.jpg`, `d_*.jpg`).

Source graphics found: `dvids_vid_769201.mp4` carries a lower-right logo bug in every frame used (rows c02_s34, c04_s19, c04_s20, c09_s31, c09_s32: crop or cover it); `dvids_vid_768849.mp4` sleeping-crew archive carries burned-in 'FILE FOOTAGE' top right (c03_s01); `dvids_vid_578155.mp4` has a lower-third name graphic at 28.0-30.1 s; `dvids_vid_384521.mp4` opens on a text slate 0-3 s. No other window shows source titles or lower thirds.

Also seen (not FIX): `dvids_vid_768853.mp4` aerials show a dark drone-part shape at the top edge and a lens smudge at left (rows c01_s11, c09_s34): crop slightly if visible after scaling.

| # | segment | source | ss | dur | label | verdict | fix |
|---|---|---|---|---|---|---|---|
| 1 | c01_s02.mp4 | dvids_vid_152596.mp4 | 42.0 | 3.19 | MEMBERS' CHAIRS, COMMISSIONS COURTROOM, GUANTÁNAMO, 2012 · DOD (DVIDS) | OK |  |
| 2 | c01_s08.mp4 | dvids_vid_365987.mp4 | 82.0 | 4.23 | INSIDE THE DAMAGED COLE, ADEN · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 3 | c01_s09.mp4 | dvids_vid_578152.mp4 | 19.6 | 2.37 | SHORING TIMBERS INSIDE COLE, ADEN, OCT 2000 · U.S. NAVY (DVIDS) | FIX | ss -> **18.35**; dur -> **2.15**. window 19.6-21.97 dissolves (20.5-21.4) into the sleeping-crew shot; clean shoring is only 18.35-20.52 (dissolve in before 18.35), so trim dur to <=2.15. 365987 shoring is taken by c03_s10 and c09_s29 |
| 4 | c01_s11.mp4 | dvids_vid_768853.mp4 | 613.0 | 2.2 | USS COLE AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 5 | c01_s13.mp4 | dvids_vid_384521.mp4 | 89.0 | 2.4 | JUDGE'S CHAIR, COMMISSIONS COURTROOM, GUANTÁNAMO, 2014 · DOD (DVIDS) | FIX | ss -> **94.4**. window starts on black (fade ~88.3) and shows a dim, blurred mesh chair, not the judge's chair. Judge's tufted chair 94.13-~103.5 |
| 6 | c01_s15.mp4 | dvids_vid_768853.mp4 | 625.0 | 5.82 | USS COLE, PORT SIDE, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 7 | c01_s17.mp4 | dvids_vid_283025.mp4 | 2.0 | 3.46 | SPECTATOR GALLERY, COMMISSIONS COURTROOM, GUANTÁNAMO, 2011 · DOD (DVIDS) | OK |  |
| 8 | c02_s07.mp4 | dvids_vid_971211.mp4 | 20.5 | 3.02 | USS COLE'S ENSIGN, 2025 · U.S. NAVY (DVIDS) | OK |  |
| 9 | c02_s09.mp4 | dvids_vid_939943.mp4 | 47.0 | 2.94 | A SIGNALMAN AT USS COLE'S FLAG BAG, 2024 · U.S. NAVY (DVIDS) | FIX | ss -> **45.6**. cut at 48.62 to an engine-room sailor; flag-bag shot runs 41.41-48.62 |
| 10 | c02_s12.mp4 | dvids_vid_939943.mp4 | 113.0 | 5.97 | A SAILOR ON WATCH ABOARD USS COLE, 2024 · U.S. NAVY (DVIDS) | FIX | ss -> **114.55**. cut at 114.45 (dark desk shot before); engine-room watchstander 114.45-122.22 |
| 11 | c02_s20.mp4 | dvids_vid_856784.mp4 | 232.0 | 3.26 | SAILORS AT USS COLE'S RAIL, 2022 · U.S. NAVY (DVIDS) | FIX | ss -> **233.1**. cut at 232.97 (camo sailors at bow -> manning the rails in whites); both fit, ss moved for a clean shot |
| 12 | c02_s28.mp4 | dvids_vid_365987.mp4 | 96.0 | 4.17 | INSIDE THE DAMAGED COLE, ADEN · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 13 | c02_s30.mp4 | dvids_vid_365981.mp4 | 298.0 | 2.61 | THE SHIP'S BELL TOLLS FOR THE 17, USS COLE MEMORIAL, 2014 · U.S. NAVY (DVIDS) | OK |  |
| 14 | c02_s34.mp4 | dvids_vid_769201.mp4 | 2754.0 | 2.51 | THE SHIP'S BELL, 20TH ANNIVERSARY, NORFOLK, 2020 · U.S. NAVY (DVIDS) | OK | source has a lower-right logo bug (769201) |
| 15 | c02_s35.mp4 | dvids_vid_428101.mp4 | 5.0 | 3.71 | COLE REMEMBRANCE CEREMONY, ARLINGTON NATIONAL CEMETERY · U.S. NAVY (DVIDS) | FIX | ss -> **6.0**. cut at 5.81 (color-guard close-up -> wide graveside ceremony); wide shot 5.81-~11.4 |
| 16 | c02_s36.mp4 | dvids_vid_768853.mp4 | 586.0 | 2.7 | A WREATH FOR THE 17 BESIDE USS COLE AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | FIX | ss -> **586.2**. cut at 586.09 (0.09 s of flight-deck shot at start) |
| 17 | c03_s01.mp4 | dvids_vid_768849.mp4 | 61.0 | 4.89 | COLE'S CREW ASLEEP ON DECK, ADEN, OCT 2000 · ARCHIVE FOOTAGE IN A U.S. NAVY VIDEO (DVIDS) | FIX | ss -> **63.8**; dur -> **4.0**. window 61-65.89 opens on a TALKING HEAD (officer in red cap) that dissolves (~63.5) into the sleeping-crew archive; that archive shot (63.7-67.9) carries burned-in 'FILE FOOTAGE' text top right, so crop/cover the top-right corner. No clean 4.89 s window exists: dur must drop to <=4.0. (578152 21.45-24.75 is the same scene without burned text but is already used by c03_s07 a few shots later.) |
| 18 | c03_s04.mp4 | dvids_vid_365987.mp4 | 66.0 | 4.05 | WATER AND OIL ON A DECK INSIDE COLE · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | FIX | ss -> **67.45**. cut at 67.37 (legs/carpet shot before); wet deck 67.37-> |
| 19 | c03_s07.mp4 | dvids_vid_578152.mp4 | 22.0 | 2.2 | COLE'S CREW ASLEEP ON DECK BETWEEN SHIFTS, ADEN, OCT 2000 · U.S. NAVY (DVIDS) | OK | clean (21.4-24.79) |
| 20 | c03_s10.mp4 | dvids_vid_365987.mp4 | 109.5 | 3.57 | SHORING BRACED AGAINST A BULKHEAD, COLE · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | OK | pan from machinery onto shoring |
| 21 | c03_s11.mp4 | dvids_vid_725546.mp4 | 13.0 | 3.52 | ILLUSTRATIVE · A HOSE TEAM ON ANOTHER DESTROYER, USS PINCKNEY · U.S. NAVY (DVIDS) | FIX | ss -> **21.6**. cut at 13.81 (passageway -> nozzle lying on deck, no team). Hose team in smoke 21.52-25.48 (same source) |
| 22 | c03_s12.mp4 | dvids_vid_578155.mp4 | 34.0 | 3.37 | ILLUSTRATIVE · COLE SAILORS IN FIREFIGHTING GEAR, 2017 · U.S. NAVY (DVIDS) | FIX | ss -> **30.4**. cut at 35.66 to a sailor walking through a door. Sailor donning firefighting coat 30.16-35.66. NB source has a lower-third name graphic ('Hannah Sweet, Damage Controlman Fireman') 28.0-30.1: do not let pre-roll shift start before 30.2 |
| 23 | c03_s14.mp4 | dvids_vid_365987.mp4 | 2.0 | 3.99 | A PASSAGEWAY INSIDE THE DAMAGED COLE · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 24 | c03_s16.mp4 | dvids_vid_768853.mp4 | 642.5 | 3.53 | USS COLE'S PORT SIDE AMIDSHIPS, WHERE SHE WAS HIT, 2020 · U.S. NAVY (DVIDS) | OK |  |
| 25 | c03_s17.mp4 | dvids_vid_365987.mp4 | 136.0 | 5.31 | COLE'S PORT SIDE, THE HOLE COVERED, ADEN · U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 26 | c04_s06.mp4 | dvids_vid_365984.mp4 | 36.0 | 4.07 | THE HEAVY-LIFT SHIP MV BLUE MARLIN, 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 27 | c04_s11.mp4 | dvids_vid_365984.mp4 | 21.0 | 3.92 | COLE SETTLING ONTO BLUE MARLIN'S DECK OFF ADEN, OCT 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 28 | c04_s16.mp4 | dvids_vid_365984.mp4 | 48.0 | 3.07 | BLUE MARLIN CARRIES USS COLE AT SEA, 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS) | FIX | ss -> **48.5**. cut at 48.38 (Blue Marlin bow close-up first 0.4 s) |
| 29 | c04_s18.mp4 | dvids_vid_365984.mp4 | 110.0 | 4.29 | BLUE MARLIN BRINGS COLE PAST THE INGALLS YARD, PASCAGOULA, DEC 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS) | OK |  |
| 30 | c04_s19.mp4 | dvids_vid_769201.mp4 | 1107.0 | 4.34 | INGALLS SHIPBUILDING, PASCAGOULA: “RETURN USS COLE TO FLEET” · ARCHIVE PHOTO IN A U.S. NAVY VIDEO (DVIDS) | OK | source has a lower-right logo bug (769201) |
| 31 | c04_s20.mp4 | dvids_vid_769201.mp4 | 1115.0 | 2.07 | USS COLE UNDER WAY AFTER HER REPAIR · ARCHIVE FOOTAGE IN A U.S. NAVY VIDEO (DVIDS) | OK | source has a lower-right logo bug (769201) |
| 32 | c04_s21.mp4 | dvids_vid_365984.mp4 | 131.0 | 5.86 | COLE ON THE BLOCKS AT PASCAGOULA, DEC 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS) | FIX | ss -> **135.7**. two cuts inside (132.87, 135.54): Blue Marlin past yard -> bollard/Blue Marlin bow -> Cole on blocks. Cole-on-blocks shot 135.54-145.01 |
| 33 | c05_s02.mp4 | dvids_vid_768849.mp4 | 254.5 | 4.34 | MEMORIAL PLAQUE ABOARD USS COLE · U.S. NAVY (DVIDS) | OK | cut 254.39 just before ss; sign reads 'In honor and remembrance...' |
| 34 | c05_s03.mp4 | dvids_vid_365981.mp4 | 6.0 | 2.8 | USS COLE'S CREW IN RANKS, 2014 · U.S. NAVY (DVIDS) | OK |  |
| 35 | c05_s08.mp4 | dvids_vid_365981.mp4 | 117.0 | 2.93 | USS COLE'S OFFICERS AND CHIEFS IN RANKS, 2014 · U.S. NAVY (DVIDS) | OK |  |
| 36 | c05_s10.mp4 | dvids_vid_971211.mp4 | 20.5 | 2.01 | USS COLE'S ENSIGN, 2025 · U.S. NAVY (DVIDS) | OK |  |
| 37 | c05_s14.mp4 | dvids_vid_768849.mp4 | 291.0 | 5.05 | MEMORIAL FLAGS ABOARD USS COLE · U.S. NAVY (DVIDS) | FIX | ss -> **286.0**; label -> "A SAILOR POLISHES THE BRASS MEMORIAL STARS IN COLE'S DECK · U.S. NAVY (DVIDS)". no memorial flags anywhere in 286-300: picture is a sailor polishing brass stars set in the deck; original window also has a cut (291.29) and a dissolve (~293.7) into a woman walking a passageway. New window 286.0-291.05 = wide + close-up of the same polishing (cut 289.19). Talking head ends 285.42: keep pre-roll >= 285.5 |
| 38 | c05_s21.mp4 | dvids_vid_971211.mp4 | 0.5 | 5.24 | USS COLE'S FORECASTLE, 2025 · U.S. NAVY (DVIDS) | FIX | ss -> **3.2**; label -> "USS COLE'S OFFICERS ON THE BRIDGE WING AT SEA, 2025 · U.S. NAVY (DVIDS)". forecastle shot is only 0-3.04 s; cut at 3.04 to officers on the bridge wing (hospital ship on horizon). Either relabel with ss=3.2 (to 8.44, next cut 10.04) or keep the forecastle label with ss=0.1 dur<=2.9 |
| 39 | c05_s24.mp4 | dvids_vid_365981.mp4 | 250.0 | 3.78 | THE FLAG ABOARD USS COLE, 2014 · U.S. NAVY (DVIDS) | OK |  |
| 40 | c05_s25.mp4 | dvids_vid_428101.mp4 | 77.0 | 5.65 | YOUNG SAILORS AT A COLE REMEMBRANCE, ARLINGTON · U.S. NAVY (DVIDS) | FIX | ss -> **78.8**. talking head 73.94-76.64 sits inside the 2 s pre-roll of ss=77.0; cut 81.21 (line of sailors -> color guard, both young sailors). ss=78.8 to 84.45 (next cut 85.29) |
| 41 | c05_s27.mp4 | dvids_vid_152596.mp4 | 45.0 | 3.21 | EMPTY MEMBERS' CHAIRS, COMMISSIONS COURTROOM, GUANTÁNAMO, 2012 · DOD (DVIDS) | OK |  |
| 42 | c06_s03.mp4 | dvids_vid_384521.mp4 | 147.0 | 2.4 | THE COMMISSIONS COURTROOM, GUANTÁNAMO, 2014 · DOD (DVIDS) | FIX | ss -> **145.5**. cut at 148.68 (table -> blurred mic close-up). Table/mic shot 139.5-148.68 |
| 43 | c06_s11.mp4 | dvids_vid_152596.mp4 | 117.0 | 6.29 | THE OLD AIR TERMINAL USED FOR THE COMMISSIONS, GUANTÁNAMO, 2012 · DOD (DVIDS) | FIX | ss -> **115.6**; dur -> **4.6**. cut at 120.32 to a tent door; air-terminal shot is only 115.52-120.32 (4.8 s), so dur must drop to <=4.6 (or relabel) |
| 44 | c06_s13.mp4 | dvids_vid_152596.mp4 | 111.0 | 1.99 | THE CAMP JUSTICE SIGN, GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | FIX | ss -> **110.2**. cut at 112.38 to the flag shot; sign shot 106.14-112.38 |
| 45 | c06_s17.mp4 | dvids_vid_283025.mp4 | 62.0 | 4.09 | THE COMMISSIONS COURTROOM, GUANTÁNAMO, 2011 · DOD (DVIDS) | OK |  |
| 46 | c07_s01.mp4 | dvids_vid_152596.mp4 | 105.0 | 3.99 | CAMP JUSTICE, GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | FIX | ss -> **106.3**. cut at 106.14 (wide -> sign close-up); both Camp Justice; ss moved to the sign shot for a clean window |
| 47 | c07_s02.mp4 | dvids_vid_152596.mp4 | 137.0 | 2.57 | CAMP AMERICA, GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | OK |  |
| 48 | c07_s03.mp4 | dvids_vid_152596.mp4 | 120.0 | 5.42 | CAMP JUSTICE TENTS, GUANTÁNAMO, 2012 · DOD (DVIDS) | FIX | ss -> **120.4**. cut at 120.32 (0.3 s of the air terminal at start) |
| 49 | c07_s04.mp4 | dvids_vid_384521.mp4 | 131.0 | 4.85 | “PUSH TO TALK”: A MICROPHONE IN THE COMMISSIONS COURTROOM, 2014 · DOD (DVIDS) | FIX | ss -> **155.3**. window 131-135.85 shows only a chair back and a monitor, no microphone. 'PUSH TO TALK' close-up is 155.09-160.73 |
| 50 | c07_s05.mp4 | dvids_vid_152596.mp4 | 30.0 | 5.7 | A GAVEL ON THE BENCH, COMMISSIONS COURTROOM, 2012 · DOD (DVIDS) | FIX | ss -> **28.2**. cut at 34.17 (desk-with-gavel -> gavel close-up; both gavel). Clean desk/gavel shot 28.13-34.17; keeps it apart from c09_s08 |
| 51 | c07_s07.mp4 | dvids_vid_970910.mp4 | 55.0 | 5.05 | GUANTÁNAMO BAY NAVAL STATION FROM USS COLE, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 52 | c07_s14.mp4 | dvids_vid_969811.mp4 | 100.0 | 2.85 | USS COLE ENTERS GUANTÁNAMO BAY, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 53 | c07_s16.mp4 | dvids_vid_283025.mp4 | 3.0 | 3.14 | THE SPECTATOR GALLERY, COMMISSIONS COURTROOM, 2011 · DOD (DVIDS) | OK |  |
| 54 | c07_s17.mp4 | dvids_vid_152596.mp4 | 112.0 | 5.27 | THE FLAG AT GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | FIX | ss -> **112.45**; dur -> **3.0**. flag shot is only 112.38-115.52 (3.1 s); window 112-117.27 starts on the sign and ends on the air terminal. Trim to <=3.0 s (or relabel 'THE FLAG AND THE OLD AIR TERMINAL') |
| 55 | c07_s18.mp4 | dvids_vid_152596.mp4 | 89.0 | 3.39 | THE CAMP JUSTICE SIGN, GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | OK |  |
| 56 | c07_s19.mp4 | dvids_vid_384521.mp4 | 90.0 | 3.85 | THE JUDGE'S CHAIR, COMMISSIONS COURTROOM, 2014 · DOD (DVIDS) | FIX | ss -> **106.2**. window 90-93.85 is a dim, blurred mesh chair + laptop, not the judge's chair. Judge's tufted chair: 94.13-~103.5 and 105.84-110.51 |
| 57 | c07_s20.mp4 | dvids_vid_283025.mp4 | 45.0 | 4.64 | THE JUDGE'S CHAIR, COMMISSIONS COURTROOM, 2011 · DOD (DVIDS) | OK |  |
| 58 | c07_s22.mp4 | dvids_vid_969811.mp4 | 50.0 | 6.02 | A TUG AT USS COLE'S BOW, GUANTÁNAMO BAY, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 59 | c07_s23.mp4 | dvids_vid_283025.mp4 | 99.0 | 2.42 | ROWS OF DEFENCE TABLES, COMMISSIONS COURTROOM, 2011 · DOD (DVIDS) | OK |  |
| 60 | c07_s26.mp4 | dvids_vid_856784.mp4 | 201.0 | 2.81 | USS COLE RETURNS TO NORFOLK FROM DEPLOYMENT, 2022 · U.S. NAVY (DVIDS) | OK |  |
| 61 | c07_s27.mp4 | dvids_vid_768853.mp4 | 600.0 | 2.78 | USS COLE AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 62 | c07_s29.mp4 | dvids_vid_152596.mp4 | 52.0 | 3.51 | EMPTY MEMBERS' CHAIRS, COMMISSIONS COURTROOM, GUANTÁNAMO, 2012 · DOD (DVIDS) | OK |  |
| 63 | c08_s01.mp4 | dvids_vid_283025.mp4 | 41.0 | 2.31 | THE JUDGE'S CHAIR, COMMISSIONS COURTROOM, 2011 · DOD (DVIDS) | OK |  |
| 64 | c08_s03.mp4 | dvids_vid_384521.mp4 | 106.0 | 6.07 | COUNSEL TABLES, COMMISSIONS COURTROOM, GUANTÁNAMO, 2014 · DOD (DVIDS) | FIX | ss -> **110.6**. cut at 110.51 inside (judge's chair -> counsel tables). Counsel-tables pan 110.51-122.46 |
| 65 | c08_s07.mp4 | dvids_vid_384521.mp4 | 66.0 | 3.09 | ILLUSTRATIVE · INSIDE THE EXPEDITIONARY LEGAL COMPLEX, GUANTÁNAMO, 2014 · DOD (DVIDS) | OK |  |
| 66 | c08_s08.mp4 | dvids_vid_970910.mp4 | 22.0 | 4.73 | GUANTÁNAMO BAY NAVAL STATION, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 67 | c08_s09.mp4 | dvids_vid_283025.mp4 | 76.0 | 5.37 | COURTROOM TABLES, GUANTÁNAMO COMMISSIONS, 2011 · DOD (DVIDS) | OK |  |
| 68 | c08_s13.mp4 | dvids_vid_428101.mp4 | 49.0 | 4.7 | A SAILOR WITH THE FLAG, COLE REMEMBRANCE, ARLINGTON · U.S. NAVY (DVIDS) | FIX | ss -> **47.3**; dur -> **3.8**. cut at 51.15 to a TALKING HEAD (man in suit). Sailor-with-flag shot is only 47.21-51.15 (3.9 s): trim dur to <=3.8; pre-roll before 47.21 is also a talking head |
| 69 | c08_s17.mp4 | dvids_vid_428101.mp4 | 101.0 | 2.25 | A WREATH AT THE GRAVES, COLE REMEMBRANCE, ARLINGTON · U.S. NAVY (DVIDS) | OK |  |
| 70 | c08_s18.mp4 | dvids_vid_970910.mp4 | 72.0 | 4.71 | USS COLE SAILS OUT OF GUANTÁNAMO BAY, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 71 | c08_s19.mp4 | dvids_vid_970910.mp4 | 100.0 | 2.75 | LEAVING GUANTÁNAMO BAY FOR THE OPEN SEA, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 72 | c08_s24.mp4 | dvids_vid_152596.mp4 | 105.0 | 2.82 | CAMP JUSTICE, GUANTÁNAMO BAY, 2012 · DOD (DVIDS) | FIX | ss -> **96.1**. cut at 106.14 (wide -> sign close-up). Use the wide Camp Justice shot 95.93-106.14 (also avoids a 3rd use of the sign close-up) |
| 73 | c08_s25.mp4 | dvids_vid_384521.mp4 | 26.0 | 5.26 | ILLUSTRATIVE · A WALKWAY IN THE EXPEDITIONARY LEGAL COMPLEX, GUANTÁNAMO, 2014 · DOD (DVIDS) | FIX | ss -> **7.0**. window 26-31.26 shows only a plywood hut door, no walkway. Walkway shot 4.5-~22 (slate text 0-3 s, black 3-4.5: keep pre-roll >= 4.6) |
| 74 | c08_s28.mp4 | dvids_vid_283025.mp4 | 26.0 | 3.99 | THE COMMISSIONS COURTROOM THROUGH THE GALLERY GLASS, 2011 · DOD (DVIDS) | OK |  |
| 75 | c08_s29.mp4 | dvids_vid_969811.mp4 | 118.0 | 3.36 | GUANTÁNAMO BAY FROM USS COLE'S BRIDGE, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 76 | c09_s02.mp4 | dvids_vid_152596.mp4 | 6.0 | 4.31 | THE COMMISSIONS COURTROOM, GUANTÁNAMO, 2012 · DOD (DVIDS) | OK | source opens on black <=4.97; ss=6 clean |
| 77 | c09_s03.mp4 | dvids_vid_384521.mp4 | 120.0 | 2.95 | COUNSEL TABLES, COMMISSIONS COURTROOM, GUANTÁNAMO, 2014 · DOD (DVIDS) | FIX | ss -> **175.7**. cut at 122.46 to chair back + monitor. Wide counsel tables 175.54-end |
| 78 | c09_s08.mp4 | dvids_vid_152596.mp4 | 32.0 | 4.47 | A GAVEL ON THE BENCH, COMMISSIONS COURTROOM, 2012 · DOD (DVIDS) | FIX | ss -> **34.3**. cut at 34.17 (desk shot -> gavel close-up; both gavel). Gavel close-up 34.17-38.94 |
| 79 | c09_s09.mp4 | dvids_vid_768853.mp4 | 635.0 | 3.45 | USS COLE AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 80 | c09_s12.mp4 | dvids_vid_578152.mp4 | 33.0 | 5.28 | USS COLE'S CREW ON THE BRIDGE, 2017 · U.S. NAVY (DVIDS) | FIX | ss -> **33.9**. window starts on a brass-star close-up and a deck/gun shot (cuts 32.33, 33.83). Bridge 33.83-~40+ (cut 37.87 face -> helm, both bridge) |
| 81 | c09_s16.mp4 | dvids_vid_969811.mp4 | 104.0 | 3.97 | USS COLE ENTERS GUANTÁNAMO BAY, 10 JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 82 | c09_s17.mp4 | dvids_vid_970910.mp4 | 10.0 | 4.08 | USS COLE AT THE PIER, GUANTÁNAMO BAY, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |
| 83 | c09_s20.mp4 | dvids_vid_365981.mp4 | 342.0 | 3.57 | A WREATH FOR THE 17 ABOARD USS COLE, 2014 · U.S. NAVY (DVIDS) | FIX | ss -> **339.0**. cut at 344.64 to a wide ceremony shot with no wreath. Wreath shot 338.30-~343.3 |
| 84 | c09_s21.mp4 | dvids_vid_768853.mp4 | 594.0 | 2.94 | USS COLE'S CREW AND THE WREATH AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 85 | c09_s26.mp4 | dvids_vid_152596.mp4 | 130.0 | 4.18 | CAMP JUSTICE, GUANTÁNAMO, 2012 · DOD (DVIDS) | OK |  |
| 86 | c09_s28.mp4 | dvids_vid_428101.mp4 | 29.0 | 3.97 | THE SHIP'S BELL AMONG THE HEADSTONES, ARLINGTON · U.S. NAVY (DVIDS) | FIX | ss -> **28.55**; dur -> **3.0**. cut at 31.56 to a TALKING HEAD (man in suit). Bell shot is only 28.5-31.56 (3.06 s): trim dur to <=3.0 |
| 87 | c09_s29.mp4 | dvids_vid_578152.mp4 | 19.6 | 3.63 | SHORING INSIDE USS COLE, ADEN, OCT 2000 · U.S. NAVY (DVIDS) | FIX | source -> `dvids_vid_365987.mp4`; ss -> **113.8**. 578152 window dissolves into the sleeping-crew shot at 20.5; that shoring shot is only ~2.5 s. Use 365987 (shoring 110.3-117.75) ss=113.8 (to 117.43), clear of c03_s10's 109.5-113.07. Source changes to dvids_vid_365987.mp4 |
| 88 | c09_s31.mp4 | dvids_vid_769201.mp4 | 2756.0 | 6.19 | THE SHIP'S BELL FOR THE 17, NORFOLK, 2020 · U.S. NAVY (DVIDS) | FIX | ss -> **2755.4**. cut at 2761.69 to a wide shot of the ship with bunting. Bell shot 2752.65-2761.69. Source has a corner logo bug (lower right) |
| 89 | c09_s32.mp4 | dvids_vid_769201.mp4 | 3126.0 | 2.45 | A RIFLE SALUTE FOR THE 17, NORFOLK, 2020 · U.S. NAVY (DVIDS) | FIX | ss -> **3127.1**. window starts on a hand salute at the bell; rifle party 3126.99->. Source has a corner logo bug (lower right) |
| 90 | c09_s34.mp4 | dvids_vid_768853.mp4 | 614.0 | 3.11 | USS COLE (DDG-67) AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | FIX | ss -> **613.6**. window ends in a fade to black (616.85-618.3) |
| 91 | c09_s35.mp4 | dvids_vid_768853.mp4 | 626.0 | 5.81 | USS COLE (DDG-67) AT SEA, OCT 2020 · U.S. NAVY (DVIDS) | OK |  |
| 92 | c09_s37.mp4 | dvids_vid_971211.mp4 | 21.0 | 4.46 | USS COLE'S ENSIGN, JULY 2025 · U.S. NAVY (DVIDS) | OK |  |

Totals: 92 rows, 38 FIX, 54 OK.
