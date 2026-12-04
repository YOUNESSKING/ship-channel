# USS Enterprise (CVN-65): build notes

## Animation style per moment (QUALITY_SYSTEM.md section 2a)
| moment | rule row | scene | notes |
|---|---|---|---|
| 8 reactors (hook, c02, c06 block, c08 recap) | inside the ship -> Line-Art Cutaway | `lemo/ent-reactors` | plan-callout row of the scene library (sbr-guns) with Enterprise content |
| 1,100+ ft vs Empire State Building | size -> blueprint scale sheet | `lemo/ent-scale` | scene library "scale sheet" (sbr-scale) |
| build price vs bill, 2011 vs 2013 estimates, 5 vs 15+ years, $536.7M vs $418.5M, real-money | cost/time -> number chart on the drafting grid | `lemo/ent-bill` | horizontal bars to scale, red = the point |
| 2012 -> 2034 start date, 14 years at a pier, finish ~2030 | time -> chart on the drafting grid | `lemo/ent-timeline` | |
| reactor compartment cut out whole (Hanford method) / cut into containers (commercial) | inside the ship -> Exploded Teardown | `lemo/ent-cut` (modes lift / chop) | ANIMATION · SCHEMATIC |
| Sea Orbit, Saigon, 9/11, Panama, around South America | where she went -> documentary map | `lemo/ent-orbit` (2D NASA Blue Marble) | 3D bakes would need world-scale terrain; the 2D Blue Marble keeps the documentary-map grammar (banner, red track, pins) |
| Mobile, Newport News, Cuba, Hawaii, Puget Sound->Hanford, tow route, Texas, SS United States reef | where she is/went -> pre-rendered documentary map | `three_scene` map_flight -> `lemo/prerender` | frame-exact, 2x supersampled |
| who regulates, bid dispute, Chamber letter | disputes/sources -> Visual Investigation board | `lemo/ent-board` | named sources; paraphrases marked PARAPHRASED, never in quotes |

Line art: the CVN-65 plan is an original SCHEMATIC (published dimensions: 1,101-1,123 ft overall, ~257 ft deck, angled deck,
starboard island; reactor positions APPROX.), not traced from a class plan: no public-domain CVN-65 plan was found in the footage
search. Step 4 (2-candidate stills judged by a critic): folded into the 2-critic review of the first 2 minutes, which covers
ent-bill, ent-reactors and ent-scale; see CRITIC_LOG.md.
