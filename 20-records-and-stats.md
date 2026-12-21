# 20 — Records & stats (`SEC_STAT`)

## Favorites · 20 December 2026

The reference save contains 38 owner and category combinations across 19 categories. The 82 fields include 38 favorite IDs and 21 label IDs (u32), 17 favorite times and three held durations (int64), and three kill counts (int32). The Total row belongs to Story. Each owner has an independent favorite. Vehicle and Land vehicle can coincide while storing different times. Never derive one from the other or add personal counts into Story. The nine arcade fields remain in Games.

The [choice list](sections/stats/favorite_catalog.py.txt) contains 141 named category choices observed across 188 distinct readable local saves. An ID and its label must occur together on the same owner and category to qualify. A named selection updates only those identifiers. There is no verified effect on inventory or discovery. Custom IDs stay editable with the [typed controls](sections/stats/favorite_records.py.txt). The qualifier 0x8870468e hashes from healthstate. The recorded healthy ID 0x27e0ea64 is paired with label 0xee2b6c83. Raw time units and one exercise ID (0x08c198c4) still need confirmation. The A and B suffixes distinguish two bar records with the same name.

## Consumption · 20 December 2026

The reference save has 446 consumption rows plus 21 history rows. The latter add 59 controls. Nine `numused` qualifiers have Story, Lucia and Jason u32 counts, including `foodanddrinks` (0x47475609) and ammo (Shots fired). Buffs and overpowers each have four int32 trios covering all, health, stamina and focus. A character edit follows through to the Story total when the three original counts match the owner sum and their identities and types agree. Explicit totals take priority. There is no verified rule summing across qualifiers.

Healthy, hungry, tired and unhealthy each have two personal `timeinhealthstate` int64 fields. Preserve raw decimal values until the unit is confirmed. No Story time is synthesized. See [Consumption records](sections/stats/consumption_records.py.txt).

## Combat · 20 December 2026

Stats → Combat exposes 395 rows and 695 values on the reference save. Damage, streaks, hits, melee counters, tires popped, furthest kill, time aiming and time in combat retain their individual stored values. Streak qualifiers 0x835ab535 and 0xb224946f remain unidentified. Combat durations use raw int64 values pending a timed check.

Weapons → Weapon totals opens the same 11 fields as Stats → Combat → Weapon totals. Story, Jason and Lucia each have a separate float for `weaponaccuracy`. The observed values differ from simple hit-to-shot ratios. The Story records include `weaponswitches` (u32), weapon-qualified `kitscollected` (u8) and `nummods` (int32), and five slot-qualified `purchased` counts (u8). Changing these history fields leaves inventory and shot records alone.

## Travel · 20 December 2026

Vehicle theft covers all vehicles, police vehicles and police cars. The three raw durations per group are `timeinstolen`, `timeincarjacked` and `timeinstolenorcarjacked`. Across 188 distinct readable saves the first two added up to the third in 188 police vehicle and police car examples each, and 170 all-vehicle examples. Use sum is optional. The combined field remains editable. Theft methods, hotwiring, carjackings, impounds, damage and repair counters are separate. Nine vehicle classes have `totaldamage` floats. Average and fastest speed retain raw units.

Stats → Travel exposes 163 rows with 291 editable values on the reference save. Taxi passenger uses (`numused`, `passengertaxi`, 0xdde6d19d) has a separate Story count. The nine `timepass` fields use the same vehicle qualifiers as `distpass`. Only the Story total exists for these passenger durations. The editor displays milliseconds as hours, minutes, seconds and milliseconds, preserving the original int64. The unit is consistent with distances and driving times and awaits an in-game timing check. For example, 119468770 with 2624038 metres by car implies about 22 metres per second.

For `numpurchased`, qualifiers `transport` and `taxis` each have three u32 counters for Story, Jason and Lucia. These count purchases. No fare amount or taxi mission result can be inferred. Travel and Money history share the same six controls. A player edit updates Total when the original three records form a verified sum, unless Total is edited explicitly. See [Travel reference](sections/stats/travel_history.py.txt).

## Section

| Hash | Constant |
|------|----------|
| `0635cbd9` | `money.SEC_STAT` |

## Catalog

All editor Specs (id, base, qual, owners, unit): 
`generated/records-stats-catalog.json` (~91 rows)

Use the [records and stats catalog](generated/records-stats-catalog.json) to look up stat definitions.

## Owners

| owner | Meaning |
|------:|---------|
| 0 | Total / orphan total row |
| 1 | Lucia |
| 2 | Jason |

Some lines are **total-only** in the save (no L/J rows): e.g. Times busted, packages/meteorites fenced. editor UI may still show empty L/J boxes.

## Orphan totals

If total ≠ L+J before edit, auto-sync may **not** rewrite owner-0. Force total explicitly (Example: runover 83, vehicleweapon 68 after L/J set).

## Wanted examples

| Spec id | Fields | Notes |
|---------|--------|-------|
| `evaded_l6` | `evadedwantedlevel` / `level6` | count per char |
| `wanted_time_l6` | `timeinwantedlevel` / `level6` | **milliseconds** (45 min = `2700000`) |

## Apply

```python
savedit.apply(b, {"stats": [
 {"group": "...", "row": n, "base": ..., "qual": ..., "owner": 1,
 "value": old, "newValue": new, "label": "..."},
]})
```

Resolve rows by matching joaat(base)/joaat(qual) via `savedit.stat_rows`. Prefer building changes from Specs in `records-stats-catalog.json`.

## Related

- Gym levels / bars / Professional / love → `levels`, `growth`, `player` (not always STAT rows)
- News read → `newsapp` (separate section)
- Shooting range scores → explore / range editors

## Reading the field inventory

[Field index](sections/stats/field-index.tsv) lists 23,760 distinct STAT addresses in the bundled reference. Count each owner, base and qualifier combination once. Where two screens share a field, the Route column lists both. For example, Pinhole under Cheats and successful hits with a partner under Gangs point to one value. A section table can therefore have fewer rows than controls visible in that section.

| Evidence | Addresses | Meaning |
| --- | ---: | --- |
| Control | 23,533 | A corresponding control was found while reading the sample. This includes grouped operations. |
| Linked control | 26 | A character operation maintains the related stat. |
| Read only | 201 | The editor presents a saved fact without an independent write. |
| No direct match | 0 | All sample STAT addresses have a route. Some meanings remain unknown. |

This inventory covers one save's STAT section. It does not measure other script sections or prove console persistence. The 61 cheat switches, for instance, live outside this table. See [Challenges and Cheats](23-challenges-cheats.md).

## Additional saved counters and radio choices

The reference save has 96 additional direct controls. Look under Money history (22), Combat (11), Wanted (9), Travel (2), Favorites (2), Vehicles → Driving history (5), Animals → Fishing (6) and All Stats (39). The latter includes 37 values with known storage but unresolved meaning. Their numbers identify controls, not in-game names. Verify them on disposable copies before interpreting a change. Unconfirmed time units remain raw. Consumption shows three protected mission coffee counters for Total, Jason and Lucia.

Radio favorites offer The Chamber 106.6, VCRR and Thrillbilly Mud Club Radio. Only the least favorite selector offers the observed empty value. Keep unrecognized IDs intact. The saved ID is independent of play time. Regular Favorites pair the matching label with the selected ID.

Match owner, base, qualifier, storage type and previous value before writing. Use exact decimal strings for large integers. Compare links the new records to their originating page. The field index measures address coverage for this sample only. It cannot establish the meaning of every value or console persistence.
