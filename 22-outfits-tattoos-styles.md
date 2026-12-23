# 22 — Outfits, tattoos, magazine styles

## Outfits / wardrobe

[Character appearance, shape controls and drawing places](#character-appearance-and-persistence)

### Saved outfit pieces and states

Read the selected character’s saved outfit in PlayerAppearance (`9653b39d`). Inventory (`d3f59a5e`) holds the owned clothing rows. Looking only in inventory will miss the ordered outfit and its label. Preserve the ordered garment and state pairs, outfit label and flag. Ownership, wearing a piece and including it in a saved outfit are separate facts. The editor previews the proposed list. Export pieces reads the last applied list.

An alternate state must belong to this character and this exact garment in the observed or story outfit data. The engine checks a proposed substitution against the entire saved slot before offering it. Worn and unidentified outfits are protected. A state-only edit uses the strict writer. Adding or replacing a garment can also add clothing to inventory. A shared layer is a warning, since multiple pieces may intentionally occupy one layer.

On the tested SARC0001, Lucia had two alternate choices and Jason three. The military belt offered Default in place of Variant 1. Observed variant means a known saved state with no verified visual name. These choices depend on the input save. In-game appearance still needs confirmation.

| Resource | Role |
|----------|------|
| `generated/garment-labels.json` | **6047** garment hash → label |
| `generated/garment-story-deny.json` | Story-keep (194) + Mud Club shop removable (44) |
| `generated/shop-intros.json` | Shop intro flags (13) |
| `generated/barber-catalog.json` | Barber apply surface + sample live |
| `generated/nails-catalog.json` | Nail designs |
| `generated/magstyleunlocks-catalog.json` | Magazine style unlocks |
| `notes/outfit-pickups-apply.md` | Clothing pickup unlocks / sources |
| Engine `outfits`, `outfiteditor`, `items`, `barber`, `tattoos`, `removeclothes` | Apply paths |

Inventory section: `d3f59a5e`. The wardrobe row and the unlock state are different records ([05](05-hard-won.md)). `weaponunlocks` turns an owned garment that is already listed at 0 into 15, and leaves an unlisted garment unlisted. It does not insert the id. State 15 still has the new bit; 14 is the seen state.

`UnlocksMarkedNew` (`0x3d41a182`) is the clothing new-badge list. It is not the weapon-cosmetic diamond.

## Tattoos

| File | Contents |
|------|----------|
| `generated/tattoos-tattoos.json` | **772** tattoo entries |
| `generated/tattoos-pools.json` | pools |
| `generated/tattoos-styles.json` | styles |
| `generated/tattoos-unnamed.json` | unnamed — hash ID queue |

Checklist / unknowns: `notes/tattoo-to-be-checked.md` 
Helpers: `tools/edit_workspace/_unlock_mag_tattoos.py`, `_fix_tat_buyables.py`, `_restore_tat_checklist.py`

## Magazine styles (salon)

`collectibles2` MAGSTYLES (39) + experimental mag style unlock/back repairs. 
`magstyleunlocks.py`, `_unlock_all_styles.py`, `_unlock_mag_facials.py`

### Jason facial hair, Lumberjack

The scan key `0xddc7ab2b` reproduces as JOAAT of `uniquelookfacialhairstylemustachemale004`. The associated barber item is `0x699ad875` (`groomset_s01_face_mr1_032`). In one incremental comparison, exactly one UniqueCollectibles entry changed from (0, 0) to (scan time, 5) and exactly one unlock changed from 0 to 15. Both persisted across 13 later saves. The iFred Purple card was a separate InfiniteCollectibles pickup 100 seconds after the scan. No separate reading collectible changed. The title of the printed magazine is unknown.

### Lucia makeup, Diamond Adorned Pink Cat Eye

Run 12 compared SARC0013 in 20261219-090010 and 20261219-104403. The only changed UniqueCollectibles entry was `0x1b29ab11` (`uniquelookmakeup003`), from (0, 0) to (1797673068, 5). The only changed unlock was `0x23a9fb35` (`cosmetic_mpr_gen_facefull_00030`), from 0 to 15. The player reported a pink cat eye magazine on an accidental house visit. The catalog identifies the cosmetic as Diamond Adorned Pink Cat Eye. The printed magazine title remains unknown. Malena (Red) was a separate card pickup 39 seconds later.

## Hash ID

Many tattoo award hashes are labeled `tattoo_award_collectible_*` / Unknown — queue for identification like Unique pool.

## Changing the order of a saved outfit

Under Wardrobe → Saved outfits → Edit pieces, use Earlier or Later to move a garment together with its style. The position badge shows its place in the proposed order. Saved position lets you compare the two lists. The pending summary names added, removed and restyled pieces. Search and category filters stay with the selected character and slot until cleared.

For a pure reorder, the existing pairs must match exactly as a multiset and the owner, slot, label and flag must still agree. Validate the existing outfit and proposed list, rewrite only the selected outfit record and verify the section after rebuilding. Do not reconcile missing clothing ownership during reordering. A reorder combined with new or substituted garments uses the replacement path and can add missing items.

The list order is verified in exported data. A different visual stacking order in the game is unconfirmed.

## Character appearance and persistence

[Drawing places by kit](sections/characters/appearance-places.tsv) · [Physique and growth](21-gym-player-news.md)

### Reading a character

| What to read | Record or field |
|---|---|
| Character entry | PlayerAppearance → `32fe6867`. Match the entry key, Jason `072b3ff4` or Lucia `d058819f`, independently of array order. |
| Records for that character | `05d6ce7c` contains 31 keyed records in each sample. Only the 11 IDs in `outfits.OUTFIT_SLOTS` are candidates for saved outfits. Neither number is the count of occupied or visible slots. |
| Ordered pieces | `fb5bb20d` holds kit `65121749` and state `3eaddcd7` pairs. Keep duplicates and original order. |
| Occupancy | Check label `ce95106e` and flag `d690d968` as well as pieces. A named outfit with zero pieces is occupied. Preserve unknown flags. |
| Appearance versus fitness | Read build kits from the look and fitness from ScriptCharacterPhysique. Never rewrite a different look solely to make them agree. |

[Build observations](https://github.com/whiteshark-1975/GTA-VI-Dataset/blob/main/research/appearance-builds.tsv) · [Shape option lookup](https://github.com/whiteshark-1975/GTA-VI-Dataset/blob/main/research/shape-options.tsv) · [Drawing place totals](https://github.com/whiteshark-1975/GTA-VI-Dataset/blob/main/research/drawing-places.tsv)

Read PlayerAppearance (`9653b39d`) separately for each protagonist. Start with the base look (`3db5f65a`). Compare the other records containing a head and report differences. The first record in file order can represent a different build. Keep the worn outfit (`9d26590d`), named outfits, inventory and the drawing cache (`cabbe057`) separate. The two outfit pointers are `6a7e136d` and `8272bc03`.

**Local observations, 23 December 2026.** Read-only checks on Genesis, 999% v1.0.3 and the two library samples found 23 cache entries per character in all eight reads. Some saves share progress. These are four files, not four independent playthroughs.

| File | Character | Physique value | Base build kit | Build in record 13cbed55 | Head-bearing records |
|---|---|---:|---|---|---:|
| Genesis | Lucia | 0 | 9d40f390 | absent | 1 |
| Genesis | Jason | 8 | 8595c4c1 | absent | 1 |
| 999% v1.0.3 | Lucia | 12 | 4f23a9d1 | 595dfcfc | 4 |
| 999% v1.0.3 | Jason | 8 | 8595c4c1 | 3d95302f | 3 |

The physique value in ScriptCharacterPhysique (`46f14889`, field `98a91935`) equals four times the strength level plus the weight level. Build layer `1e047664` is separate from individual shape adjustments. Preserve existing build kits, including differences between records. A single physique value need not identify a unique build kit.

### Drawing places

For each kit in the local engine's `charlooks.ALL_CACHE`, read the distinct drawing-place value in `$0xb53667be.$data`. Compare its unsigned ID against the lowercase JOAAT of candidate words. The TSV preserves the original role alongside the match. A match supports a location label. It cannot establish ownership, wearability, intended spelling or compatibility by itself.

| Evidence | Local kit records |
|---|---:|
| Candidate word from the placement study, recomputed locally | 2,919 |
| Additional word from our hash lookup, recomputed locally | 47 |
| Zero place ID | 89 |
| Nonzero place ID without a matching word | 118 |
| Total | 3,173 |

The 2,966 matches cover 100 distinct place IDs, including 167 records with tattoo words and 13 with makeup words. These are drawing records, not counts of items for sale. For example, kit `401aa6e3` has role `tattoo` but place `9f7ce58f` matches `makeuplipstick`. Kit `9a99d035` has the same role but place `f8bb65be` matches `armortorso`. Kit `8cfc7d07` has role `decal` and place `b28d1f1a` matches `tattoohandrt`. Use the place for display grouping and retain the role for existing write logic. Leave zero, unknown and conflicting places explicit.

### Shape controls studied in Astra XO 2.2.0

The [NotHGM slider table](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/sgx164/bodysliders.py) describes 35 layers with 438 distinct selectable kits. Each layer has 5–21 defined options. The wider classification covers 517 kits, including 24 build kits. Do not offer every classified kit as a slider choice. Our lookup already contains 433 selectable IDs and 33 layer IDs. The four local saves had no selectable kits in their head-bearing records. A missing override is distinct from an explicitly stored zero.

The two missing layer IDs are `c3f0ff7d` (buttock shape) and `7adb761f` (belly roundness). The five missing selectable IDs all belong to the latter. These are external table associations, not recovered internal names or locally tested edits.

| Belly roundness | Kit ID |
|---:|---|
| 0.2 | 73064183 |
| 0.4 | d7680c95 |
| 0.6 | 301a4048 |
| 0.8 | c7cd71d8 |
| 1.0 | d1b7ec38 |

**Reference behavior, not a Preview 11 feature.** The [character writer](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/characters.py#L854-L905) applies changed layers to the selected character's head-bearing records. It handles slider kits that occur after grooming entries so hair and beard stay later in the ordered list. A shape-only operation leaves physique, inventory, worn outfit, pointers, drawing cache and the other character unchanged. Reset uses the chosen look's defaults. Undo requires the previous bytes. The continuously deformed 3D figure is a preview, not a floating-point save field.

### Editing and recovery checks

These are regression cases for editor implementations. They do not assert defects in any specific release.

- A move includes both the source clear and destination fill. Removing either half in Review or Undo must restore the prior pair and keep unrelated edits. Inspect the final request for a stranded clear.
- Keep one selection per owner and clothing position across pickers. Remove an old selection directly instead of replaying a click that may now target another view. Multiple intentional layers remain valid.
- If the prepared revision has a recorded digest, verify every recovery candidate before inspection or repair. A matching filename, length and modification time cannot establish byte identity. If nothing matches, preserve the files and report the mismatch.

### What to test before writing

1. On a working copy, select one layer, reopen and compare every affected look. Repeat the same choice to verify no further changes. Clear only that layer and check the original kit order, hair and beard.
2. Check clothing after an in-game resave. Our engine already prioritizes zero-based cache positions 12–21. The [persistence study](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/stay_on.py) reports one 27-entry cache returning with 23 entries. Identify overflow by name before applying. Preserve 0–11 and 22. Do not truncate arbitrary entries or treat that one example as a universal limit.
3. For an appearance swap, verify the face, paired hand and foot skin kits, grooming, equipped cosmetic flags and corresponding base-look copies independently. Retain the old skin if a match is ambiguous. Check makeup against the selected face. Do not interpret cosmetic ownership as proof it is currently drawn.

Source review of [Astra XO by JazzBuzz](https://github.com/jazzbuzz/astraxo-gta6-save-editor/tree/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a) covered [placement words](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/tattoo_places.py), [cosmetics](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/cosmetics.py) and [skin matching](https://github.com/jazzbuzz/astraxo-gta6-save-editor/blob/17d1d4020dfc8e5c6ecdd4ae97baa0dad26ac50a/engine/look_skin.py). No third-party writer was run on these saves.
