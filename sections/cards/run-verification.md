# Run verification · 1–25

Each row compares the start and end of its own branch. The two Run 25 reports are cumulative. Count the revised report once.

356 final report entries include 354 inventory increases, of which 341 also have a matching new world GUID, prop and XYZ coordinates. Two entries are unchanged. The earlier Run 25 report accounts for five additional archived rows. These totals count events, not distinct card editions.

| Run and source | Distinct held before → after | Report rows | Inventory increases | Paired GUIDs | Exceptions |
|---|---:|---:|---:|---:|---|
| [1](validation-history/run-01-a7b4b37c9ea23d5c.tsv) | 30 → 44 | 15 | 14 | 13 | Lexi Campbell (Gold) no standalone GUID, Lalo Velasco (Bronze) unchanged |
| [2](validation-history/run-02-c57a6e8c1967ae7a.tsv) | 44 → 59 | 15 | 15 | 15 | — |
| [3](validation-history/run-03-fddcc36fba1b614c.tsv) | 59 → 75 | 16 | 16 | 15 | Robbie Stine (Gold) no standalone GUID |
| [4](validation-history/run-04-7f107ceeddd9674d.tsv) | 75 → 90 | 15 | 15 | 15 | — |
| [5](validation-history/run-05-c57410e641ed081a.tsv) | 75 → 89 | 14 | 14 | 13 | Quinton Allen (Bronze) no standalone GUID |
| [6](validation-history/run-06-d15cd7bcd26980ca.tsv) | 90 → 105 | 15 | 15 | 15 | — |
| [7](validation-history/run-07-80bc2b293d1b8f97.tsv) | 105 → 119 | 14 | 14 | 14 | — |
| [8](validation-history/run-08-62170558787b3c9e.tsv) | 119 → 134 | 15 | 15 | 14 | Quinton Allen (Silver) no standalone GUID |
| [9](validation-history/run-09-498400509734b124.tsv) | 134 → 147 | 15 | 15 | 15 | — |
| [10](validation-history/run-10-b3a0e9cebaea5e20.tsv) | 147 → 161 | 14 | 14 | 13 | Quinton Allen (Gold) no standalone GUID |
| [11](validation-history/run-11-0e2e5f91a9b4e188.tsv) | 89 → 103 | 14 | 14 | 14 | — |
| [12](validation-history/run-12-551146ad9af242e8.tsv) | 161 → 176 | 16 | 16 | 15 | Leroy Rook (Gold) no standalone GUID |
| [13](validation-history/run-13-6c255b6e5721d524.tsv) | 176 → 189 | 13 | 13 | 13 | — |
| [14](validation-history/run-14-d0a2850723b6163a.tsv) | 189 → 203 | 14 | 14 | 14 | — |
| [15](validation-history/run-15-83cf121e231660d2.tsv) | 203 → 217 | 14 | 14 | 12 | Maleek River (Gold) no standalone GUID, Dominic Brizzolato (Bronze) no standalone GUID |
| [16](validation-history/run-16-c5bec81705d12e54.tsv) | 217 → 232 | 15 | 15 | 15 | — |
| [17](validation-history/run-17-311970a6afa7039d.tsv) | 232 → 246 | 15 | 15 | 15 | — |
| [18](validation-history/run-18-42215058fa6d369e.tsv) | 246 → 260 | 14 | 14 | 14 | — |
| [19](validation-history/run-19-d7cf4c9dc3cdab59.tsv) | 260 → 275 | 15 | 15 | 14 | Anthony Herndon (Gold) no standalone GUID |
| [20](validation-history/run-20-f7bece4bcd20436e.tsv) | 275 → 290 | 15 | 15 | 15 | — |
| [21](validation-history/run-21-24d98fe884743dc4.tsv) | 290 → 304 | 14 | 14 | 14 | — |
| [22](validation-history/run-22-22af0504c13a2615.tsv) | 304 → 319 | 15 | 15 | 14 | Leroy Rook (Bronze) no standalone GUID |
| [23](validation-history/run-23-556d732fab157003.tsv) | 103 → 116 | 13 | 13 | 12 | Leroy Rook (Silver) no standalone GUID |
| [24](validation-history/run-24-492863ed8442e692.tsv) | 319 → 340 | 16 | 15 | 14 | MonaLi$a (Gold) no standalone GUID, Laki Maivia (Bronze) unchanged |
| [25 initial](validation-history/run-25-545cc54b498e1bb8.tsv) | 28 → 32 | 5 | 4 | 3 | Vanessa (Gold) no standalone GUID, Mario Rugama (Red) unchanged |
| [25 including revisit](validation-history/run-25-5aeaf626531ea1b0.tsv) | 28 → 33 | 5 | 5 | 4 | Vanessa (Gold) no standalone GUID |

Both contributors feed one pool. Runs 5, 11 and 23 follow the same contributor branch. Run 24 also added six distinct cards from the personal revisit of Run 23 outside its own report. An inventory increase can be another copy. Mario Rugama was missing on the initial Run 25 visit and confirmed on the revisit.

Run 17 is the earliest combined world snapshot used for the structural audit. See the [480-edition score](fixed-card-audit.tsv) for the combined result.

## Found-count audit · 23 December 2026

[All run pairs](foundcount-runs.tsv) · [Per-edition changes](foundcount-changes.tsv)

Reopened 29 distinct source files covering the 26 recorded before-and-after pairs and checked all 480 found counts against the archive index. Both players contribute to one evidence pool. The comparison uses each run's own baseline. Pair 26 is the fixed Chastity test. The totals cover every edition in the files, including pickups outside the planned routes. Individual checkpoints are excluded from totals to avoid double counting.

All 361 inventory gains matched a count increase across 355 distinct editions. There were 358 transitions from zero to one and three from one to two. The latter were D'Angelou Miles and Zander Paton in Run 9 and Charlie Spears in Run 17. All three repeat gains also added a mapped world record. A positive count can therefore precede a later pickup.

347 gains added the mapped world record. The other 14 gains represent 13 editions, including two Leroy Rook Silver observations and MonaLi$a Gold. Blank world columns mean no assigned mapping. These observations measure pickups, not disappearance. The Run 12 comparison also lost Mateo Caballero Bronze from Lucia's inventory, found count and mapped world data together. The reason is unknown.

Run 1's 14 sequential gains each added one. The Run 25 intermediate and revisit added four and one. The separate Quinton Bronze test added zero on opening and one on pickup.
