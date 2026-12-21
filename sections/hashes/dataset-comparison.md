# Dataset comparison • 21 December 2026

Compared all 28 tables in the [research browser](https://borderlands.be/dataset/) with the local project. The 223,459 source rows include overlapping catalogs. Import identifiers as text to preserve leading zeroes. The developer package includes source URLs in index.json and attribution in credits.txt. Tables are research references. No new writes to the game have been validated by this comparison.

## Garage

All 327 source models match by identifier. Of 128,853 distinct model and part associations, 15,958 appear in existing modification data and another 16,698 appear only in stock or recipe references. The other 96,197 are candidates for expanding model-specific lists. Parts are pooled across presets. Verify the slot, kit and saved value before applying an option. The garage folder separates label differences from new associations.

Gauntlet Hellfire has 23 additional tyre and 10 glass or tint candidates. Gauntlet Custom (1969) has six additional tyre candidates. Keep the models separate. Hellfire part 041746ac has conflicting chassis and brake paint labels. Preserve both until a controlled comparison settles it.

## Weapons

Of 2,488 distinct weapon, slot and part combinations across 85 weapon IDs, 1,032 match the setup or finish catalogs and 523 more match the engine alone. The 933 remaining combinations cover 332 distinct part IDs in gun-review.tsv. Matching uses the weapon, slot and part together. Kit restrictions require a second check. Start with one part change on one weapon and compare a fresh save. The 653 slot rows that match a palette can supply finish choices. Of 1,786 palette rows, 501 carry a name. Keep the preset, model and surface IDs separate from inventory identifiers.

## Wardrobe

All 6,311 clothing IDs already exist in GAME_ITEMS and join to shop metadata. The 1,147 withheld records include 135 with no previous NOT_OFFERED label. Some new labels are numbered placeholders. Preserve fit, exclusion reason and unlock conditions. All 8,404 extra item and pack pairs absent as literal concatenated IDs in outfit_index.py and npc_pool.py need compatibility review. Dynamically assembled pairs may already work.

## Cards and collectibles

All 480 card inventory IDs match the catalog. The crosscheck export omitted every world GUID. Joining the Run 1–22 evidence on both inventory and collectible IDs and checking method agreement restored 312 distinct GUIDs. Evidence covers 197 inventory deltas, 56 batch collectible deltas, 40 single pickups, four separate timestamps and 15 provisional route-order matches. No new world GUIDs came from the external catalog. The follow-up file separates 168 cards without a match from 15 provisional matches. Some cards may have no fixed world pickup. Never set clear data from inventory ownership alone. Keep the 33 additional catalog entries outside the 480 until availability is demonstrated.

## Names, story and resources

Against generated/hashes-and-pairings.tsv, 33,308 previously absent 32-bit IDs recompute from Puyodead1 names with lowercase JOAAT. This confirms numeric agreement only. Archive overlap lists 189,060 path rows with known IDs. There are 1,760 resource IDs and 191 text IDs outside the baseline. Counts can overlap other lists. The item, inventory and collectible tables contributed no new IDs to those namespaces. The 2,056 candidate text labels still require context.

Of 137 mission records, 20 content IDs occur in story-order.json and 32 have internal mission names. This supports lookup. Stage transitions, branching choices and safehouse changes require before and after saves. The idb_collectible resource df44a587f3e5b1e8 indexes 1,123 labels. Its index alone cannot establish map pickup behavior.
