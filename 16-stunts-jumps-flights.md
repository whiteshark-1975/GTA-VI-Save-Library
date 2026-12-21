# 16 — Stunts, jumps, bridges, flights

## Group counters

Activities → Stunts shows six Story counters in each group and a seventh for Stunt Jumps. The qualifiers are `stuntjumps`, `underthebridge`, `knifeflights` and `basejumps`. Auto-set from saved records uses the entire applied group across pages. It stages only known discrepancies and preserves pending edits. Apply location changes first to include them.

| Counter | Saved field | Source for Auto-set |
|---|---|---|
| Discovered | numfound | Count discovered locations |
| Completed | uniquestuntscompleted | Count completed locations |
| Total runs | stuntscompleted | Sum times completed |
| Attempts | stuntsattempted | Manual, u32 |
| Failures | stuntsfailed | Manual, u32 |
| Par times completed | partimescompleted | BASE only, count true partimecompleted flags. Other groups manual |
| Challenges completed | stuntjumpchallengescompleted | Stunt Jumps only, count completionstate 3 |

These controls leave county and overall totals separate. Incomplete location evidence leaves the corresponding suggestion unavailable.

The six `totalstunts` fields share one identity across the four views. Unique completions also appears under Stats → Completion. The overall par counter can differ from the BASE tally. Keep it independent.

County qualifiers use `stuntjump` or `underthebridge` + county + `countylocations`. Both have int16 unique completions. Jumps also have int16 challenges. The engine's STUNT_COUNTIES capacities in Vice-Dale, Mariana, Leonard, Lummox and Kelly order are 55/17/13/16/29 jumps and 67/35/32/17/51 bridges. The UI warns above capacity while retaining manual edits within storage limits. Capacities alone cannot assign individual locations to counties.

## The jump hash and its stats

Each jump hash is the parent. The card reads children on that same hash. Detail and the same rule for races and robberies: [05](05-hard-won.md).

| Child | Meaning |
|-------|---------|
| `found` | The jump is known |
| `completionstate` | `1` landed. `3` landed plus the stunt-jump challenge, or a base jump under par |
| `numtimescompleted` | Repeat count |
| `partimecompleted` | Base jumps only. The par tick |
| `farthestdist`, `fastestspeed`, `maxairtime`, `mostheightgained` | The run. Also `activity_distance_in` where that row exists. `mostflips` and `mostrolls` are on the jumps that have them |

“Mark done” writes `found` and `completionstate` 1. The same edit writes the run when `records` is sent: `[fastestspeed, farthestdist, maxairtime, mostheightgained]`. `[0, 0, 0, 0]` writes a zero run. Leaving `records` out leaves the run as it is. A new save has those rows at 0 until this edit writes them.

Under-the-bridge and knife flights stay at `completionstate` 1. No save holds them at 3, and they have no challenge counter.

### Separate run value

The unqualified Total owner has an `activity_distance_in` int64 per stunt qualifier. The 25 BASE jumps use the stored time in milliseconds. There are also 130 stunt jump and 242 flight rows. In the reviewed late-game save, 24 jump values were positive. Seventeen equalled `maxairtime` and seven differed. All 52 positive flight values equalled `maxairtime`. Many other records had a zero in this field and positive airtime. The Chapter 4 checkpoint had four positive jump values, all equal to airtime. These observations do not establish the units or aggregation rule for the 372 non-BASE rows. Preserve the two fields independently. Never infer metres from the internal name.

Unpaired hash↔name on these lists: [34](34-hash-resolving-methods.md). Checkmark only, or a faked stat read in batches of 40 or 50.

## Stunt jumps (130)

| Need | Value |
|------|-------|
| Found | `completionstate = 1` |
| Challenge | **`3`** (+ challenge counters) |
| Progress lines | discovered / completed / challenges completed |

Hashes, every one named: `generated/named/stunt-jumps.json` (130 place names). The old `generated/ref-stunt-jumps.json` scrape is not the list. 
Editor: `notes/send-explore-editor/stunt-jump-editor.md` 
[Stunt jump pins, hashes and challenges](generated/named/stunt-jumps.json)

## Base jumps (25)

[All 25 jumps, par limits and observed results](sections/stunts/base-jumps.tsv). The maximum edited time is one millisecond under par. Reading preserves existing values. Maven Residences was already known. The other 24 labels were matched by best time.

The in-game cards from the [16 December stream](https://www.youtube.com/watch?v=fcyHOlJIMk4) matched 25 distinct personal bests in SARC0001 session 20261216-192958. Menu position follows the observed distance order. Catalog pins remain stable. Bluegrass showed 1.10:000 (70 s) and Mount Kalaga showed 1.7:000 (interpreted as 67 s).

## Under the bridge (202)

The [242 flight pairings](generated/flight-map-pairings-242.tsv) include 202 bridge flights and 40 knife flights. Save Garage 1.63.1 bundles GTAVIMap data by jeanropke in `ui/map/places.json`. Within each category, the same marker index supplies the hash (`k`), map label (`t`) and marker ID. Each hash set exactly matches its engine list and generated catalog. These are map labels. In-game wording may differ.

## Knife flights (40)

All 40 hashes: `generated/named/knife-flights.json`. Shared pool with the bridge family — see `notes/reference/knife-flights.md`. 
`hasCard: false` style rows: disable card editors.

## Engine / explore UI

`notes/send-explore-editor/explore-editor.md` — unified explore fill rules, `hasCard`, neverTouch Wyman.
Compare covers 46 distinct stunt counters across six shared totals, 25 group fields and 15 county fields. A county value above the location count triggers a warning and remains editable.
