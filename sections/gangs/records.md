# Gangs, hideouts and loot

## Gangs

### What persists after a hideout reset

Use the existing hideout loot list as the starting roster. For each site and loot slot, track the compendium discovery, hideout Taken flag, task progress, ownership, marker visibility, object visibility and interaction prompt independently. Record unknowns explicitly. Compare the same player and loadout before pickup, after reload and after a confirmed hideout reset. Use a separate untouched branch to check whether the item normally spawns at that reset.

- **Weapons.** Record the exact L1 action (collect, swap or none). A visible prop with no prompt may be exhausted. A swap prompt still allows interaction. Check again with the same inventory conditions as the control so ownership or a full inventory cannot explain a missing prompt. Keep a location in the permanent pickup list only when a repeat visit shows lasting loss of the pickup or marker and the save record is isolated. Run 19's nearby rifle is a candidate only. See the [chest comparison](../../11-collectible-cards.md#run-19--vice-city).
- **Vehicles.** A scan can record a base or standout discovery. The player reports no respawn after selling a stolen hideout car. From the same pre-theft save, compare scanning only, entering and parking inside, driving outside without selling, and selling. Record Taken at each stage and revisit after reset. If the unsold car stays away, check whether garage storage or an active vehicle instance explains its absence before assigning a permanent trigger.
- **Safes.** Compare unopened, opened with contents left, and emptied. After reset check the safe, its contents and the interaction separately. Replenishment is unverified.

### Gang totals · 19 December 2026

Each of the nine gang pages exposes eight saved int32 counters. Identify a row by the story owner, gang qualifier and stat base. The field table lists the 72 identities under Saved totals. Each gang also has separate site records. Successful hits can include repeat visits, while unique hideouts hit counts distinct sites. A saved total can disagree with the individual records.

Changing a gang total applies its signed difference to the corresponding All gangs counter, preserving existing offsets. Changing Hideouts cleared also recalculates gang and overall checklist progress. These edits leave individual sites, map flags, loot, tasks and inventory intact. The editor rejects stale values, invalid totals and ambiguous linked rows. Compare links a changed gang counter back to its editable field. All gangs is a linked summary.

Tested on disposable copies in the editor. In-game persistence and individual safe-to-task assignments still need verification.

### Loot slot identities · 19 December 2026

The sample has 44 owners with four numbered positions each. Match an item key (0x6112a557, u32) to its Taken flag (0x0e3a164e, bool) using the same owner and the same enterprisetaskslot1 through enterprisetaskslot4 qualifier. Slot order is independent of task order. Zero indicates an empty position in the inspected saves. Do not count empty positions as missing collectibles.

The sample has 97 populated positions, all taken, and 79 empty positions with Taken off. Chapter 4 Company Cars has 70 populated positions, 69 taken, and 106 empty positions. The local SARC0003 test fixture has 10 populated, five taken and 166 empty. These figures describe specific saves. Four additional owners outside the normal hideout list account for 16 positions in the sample. Their presence does not establish four more playable hideouts.

The player reports that a safe can be opened while the inventory is full, leaving loot behind. An unset Taken flag does not establish that a safe is closed. No mapping between safe opening and a particular task flag has been proven by that observation. Test opening without collecting separately from returning to collect.

Advanced loot slot edits change the saved identifier. They do not prove a pickup exists in the world. Check the linked Taken flag, task and inventory separately. In-game consequences of replacing a key remain unverified.

### Hideout verification · 16 December 2026

Session `20261216-192958`, SARC0001 has 39 counted sites plus the bonus Illegal Goods Store. All 97 populated Taken slots are true, all 99 task progress values are 1, but the Phoenix, Teniente Manana and Tropical Manchez tasks still have IsResolved false. Keep IsResolved separate from Taken and Progress. The comparison SARC0003 has six tasks at 1 and five at 0.

Weed Grow and Vespucci Mansion each have one safe Taken label and two safe tasks. Treat a single checkbox change as one counter increment or decrement, preserving the existing difference. This does not prove which physical safe is required. Sunrise RV Park and Brooks Boatworks each have two separately labeled safe slots. Do not pair by position.

The demo tested reset and completion on copies of all 40 SARC0001 hideouts and six discovered SARC0003 hideouts. These are editor round trips. Game behavior on reload remains untested. The editor preserves hits, unpaired task progress, IsResolved and inventory.

Engine: `gangs.py` 
Dump: `generated/gangs-engine.json` (GANGS, LOCATIONS, PER_GANG, TOTALS, ITEM_LABELS, MAP_NAMES)

Clearing ops needs Enterprises + Discovery + stats in sync. Inventing records for ops the game never registered is unsafe (`notes/reference/DEAD_ANGLES.md`).

Prose: `notes/reference/gangs.md`

### Key loot

[Compact loot pairings](../../generated/gang-loot-pairings.tsv) · [Task IDs](../../generated/gang-loot-tasks.json) · [English text source](https://github.com/psviethoa/gta6-text-lang/blob/932ac7cd076d67017eab4272c4fa7429243da638/en-US.tsv)

The seven hideouts below have 23 Enterprises tasks and 21 populated label slots in the reference save. Table core/0898 provides the generic labels. The editor uses `engine/gangloot.py` to resolve specific names by owner and label. Slot numbers can change across saves. Read the label and Taken flag on the same owner and qualifier. Never assign task IDs by array position.

| Hideout | Stats label | Loot | Evidence |
|---|---|---|---|
| Weed Grow | `0xa0cc8099` | Safe | Text |
| Weed Grow | `0x207afff4` | Albany Verdant Buccaneer | Site match |
| Weed Grow | `0xb28b2416` | Marabunta Grande Type 9 SMG | Site match |
| Hog Stars Garage | `0xdaeefb4e` | Final Chapter Shortstraw Shotgun | Site match |
| Hog Stars Garage | `0xdd720568` | Bravado Devil's Rope Gauntlet | Vehicle-only save |
| Hog Stars Garage | `0x7655311f` | Office Safe | Text |
| Sound4Sound Studio | `0x06986915` | Buckingham Bourbon Windsor | Site match |
| Sound4Sound Studio | `0x35c2bad6` | San4San K17 Pistol | By elimination |
| Sound4Sound Studio | `0x71611173` | Safe | Text |
| Mill Station Radar Base | `0x9d77d30c` | Locked Safe | Text |
| Mill Station Radar Base | `0xf86189e0` | Hostile Super400 Shotgun | Site match |
| Industrial Weed Grow | `0x15c91700` | Chronic Vatra | Site match |
| Industrial Weed Grow | `0x07f7d07a` | Safe | Text |
| Industrial Weed Grow | `0x06986915` | Vapid Cultivator Sandking | Site match |
| Leonida Carrier Warehouse | `0x709d847a` | Office safe | Site match |
| Leonida Carrier Warehouse | `0x9654ebf3` | Crowex Octane Midas | Site match |
| Leonida Carrier Warehouse | `0xfd6b9053` | GRX 556 Assault Rifle | Single pickup |
| Leonida Carrier Warehouse | `0x39a9bae8` | Canis Gunrunner Kamacho | Single pickup |
| Vespucci Mansion | `0x37704fa0` | Progen Royal Ruby Emerus | Site match |
| Vespucci Mansion | `0xc0e4c7ba` | Armory Safe | Text |
| Vespucci Mansion | `0x8081672c` | Kingpin Heathen Assault Rifle | By elimination |

The M7 and Vespucci safe labels each cover a site with two safe tasks. The exact safe number is unknown. At Leonida the rifle task is `c71099d7` and the vehicle task is `0dfe598f`. The rifle-only save has Taken label `fd6b9053` and completed task `c71099d7`. In the vehicle-only save, only `39a9bae8` is Taken. Vehicle task `0dfe598f` has progress 1 and rifle task `c71099d7` has progress 0. Both resolution flags are false. Taken and task resolution can differ. At Hog Stars, dd720568 is the Gauntlet despite the English string Custom Motorcycle. In SARC0003 (1bc2d0433c72) only this slot was taken, only task 375f5d10 advanced, and Gauntlet discovery 9ba7d70c had flag 3. All resolution flags were false.

Across all 39 hideouts there are 90 text matches and four additional pickup matches. Fishing Shacks SARC0003 (SHA-256 prefix 124f1f817222) has one Taken slot `111243ee`, one resolved task `2c63ad9b` at progress 1 and Kingfishers W-22 kit `0cb1ac53` at state 15 in the unlock list. Both character inventories contain the kit. June Warehouse safe-only SARC0003 (SHA-256 prefix 197185d5c60b) shows only `b6fb4e0f` taken and only `62f59685` (koltworksafe) at progress 1 and resolved. The safe is slot 2 here and slot 1 in the reference save. Text matches establish the displayed type. Exact reward names can require site evidence or elimination. Taken flags, Enterprises tasks, collectible keys and inventory ownership are separate.


## Gang stats

`gangs.apply` with `stats` writes `valuestolen` (goods stolen), `uniqueencounters`, and `kills` (members killed) on gang rows the save already has. A flat dict sets every gang, and `allgangs` becomes the sum. `{gang key: {goodsStolen, encounters, membersKilled}}` writes that gang. `0` writes 0. Leaving `stats` out leaves them as they are. No Enterprises record is invented.


## Gang operations

The op’s location hash has to match in three places: the stats rows (`ganglocationdiscovered`, `ganglocationcleared`, `successfulhits`, and each item slot), an Enterprises `Data` record that already exists (`0x10` discovered, `0x80` hit, `0x800` cleared), and Discovery `FlagState` (`0x200` discovered, `0x80` cleared). Setting only `ganglocationscleared.allgangs` moves the checklist line. An Enterprises record the game never wrote is not invented.

