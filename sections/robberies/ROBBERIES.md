# Progress / Robberies

## Editing details

Each of the 11 categories has its own saved counters. Expand Robbery details for vaults, cash drawers, safes, lockboxes and cabinets. Unique counts are separate from totals. A dash means the save has no supported value in that column. The existing category summary retains its drawer, safe and vault controls where available.

Other saved robbery categories opens the shared panel. It covers seven store types plus All robberies, Bank jobs, Payday loans, Hold-ups and Smash and grabs. The shared panel lives on Convenience Stores and is reachable from every category. Its rows are independent of Convenience Stores. A combined qualifier and a location-type qualifier may have similar names and different values.

For these counters use the Total owner (`story000`) and match both the base and the qualifier in [the field dictionary](robberies-fields.tsv). Counts are unsigned 32-bit integers. Stolen value is a nonnegative 64-bit integer in whole dollars. Preserve decimal digits through browser and API transfers. Reject duplicate keys, missing values, wrong types and stale edits. Editing these fields leaves location bits and fully-hit counters unchanged.

The unqualified Total owner's `robbedvaultsunique` also appears in Stats → Completion as the Vaults Hit linked counter. Both controls share a single pending edit. This overlap accounts for 192 detail controls adding 191 previously unmatched Stats records.

### Shared robbery history

Every Robberies tab has the same history panel. The sample exposes 47 values across 14 records. The field registry indexes them once under Convenience Stores. One value is also the Faded Glory counter in Cheats, so 46 additional Stats records have named controls.

| Saved record | Qualifier | Owners | Type |
|---|---|---|---|
| robbed | shop, clean and the Kelly, Leonard, Lummox, Mariana and Vicedale county keys | Total, Jason, Lucia, With partner | u32 |
| bankvaultrobbed | none | Total | u32 |
| holdups, attemptedholdups | none | Total, Jason, Lucia | u32 |
| holdupcash | none, civilian, criminal, law | Total, Jason, Lucia | int32 whole dollars |

The editor matches the exact base, qualifier, owner and storage type. Missing or ambiguous values do not become zero. A Jason or Lucia edit updates Total by the same difference when all three rows are compatible, share a storage group and the saved Total equals the sum of both characters. With partner is independent. A direct Total edit can break that equality. Apply Total separately from personal changes to the same record.

The sample has 24 linked personal fields. Its attempted hold-ups are independent. Verify linkage on each loaded save. Changing a history value leaves individual location flags, cheat access and reward flags alone. In-game persistence still needs a console check.

## In-game reference

Transcribed from [all 11 menu screens](https://www.youtube.com/watch?v=5VArer9WGO4) in game order. A dash means the menu omits that field. These are reference values for the development save.

| # | Category | Vaults Hit | Cash Drawer Robberies | Safe Robberies | Stolen | Locations Fully Hit | Total Robberies |
|---|---|---|---|---|---|---|---|
| 1 | Convenience Stores | — | — | — | Cash $8,039 | 72/72 | 8 |
| 2 | Liquor Stores | — | — | — | Cash $7,674 | 14/14 | 5 |
| 3 | Fast Food Joints | — | — | — | Cash $292 | 22/23 | 56 |
| 4 | Jewelry Stores | — | — | — | Jewelry $207,419 | 20/20 | 16 |
| 5 | Pawn Shops | — | — | — | Jewelry $14,488 | 15/15 | 3 |
| 6 | ATMs | — | — | — | Marked Bills $53,225 | — | 6 |
| 7 | Payday Loans | — | — | — | Marked Bills $37,077 | 7/7 | 5 |
| 8 | Fleeca Banks | 4/4 | 8/8 | 8/8 | Marked Bills $31,526 | 8/8 | 3 |
| 9 | ShoreFront Banks | 1/1 | 6/6 | 6/6 | Marked Bills $335,835 | 6/6 | 43 |
| 10 | Lombanks | 3/3 | 6/6 | 6/6 | Marked Bills $122,072 | 6/6 | 3 |
| 11 | Independent Banks | — | 2/2 | 2/2 | Marked Bills $15,547 | 2/2 | 1 |

## Fast Food Joints — West Vice-Dale County confirmed

The development save at 22/23 shows one robbery for each known Marbles branch.

| Branch | Location hash | Discovery flags |
|---|---|---|
| West Vice-Dale County | 1a6ee210 | 0x80200 — register taken, fully hit clear |
| Key Lento | bc291d78 | No flag record |
| Salton | 40133175 | 0x80280 — fully hit |
| Ambrosia | 3f25a897 | 0x80280 — fully hit |

Session `20261216-052036`, SARC0001 reached 23/23. Total robberies rose from 56 to 57 and cash from $292 to $1,436. Only Marbles in West Vice-Dale County (`1a6ee210`, `fastfooddrivethru_ma_cnw_02_sg11912`) changed among known fast food records. Robberies rose from 1 to 2 and flags changed from 0x80200 to 0x80280 (+0x80 fully hit). Key Lento still has no flag record. This confirms the final completion for this player. The catalog still lacks a separate 23rd location ID.

## Read-only comparison

Used the engine type qualifiers plus `atmrobberylocations` for ATMs and `otherbankrobberylocations` for Independent Banks. All displayed amounts (`robbedcashvalue`), totals (`robbed`), fully hit counters (`0x85209c63`), drawers (`robbedtillsunique`) and safes (`robbedsafesunique`) match. Location flags are separate evidence.

The raw `robbedvaultsunique` counts are Fleeca 6, ShoreFront 1, Lombanks 4 and Independent 2. The menu shows 8 vaults across three categories while the four counters sum to 13. This snapshot alone cannot establish how the game selects or limits vaults. Preserve raw values.
