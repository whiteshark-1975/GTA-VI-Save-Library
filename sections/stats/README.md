# Stats and completion

[All topics](../README.md) · [AI file list](index.json)

Use the stat and qualifier together. Menu totals describe the interface. Read actual values from the save.

## Guides and data

- [field-index.tsv](../../sections/stats/field-index.tsv)
- [field-guide.md](../../sections/stats/field-guide.md)
- [07-completion-lines.md](../../07-completion-lines.md)
- [20-records-and-stats.md](../../20-records-and-stats.md)
- [all-stats-fields.tsv](../../sections/stats/all-stats-fields.tsv)
- [combat-fields.tsv](../../sections/stats/combat-fields.tsv)
- [shops-venues-fields.tsv](../../sections/stats/shops-venues-fields.tsv)
- [stats-fields.tsv](../../sections/stats/stats-fields.tsv)
- [travel-fields.tsv](../../sections/stats/travel-fields.tsv)
- [unmatched-fields.tsv](../../sections/stats/unmatched-fields.tsv)
- [wanted-fields.tsv](../../sections/stats/wanted-fields.tsv)
- [category-results.csv](../../sections/stats/category-results.csv)

## Catalogs

- [shop_categories.json](../../sections/stats/shop_categories.json)
- [menu-totals.json](../../sections/stats/menu-totals.json)
- [checklist-catalog.json](../../generated/checklist-catalog.json)
- [compendium-catalog.json](../../generated/compendium-catalog.json)
- [completion-world-totals.json](../../generated/completion-world-totals.json)
- [completiondata-catalog.json](../../generated/completiondata-catalog.json)
- [game-stat-labels.json](../../generated/named/game-stat-labels.json)
- [qualifier-labels.json](../../generated/named/qualifier-labels.json)
- [stat-field-names.json](../../generated/named/stat-field-names.json)
- [records-stats-catalog.json](../../generated/records-stats-catalog.json)

## Reference logic

- [additional_stats.py.txt](../../sections/stats/additional_stats.py.txt)
- [menu_counts.py.txt](../../sections/stats/menu_counts.py.txt)
- [progress_fields.py.txt](../../sections/stats/progress_fields.py.txt)
- [category_views.py.txt](../../sections/stats/category_views.py.txt)
- [studied_fields.py.txt](../../sections/stats/studied_fields.py.txt)
- [shop_records.py.txt](../../sections/stats/shop_records.py.txt)
- [travel_history.py.txt](../../sections/stats/travel_history.py.txt)
- [combat_history.py.txt](../../sections/stats/combat_history.py.txt)
- [wanted_history.py.txt](../../sections/stats/wanted_history.py.txt)
- [consumption_records.py.txt](../../sections/stats/consumption_records.py.txt)
- [favorite_records.py.txt](../../sections/stats/favorite_records.py.txt)
- [favorite_catalog.py.txt](../../sections/stats/favorite_catalog.py.txt)
- [time_catalog.py.txt](../../sections/stats/time_catalog.py.txt)
- [time_records.py.txt](../../sections/stats/time_records.py.txt)
- [stats_records.py.txt](../../sections/stats/stats_records.py.txt)
- [checklist.py](../../engine/checklist.py)
- [compendium.py](../../engine/compendium.py)
- [completiondata.py](../../engine/completiondata.py)
- [statnames.py](../../engine/statnames.py)

## Constants

- [compendium__FOR_100.json](../../generated/named/full/compendium__FOR_100.json)
- [compendium__UNNAMED.json](../../generated/named/full/compendium__UNNAMED.json)
- [completiondata__BASE_JUMPS.json](../../generated/named/full/completiondata__BASE_JUMPS.json)
- [completiondata__BRIDGES_AND_KNIFE_FLIGHTS.json](../../generated/named/full/completiondata__BRIDGES_AND_KNIFE_FLIGHTS.json)
- [completiondata__KNIFE_FLIGHTS.json](../../generated/named/full/completiondata__KNIFE_FLIGHTS.json)
- [completiondata__STUNT_JUMPS.json](../../generated/named/full/completiondata__STUNT_JUMPS.json)
- [statnames__BASE_NAMES.json](../../generated/named/full/statnames__BASE_NAMES.json)
- [statnames__INFERRED_BASE.json](../../generated/named/full/statnames__INFERRED_BASE.json)
- [statnames__OWNER_LABELS.json](../../generated/named/full/statnames__OWNER_LABELS.json)
- [statnames__OWNER_NAMES.json](../../generated/named/full/statnames__OWNER_NAMES.json)
- [statnames__QUALIFIER_NAMES.json](../../generated/named/full/statnames__QUALIFIER_NAMES.json)

## Deaths by cause

Choose **Stats → All Stats → Edit deaths by cause**, or **Combat → Deaths**. Search for **Deaths by combat** to go straight to that row. Total deaths, causes and character values are independent. Changing a cause leaves every other count as saved. Mission deaths and suicides share their edits with All Stats.

Combat now shows 699 table controls plus 30 additional history controls. Deaths contains 32 controls in 12 original rows plus four aliases in two rows from All Stats. Counts overlap and cannot be summed. The four-save combat cause totals were 2, 78, 1 and 0, each with zero recorded for Jason and Lucia. Preserve those values. Weapon-specific causes remain with weapon history and sports gear. No story owner has been established for the extra unsigned overall death row.

## Identify 31 additional Stats fields

Find 31 newly named fields in Stats and Driving History. Review lethal and nonlethal gradings in Combat, water timers in Travel, and golf and pool records in All Stats. Restore a single edited value without clearing the rest of the draft.

The 96 additional controls retain their original identities and storage types. Combat has 30, Money history 22, All Stats 13, Wanted 9, Travel 7, Driving history 7, Fishing 6 and Favorites 2. Six developer controls retain numbers. Check 06 against a clean trash interaction and a separate doubloon pickup. Compare 07 and 08 around isolated cardio and strength sessions. For 15 and 16 compare studied fish and vehicle scans separately. No gameplay meaning has been verified for 28.

Keep water timers independent. Full plus partial equals the total on an early sample, but differences of −5,477 to +1,499 occurred elsewhere. A timed swim is needed for units. The game-time seconds counter rose 23,632 when the world clock advanced 23,637 seconds and the playtime counter advanced 1,397,856 ms. Keep these records separate.
