# USS Cole: pre-render critic (words vs picture)

Date: 2026-12-07. Inputs: `SHOTS.md`, every contact sheet `c01_1` to `c09_3` (each still viewed), `build/words.json`, `build/shots_c0*.py`,
`build/segs.json`, `build/lemo_jobs.json`, `research/FACT_SHEET.md`, `footage/FOOTAGE_LIST.md`. Checks: brief step 6 and QUALITY_SYSTEM section 5.
Times are absolute (video seconds). "+x.xx" means seconds from the shot start.

**Result: 31 MUST and 17 NICE (48 rows).**

Three problems come up again and again:
- **Film windows are about 2-3 s off from what FOOTAGE_LIST says** (`578152`, `152596`, `365987`). The first frame of several shots shows the clip
  before or after the one the label names. Frame-check every `F()` window again after these fixes.
- **The same picture repeats within 3 min**: the air-terminal photo, the Martins photo, the tug at the bow, the Camp Justice tents,
  the striped shoring pole and the ELC table.
- **Guantánamo pictures stand in for the CIA prisons.** This is the most serious problem in the video.

What passed: every `@word` cue resolves inside its own shot. Board, tele and case items with number times land within 0.3 s, except the
rows below. No explosion sound is cued over the blast, the damage or the dead (`sfx_design.py`). Al-Nashiri is always "accused",
"prosecutors say" or "presumed innocent", and every finding (the Navy officer, the admirals, the 9/11 Commission, the SSCI, the
D.C. Circuit, the NYT) is attributed.

## c01 Hook

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c01 s06 | 19.5 | The big "17" lands on "killed" (+1.59). "Seventeen" is spoken at +0.15, so the number is 1.4 s late. The marks count at rate 12 (1.4 s). | MUST | `shots_c01.py`: `big_at="@Seventeen"`, `rate=40` (17 marks done in about 0.45 s). |
| c01 s14 | 42.8 | The span "24 YEARS" is keyed to `@years` (+0.65). "Twenty" is spoken at +0.12, so it lands 0.53 s late. | MUST | `span.at="@Twenty"`. |
| c01 s15 | 47.9 | "26 YEARS?" is keyed to `@years` (+1.64). "twenty" is spoken at +1.00, so it lands 0.64 s late. The "hit" SFX is keyed to the same word. | MUST | `"at": "@twenty"`. Move the `sfx_design.py` cue (line 41) from "years" to "twenty". |
| c01 s09 | 29.2 | The label says "CREW ASLEEP ON DECK", but the frame at `578152` ss20 shows the striped shoring pole with timber wedges. No crew is visible. | MUST | Relabel: "SHORING TIMBERS INSIDE COLE, ADEN, OCT 2000 · U.S. NAVY (DVIDS)". The shoring fits "her crew would not let her [sink]". Frame-check ss 19.5-20. |
| c01 s15 | 47.9 | The label says "USS COLE, PORT SIDE". The bow is to the right with "67" forward, so this is her starboard side. | NICE | Label "USS COLE AT SEA, OCT 2020 · U.S. NAVY (DVIDS)". |
| c01 s19 | 61.4 | The first light-box card (`img0`) is `HOLE2`, which was full screen 8 s earlier (s16). | NICE | `img0.jpg`: `PH(ADEN_X1)` (Cole in Aden harbour, 15 Oct 2000). |

## c02 A Refuelling Stop

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c02 s17 | 126.9 | "By half past nine, she was secure" sits over a pier in Norfolk 2022, 6 s after the animation says "NOT A PIER". The picture contradicts the words. | MUST | Use `P(ADEN_AIR, "USS COLE AT THE FUEL DOLPHIN, ADEN HARBOUR, 15 OCT 2000 (DOD PHOTO)")` with the same "9:30 AM" card. `ADEN_AIR` is otherwise only a dimmed board background at 132.1. |
| c02 s26 | 158.7 | The `HOLE` photo (…0000N_002) repeats 137 s after c01 s07 (21.8), with the same "≈40 FT" card. Both `HOLE2` and `TOW` are also used within 3 min. | MUST | Put the "≈40 FT / WIDE" number card over the c02 s25 `cole-cut` hole zoom (a continuation of s25: `N()` over `L("cole-cut", zoom_at=-2, hole=dict(at=-1,…))`). Keep the photo for the hook only. |
| c02 s32-s33 | 178.9 | The portraits are grabs from the 2020 DVIDS video. Their burned-in graphic misspells the name "LEKEINA", which our own label spells "LAKEINA". The label calls them "OFFICIAL U.S. NAVY PORTRAIT". | MUST | Use the cropped copies `grab_769201_lakeina_m_francis_c` and `grab_769201_andrew_triplett_c` (portrait only). Label: "… · PORTRAIT FROM THE U.S. NAVY 20TH-ANNIVERSARY VIDEO, 2020 (DVIDS)". |
| c02 s09, s12 | 97.3 / 108.3 | The labels do not match the picture (`939943`). s09 says "ENGINEERING SPACES" but shows a sailor at the signal-flag bag on deck. s12 says "A GUNNER'S MATE AT … LAUNCHER" but shows a sailor writing at a desk in the dark. | MUST | Relabel to what is shown ("A SIGNALMAN AT USS COLE'S FLAG BAG, 2024" and "A SAILOR ON WATCH ABOARD USS COLE, 2024"), or move the windows to the launcher and engineering shots after a frame-check. |
| c02 s07 | 89.5 | "Her captain was Commander Kirk Lippold" sits over a 2025 ensign. A real photo exists: `nara_6611612`, Lippold aboard Cole in Aden, Oct 2000, but only 711 px. | NICE | Show `nara_6611612` small, inside a board card or a framed inset at no more than 700 px on screen, with the existing lower third. |
| c02 s30 | 172.9 | The label says "USS COLE MEMORIAL, 2014", but the picture is a bell ceremony on a ship's deck. The memorial stands ashore. | NICE | Label: "THE SHIP'S BELL TOLLS FOR THE 17, REMEMBRANCE ABOARD USS COLE, 2014 · U.S. NAVY (DVIDS)". |
| c02 s01 (+c05 s15) | 65.4 / 409.1 | The Aden harbour photo has a camera date stamp "10/20/2010" burned in at the bottom right. | NICE | Crop it out with a focus or crop that cuts the bottom-right 12 %, or add `crop` to `P()`. |

## c03 Ninety-Six Hours

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c03 s01 | 194.8 | The label says "SHORING TIMBERS BRACED INSIDE COLE, ADEN, OCT 2000", but `578152` ss16.2 is the 2017 sailor interview (talking head in a repair locker). | MUST | Use the archive crew-asleep insert in `dvids_vid_768849` around 1:00 (FOOTAGE_LIST l.14; frame-check), labelled "COLE'S CREW ASLEEP ON DECK, ADEN, OCT 2000 · U.S. NAVY (DVIDS)". |
| c03 s07 | 218.4 | "There was the crew." The label says crew asleep, but the frame at `578152` ss20.3 is the same striped shoring pole as c01 s09, and it shows no crew. | MUST | Move the window to the crew-asleep insert (about ss 21.5-23.5; frame-check). Or, if c03 s01 takes `768849`, use `578152` about ss22 here. |
| c03 s10-s12 | 228.1-237.5 | Overused 512x288 film plus a repeated picture. The striped pole and wedges appear at s07 (HEROES), s10 (`365987` ss109.5) and s12 (`365987` ss116) within 16 s. Five of the 18 shots in c03 are the 512x288 clip. | MUST | Keep s10. For s12 ("96+ HOURS" card), use an ILLUSTRATIVE Cole damage-control drill from footage group E (e.g. `dvids_vid_578155` 32-44 s, sailors in firefighting ensembles, labelled ILLUSTRATIVE), or the photo `nara_6610001` (crew escorting their ship on USNS Catawba). |
| c03 s17 | 254.6 | The label says "COLE'S PORT SIDE, THE HOLE COVERED", but the shot opens on an interior electrical panel (`365987` ss133). Its tail (135-138) is also the same window as c04 s03, 17 s later. | MUST | `ss=136.0` (exterior only, 136-141). Change c04 s03 (below). |

## c04 Carried Home

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c04 s03 | 272.0 | `365987` ss135-138 repeats the covered-hole shot from c03 s17. | MUST | `P("nara_6610001", "COLE'S CREW ESCORT THEIR SHIP ABOARD THE TUG USNS CATAWBA, ADEN, 29 OCT 2000 (U.S. NAVY / NARA)")`. |
| c04 s14 | 313.4 | The label says "COLE'S PROPELLERS OUT OF THE WATER", but the frame shows Cole's bow ("67") on Blue Marlin's deck. The words "the hole in her side laid bare" are not shown. | MUST | Relabel: "COLE'S BOW ON BLUE MARLIN'S DECK, 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS)". Better: move to the window where the port side and patch are visible (frame-check `365984` 0:04-1:03), or use `BM_LIFT2` (`cm_…001030_M_0557M_004`). |
| c04 s07 | 288.0 | The photo is Blue Marlin carrying the SBX radar (hull says "DOCKWISE", Pearl Harbor, about 2006). The label hides the date, so the photo reads as 2000. | NICE | Label: "MV BLUE MARLIN CARRYING A RADAR PLATFORM, PEARL HARBOR, 2006 (U.S. NAVY / NARA)". Or swap for `BM_LIFT2` (Blue Marlin off Aden, 30 Oct 2000). |
| c04 s21 | 339.8 | The label says "COLE ON THE BLOCKS AT PASCAGOULA", but the frame shows her still on Blue Marlin beside the Ingalls yard. | NICE | Label: "BLUE MARLIN WITH COLE ALONGSIDE INGALLS, PASCAGOULA, DEC 2000 · U.S. NAVY VIDEO · LOW-RESOLUTION ORIGINAL (DVIDS)". |

## c05 Who Did This

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c05 s17-s18 | 415.7-422.9 | USS The Sullivans is shown as USS Cole twice: a 1990s Cole photo and the 2025 Cole deck film, under "USS THE SULLIVANS". It is labelled ILLUSTRATIVE, but the stand-in is the ship this video is about, so viewers will read it as Cole. | MUST | Use the unused `SULL` cole-top already defined in `shots_c05.py` (l.9): `L("cole-top", moor_at=0.1, labels=[dict(text="USS THE SULLIVANS (DDG-68)", at="@Sullivans", red=True)], **SULL)` for s18. For s17 ("the same plan"), use `P(ADEN_AIR …)` with the kinetic text. Or download a PD Navy photo of DDG-68 (NARA or Commons, rights checked) and label it. |
| c05 s10 | 390.6 | "No one was punished" sits over `768849` ss3, a radial zoom-blur frame (the tour's opening transition). It is washed out, and the label "ENSIGN" does not match. | MUST | Use `768849` at the "ensign at the stern" window (frame-check), or `PHOTOEX25` ss20.5 (last used at 89.5, 301 s earlier). |
| c05 s13 | 401.8 | `365981` ss98 shows the same fantail salute frame as s03 (ss6), 40 s earlier. | MUST | Use the photo `dvids_img_6387513` (USS Cole colour guard, 20th anniversary, 2020) under the "53 RECOMMENDATIONS" card. |
| c05 s14 | 404.4 | The label says "MEMORIAL FLAGS ABOARD USS COLE", but the picture shows a sailor polishing a gold star set in the deck. | NICE | Label: "A SAILOR POLISHES A MEMORIAL STAR IN THE DECK OF USS COLE · U.S. NAVY (DVIDS)". FOOTAGE_LIST says to verify what the stars mean first. |
| c05 s25 | 445.7 | "Prosecutors indicted two Yemeni men in New York" sits over young sailors at Arlington. Nothing on screen proves it. | NICE | A New York map pin (`cole-route` with `pins=[NEW YORK, MAY 2003]`) or a `cole-board` card "INDICTMENT, S.D.N.Y., MAY 2003 · AN ACCUSATION". |

## c06 The Secret Prison

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c06 s05, s06, s09 | 478.7-498.2 | **A Guantánamo picture stands for the CIA prison.** The same Guantánamo walkway with a restraint chair (`384521` ss6/50/42) runs under "handed to the CIA", "the government's own records" and "WATERBOARDED … November 2002". In 2002 he was in CIA sites, not at Guantánamo, so the picture suggests he was tortured at Guantánamo. It also shows near the same frame three times in 20 s. | MUST | No camp imagery. s05: continue the `cole-route` from s04 with a pin "HANDED TO THE CIA · NOV 2002 · LOCATION: SSCI REPORT" and no photo of a site. s06: `ssci_cover` as a document push-in (DQ or `cole-board` bg) with "THE GOVERNMENT'S OWN RECORDS". s09: let the s08 `cole-board` card ("subjected to the waterboard at least three times", SSCI) carry on for the extra 3.8 s, with a "NOV 2002" tag. |
| c06 s02 | 469.2 | The Martins photo (`MARTINS`) is used again full screen at c07 s11 (571.5), 102 s later. | MUST | Keep Martins at c07 s11 (the 2011 death-penalty referral fits his Nov 2011 photo). Here use a `cole-board` card "PROSECUTORS' CHARGE: PLANNED THE ATTACK · AN ACCUSATION", or `dvids_img_72577` (Camp Justice, 2008, the year of the first charges), labelled. |
| c06 s11, s13 | 502.5 / 513.1 | The labels in `152596` are shifted. s11 says "THE OLD AIR TERMINAL" but shows the flag under storm clouds. s13 says "THE FLAG" but shows the brick Camp Justice sign. The s11 window (114-120) also overlaps c07 s17 (112-117, flag), 87 s later. | MUST | s11: `ss=117.0` (terminal) and keep the label. s13: label "THE CAMP JUSTICE SIGN, GUANTÁNAMO BAY, 2012 · DOD (DVIDS)". |
| c06 s03 | 473.0 | `384521` ss147 is a dark, soft frame (table edge and cable). It is the same frame as c07 s23 (see c07). | NICE | Use `283025` 40-50 s (judge's chair with gavel, 2011), or the courtroom tables at `384521` 104-126 s. |

## c07 Starting Over

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c07 s02, s20 (+c08 s23) | 533.1 / 601.3 / 720.0 | The air-terminal photo `cm_Former_air_terminal…` is full screen four times (462.8, 533.1, 601.3, 720.0), each within 3 min of the one before. It is also the dimmed background or card image in about 14 animations. | MUST | Keep it only at c05 s30 and c08 s23 (257 s apart). c07 s02: `152596` ss117 (terminal film, if not used at c06 s11) or `dvids_img_72577` (Camp Justice, 2008). c07 s20: `283025` 24-36 s (courtroom through the glass). Swap the animation backgrounds at c07 s21, c08 s04/s05/s20 and c09 s05 to `283025` stills or `dvids_img_64538`. |
| c07 s03, s13 | 535.3 / 578.7 | `152596` ss120 and ss125 show the same tents and red barrier, 43 s apart (the windows touch: 120-125.4 / 125-127.6). | MUST | s13 ("That was fifteen years ago", "ARRAIGNED NOV 2011" card): `283025` 24-36 s, or the `MARTINS` photo (Nov 2011 arraignment press conference) if c06 s02 moves as above. |
| c07 s18 | 594.8 | The board says "THE CHIEF DEFENCE COUNSEL, A MARINE GENERAL … HELD IN CONTEMPT" over the `KAMMEN12` photo (Richard Kammen, a civilian). This implies Kammen is the general who was held in contempt. | MUST | Change the `bg.jpg` to `dvids_img_64538` or a neutral courtroom still (`283025`). Never show a named person under another person's finding. |
| c07 s23 | 617.3 | `384521` ss148 is the same table-and-cable frame as c06 s03 (ss147), 144 s earlier. | MUST | Use `384521` 130-140 s ("PUSH TO TALK" close-up, if not reused within 3 min of c07 s04 ss131: then use `283025` 96-104 s, long rows of defence tables). |
| c07 s12 | 574.8 | "In November 2011, al Nashiri was arraigned." The timeline shows nothing new and repeats the s10 frame for 3.8 s. | NICE | Add the item `dict(year=2011.86, label="ARRAIGNED", at="@arraigned", red=True)`. |
| c07 s28 | 631.9 | The card says "MID-40s IN 2026 · STILL NO JURY". By 18 Nov 2026, 8 of 20 had been chosen (FACT_SHEET 76), so this reads as untrue in Dec 2026. | NICE | `"text": "STILL NO VERDICT"`. |

## c08 The Evidence

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c08 s09 | 670.1 | The still is **black**. `384521` ss72 falls in or near a black gap in the source, and it sits under a kinetic line. This breaks the owner's "no plain black text card" rule. | MUST | Use `384521` 64-70 s (wooden ramps; frame-check, the list times run about 2 s off), or `283025` 60-92 s (courtroom tables). Frame-check the whole 5 s. |
| c08 s18-s19 (+c07 s22, c09 s07) | 703.4-710.2 | `969811` ss50/60/66/141 shows the same "tug at Cole's bow" picture four times in about 155 s: c07 s22 (611.6), c08 s18 and s19 (two shots in a row that look identical) and c09 s07 (765.9). | MUST | c08 s18: `970910` ss75-80 (Cole leaving GTMO, a different look). c08 s19: `969811` 96-130 s (the bow entering the bay; not the window of c08 s29 at ss118). Keep c07 s22. c09 s07: see c09. |
| c08 s12 | 683.5 | The card says "$300M+ FOR THE FAMILIES". The 2012 Harrison judgment was for injured sailors and spouses (FACT_SHEET 77: "families/sailors"). | NICE | `lines=["$300M+", "FOR SAILORS AND FAMILIES"]` (also in `SUDAN[0]` and s14). |
| c08 s03 | 647.1 | The label says "COUNSEL TABLES", but the frame shows the judge's leather chair, a second judge's chair 7 s after s01. | NICE | `384521` 104-126 s (tables with monitors), as labelled. |
| c08 s27 | 736.1 | The "2 NOV 2026 · JURY SELECTION BEGINS" card shows `dvids_img_2231535`, a 2015 wreath ceremony at the Norfolk memorial. | NICE | `img3.jpg`: a courtroom still (`283025` frame at about 30 s, through the gallery glass). |

## c09 The Jury

| shot id | time | problem | MUST/NICE | concrete fix |
|---|---|---|---|---|
| c09 s21 | 817.5 | "WHY 26 YEARS?" is keyed to `@years` (+1.77). "twenty" is spoken at +1.13, so it lands 0.64 s late. | MUST | `"at": "@twenty"` (or `"@why"` at +0.29). |
| c09 s24 | 830.0 | "What was done to him **there** poisoned some of the evidence": "there" is the secret prisons, but the picture is the Guantánamo restraint-chair walkway (`384521` ss8). This is the same issue as c06. | MUST | Use the `ssci_cover` document push-in (as in c06), or let the s23 light-box hold on the "SECRET PRISONS" card for 4.3 s. |
| c09 s29 | 850.3 | "The crew of the Cole saved their ship in four days" sits over `578152` ss17, the 2017 talking head. The label says "SHORING INSIDE USS COLE, ADEN, OCT 2000". | MUST | `ss=19.5` (the shoring archive; frame-check), with the same label. |
| c09 s07 | 765.9 | This is the fourth tug-at-the-bow shot (`969811` ss141), 55 s after c08 s19. | MUST | `970910` ss10-30 (Cole leaving Guantánamo Bay, 2025), or `283025` 24-36 s under "2027". |
| c09 s14 | 792.0 | "Guarding the other ships of her group" sits over `RED24` (a damage-control drill in the dark). A transit photo exists. | MUST | `RED24B` (`dvids_img_8784734`: Cole transits the CENTCOM area, 4 Dec 2024), labelled as such. |
| c09 s12 | 781.8 | The label says "USS COLE'S CREW ON THE BRIDGE, 2017", but the frame at `578152` ss33 is the forecastle gun firing, with no crew. The words are "sailors serving aboard her today". | NICE | Frame-check 32-46 s for the bridge or CIC crew and move the window. Or use `HOME22` ss232 sailors at the rail (last used at 137.8). |
| c09 s04 | 755.7 | `dvids_img_64538` (Camp Justice tents) is only about 600 px (FOOTAGE_LIST), and it is shown full screen under "VOTE FOR DEATH?". It is soft. | NICE | `283025` 24-36 s (courtroom through the glass), dimmed. |

## Sensitive wording (checked, no change needed)
- Al-Nashiri: "accused" (c06 s01), "prosecutors say" (s02), "pleaded not guilty" (c01 s13, c06 s03), "presumed innocent" (c09 s08). The never-say words "mastermind" and "the bomber" do not appear on screen.
  The source photo stem `cm_Accused_USS_Cole_mastermind…` stays hidden. Keep it out of CREDITS captions on screen.
- Torture is attributed to the SSCI on every card (c06 s07-s10). "Tainted by the torture" is attributed to the military judge's ruling (c08 s05).
- The Navy findings are paired the right way (investigating officer, then the admirals: c05 s04-s07). The 9/11 Commission wording is quoted and named.
- The NYT plea-deal story is labelled "PRESS REPORT" every time. Abney's name in the c08 s21 caption comes from the same NYT report (FACT_SHEET 71, unverified press). Keep "the Times reported" in the narration.
- The `cole-cut` starburst blast icon stays drawn through all six c03 damage-control schematics. No sound goes with it, but a hole outline (no starburst) after c02 s25 would read less like a repeated explosion (NICE, not counted).
