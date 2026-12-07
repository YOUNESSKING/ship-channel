# USS Cole (DDG-67): build notes

## Owner gates (V9 brief, 2026-12-07)
- Hook (`script/HOOK.md`): **pre-approved by the owner for this video** (V9 brief). Written to the gate anyway as two variants; 2 critic subagents (retention editor, naval-history viewer) both picked **A** (43/50 vs 38/50; accuracy 7 vs 5). Their edits applied (see HOOK.md).
- Animation decision sheet (`decision/sheet.html`): **pre-approved**; 2 critics pick per row (below).

## Facts
- `research/FACT_SHEET.md` (80 claims, contested + never-say + safe wordings) + 3 independent checks: `FACTCHECK_A_ship_attack.md`, `FACTCHECK_B_home_probes.md`, `FACTCHECK_C_case.md`. All FIX items applied to `script/NARRATION_v1.txt` (2,279 words).
- Main changes from the checks:
  - A: "Among the dead were"; Lt (jg) Triplett; "twenty-seven times before ... without being attacked"; the two co-chairs (not the report) said "in danger of sinking"; "near the waterline"; the Navy's withdrawn first account (attackers hid among mooring boats) said as withdrawn; "Steel twisted. Sailors were trapped".
  - B: 2024: Gulf of Aden and Red Sea, guarding her group, "saw combat" (her interceptor launch was off the Levant, not Aden); "the Navy's top admiral" (CNO Clark); hole "laid bare above the water"; Sudan: survivors and families, more than $300M, settled with families and wounded; route around the Cape of Good Hope (CNN / AP, Nov 2000: plan reported by defense officials; map labelled "ROUTE AS REPORTED, NOV 2000").
  - C: more than TWO years of rulings thrown out (Nov 2015 to 2018); plea deal "agreed the year before" and rejected (NYT, press); contempt conviction later thrown out; torture details came out over the years, fullest account 2014; "a big part of the reason"; death penalty sought "again" in 2011; "some of the evidence against him"; captured in Dubai, handed to the CIA weeks later.
- Al-Nashiri: always "accused" / "prosecutors say"; "He has pleaded not guilty"; "He is presumed innocent. There is no verdict."
- Trial status: last confirmed press report 18 Nov 2026 (8 of 20 chosen; group questioning due 2 Dec). **Re-check before upload** that "right now ... being questioned" and "by mid-November, eight" still hold.

## Script structure
9 chapters (`full/build/voice.py` CHAPTERS): c01 Hook, c02 A Refuelling Stop, c03 Ninety-Six Hours, c04 Carried Home, c05 Who Did This, c06 The Secret Prison, c07 Starting Over, c08 The Evidence, c09 The Jury.
Pronunciation (`full/build/phon_fix.json`): al-Nashiri `ˌælnɐʃˈɪɹi`, Abd al-Rahim `ˈɑːbd ˌælɹɐhˈiːm`, Pascagoula `pˌæskəɡˈuːlə` (Kokoro stressed PAS-ka-goula); Aden `ˈeɪdən`, Guantánamo, al-Qaeda, Lippold fine as written.

## Animation (new scenes for this ship, `lemo/`)
- `common/acr1.js`: USS Cole (Arleigh Burke Flight I) schematic line art (side profile, compartments amidships APPROXIMATE, blast hole), same API as the Maine module.
- `cole-plan` (profile + callouts + hole), `cole-cut` (cutaway, flooding), `cole-top` (paper chart, mooring + boat track), `cole-lift` (Blue Marlin ballast-down / float-on / rise), `cole-route` (paper chart world map, Natural Earth 1:50m land, public domain). Reused from the Maine: board, case, count, tele, bars, eras, light, scale.
- Map: `assets/maps3d/gulf_of_aden` baked (NASA Blue Marble + AWS terrain).
