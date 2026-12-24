# Hash lookup and pairing methods

[Mission index evidence](../story/mission-evidence.md) · [Catalogue joins](../inventory/catalogue-membership.md) · [English resource coverage](english-row965.md)

[All topics](../README.md) · [AI file list](index.json)

Start with hashes-and-pairings.tsv. Use ID and namespace together. Preserve leading zeros. Exact hash reproduction proves spelling only. Keep candidate labels separate.

## Guides and data

- [hashes-and-pairings.tsv](../../generated/hashes-and-pairings.tsv)
- [lookup.md](../../sections/hashes/lookup.md)
- [PAIRED-HASHES.md](../../sections/hashes/PAIRED-HASHES.md)
- [english-row965.md](../../sections/hashes/english-row965.md)
- [04-hash-identification.md](../../04-hash-identification.md)
- [33-every-hash.md](../../33-every-hash.md)
- [34-hash-resolving-methods.md](../../34-hash-resolving-methods.md)
- [open-pairings-20261217.tsv](../../generated/open-pairings-20261217.tsv)

## Catalogs

- [NEEDS-BY-DOMAIN.json](../../generated/NEEDS-BY-DOMAIN.json)
- [NEEDS-TRANSLATION.json](../../generated/NEEDS-TRANSLATION.json)

## Reference logic

- [decode_english_row965.py](../../tools/decode_english_row965.py)
- [hashnames.py](../../engine/hashnames.py)
- [gamelabels.py](../../engine/gamelabels.py)
- [gamenames.py](../../engine/gamenames.py)
- [meanings.py](../../engine/meanings.py)
- [textlabels.py](../../engine/textlabels.py)

## Constants

- [gamelabels__GAME_LABELS.json](../../generated/named/full/gamelabels__GAME_LABELS.json)
- [gamelabels__OWNER_LABELS.json](../../generated/named/full/gamelabels__OWNER_LABELS.json)
- [gamelabels__QUALIFIER_LABELS.json](../../generated/named/full/gamelabels__QUALIFIER_LABELS.json)
- [gamenames__COLOURWAYS.json](../../generated/named/full/gamenames__COLOURWAYS.json)
- [gamenames__ITEMS.json](../../generated/named/full/gamenames__ITEMS.json)
- [gamenames__VEHICLES.json](../../generated/named/full/gamenames__VEHICLES.json)
- [hashnames__KIND_WORDS.json](../../generated/named/full/hashnames__KIND_WORDS.json)
- [meanings__BASE.json](../../generated/named/full/meanings__BASE.json)
- [meanings__OWNER.json](../../generated/named/full/meanings__OWNER.json)
- [meanings__QUALIFIER.json](../../generated/named/full/meanings__QUALIFIER.json)
- [textlabels__SUFFIX_TEXT.json](../../generated/named/full/textlabels__SUFFIX_TEXT.json)
- [textlabels__TEXT.json](../../generated/named/full/textlabels__TEXT.json)

## Editor update · 21 December 2026

Skiller supplied Hashmap.txt@2893f9f6acd4. All 577,542 incoming IDs appear in the 584,959-row combined registry. The import added 1,453 IDs, filled 2,108 internal names and added 8,814 display labels to existing entries. Retain the 481 known alternate spellings with their provenance. The additions TSV lists the 12,375 changes. A display label alone does not establish an ownership field or grant.

## Additional references

- [dataset-comparison.md](dataset-comparison.md)
- [research-progress.md](research-progress.md)
- [STANDOUT-PAIRINGS.tsv](STANDOUT-PAIRINGS.tsv)
- [triaged-names.tsv](triaged-names.tsv)

## 23 December 2026 import

Skiller’s 23 December snapshot (8d6d7291b6a5) contains 605,981 IDs. The combined lookup grew from 607,826 to 609,157 IDs. Of the 1,645 changes, 1,331 are new IDs, 29 cover previously local-only IDs and 285 add display names to existing source entries. All 548 known alternate names remain available.

[Import changes](../../generated/hashmap-8d6d7291b6a5-additions.tsv)

## 23 December 2026 · second import

Skiller’s second 23 December snapshot (673cae63fb06) brings the lookup to 613,769 IDs. Its 610,613 entries add 4,612 new IDs, cover 20 formerly local-only IDs and fill 853 display names. All 548 alternate names are preserved.

[Import changes](../../generated/hashmap-673cae63fb06-additions.tsv)

## 23 December 2026 · third import

Skiller’s third 23 December snapshot (0b4304954f34) contains 618,841 IDs. It adds 8,228 IDs, bringing the shared lookup to 621,997. All 548 alternate names are preserved.

[Import changes](../../generated/hashmap-0b4304954f34-additions.tsv)

## 24 December 2026 import

Skiller's 24 December hashmap contains 619,014 IDs. It adds 168 new IDs, covers five existing wardrobe IDs and adds 49 task display names. Ten additional local catalogue references bring the combined lookup to 622,175 IDs. All 548 alternate names are preserved.

[Import changes](../../generated/hashmap-81a50840bc2c-additions.tsv)
