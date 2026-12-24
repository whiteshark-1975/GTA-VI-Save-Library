# Single-file lookup

[Open hashes-and-pairings.tsv](../../generated/hashes-and-pairings.tsv). Read with a UTF-8 TSV parser, preserving ID as text. Match the complete ID and namespace. Decimal indexes are separate from Hash32 and Hash64.

| Status | Meaning |
|---|---|
| Documented | A topic table supplies a name. Read Evidence for the strength of the link. |
| Scoped | Use Details JSON and match the owner or hideout. Pairing is deliberately blank. |
| Open | A tracked question remains. See Review reference and Review notes. |
| Candidate / Source candidate | A proposed event link or source classification. Verify independently. |
| Candidate with naming conflict | Incoming name and Lists preserve the original import. Review notes give the alternate name, type and source. |
| Imported | Upstream name only. |
| Catalog only | Local aliases without an imported name or detailed pairing. |
| Unknown | No name in these sources. |

DisplayName preserves the rendered text from the source export, including escaped characters. Incoming name holds its internal identifier where available. A display string alone cannot establish a save field pairing. Catalog names and Unverified suggestions preserve separate source columns. Review notes retain alternate source names, types and source tags. At `0x3f1ad693`, both `kellyartpuzzle` and `murderislandtranq` reproduce the ID. Check the event context before choosing a name. Details JSON contains individual evidence records for multiple contexts, model versus discovery IDs, alternate weapon parents, race rewards and marker references. ParMs and MaxBestMs use milliseconds. The Open filter covers the active pairing queue.

## 22 December import

Skiller’s 22 December snapshot (8a675f4826cf) has 604,621 rows. It adds 23,275 IDs, covers 3,804 existing local IDs, adds 2,130 display names and fills one internal name. The combined lookup has 607,826 IDs. Preserve 548 alternate names, including 65 new capitalization differences. Two new tutorial conflicts remain open. For 0x71666395 keep sustransactions and LuciaReleaseEarlyReminder. For 0x1e00987f keep opensafehousedronemode and PlayerSpottedByCCTV.

[Import changes](../../generated/hashmap-8a675f4826cf-additions.tsv)

## 23 December 2026 import

Skiller’s 23 December snapshot (8d6d7291b6a5) contains 605,981 IDs. The combined lookup grew from 607,826 to 609,157 IDs. Of the 1,645 changes, 1,331 are new IDs, 29 cover previously local-only IDs and 285 add display names to existing source entries. All 548 known alternate names remain available.

The 230 matches to project references include 28 newly labelled objectives, Off-Road Mod Shop and 201 newly populated display names. Examples include Pay Wyman for the Mamba GT (0x0255e860), Race Against Yago (0x57b4d816) and Seaside Meditation (0x098d243f). The 161 weapon reward and 135 weapon preset candidates require independent evidence before use in edits. No new pickup or mission-stage mapping was established.

[Import changes](../../generated/hashmap-8d6d7291b6a5-additions.tsv)

## 23 December 2026 · second import

Skiller’s second 23 December snapshot (673cae63fb06) brings the lookup to 613,769 IDs. Its 610,613 entries add 4,612 new IDs, cover 20 formerly local-only IDs and fill 853 display names. All 548 alternate names are preserved.

The 20 newly covered project IDs include 15 Wyman parts, four appearance kits and one reconstructed category. Treat the 624 collectible placement GUIDs as location labels. They do not prove a pickup, map removal or a magazine read. No card associations or editor writes changed.

[Import changes](../../generated/hashmap-673cae63fb06-additions.tsv)

## 23 December 2026 · third import

Skiller’s third 23 December snapshot (0b4304954f34) contains 618,841 IDs. It adds 8,228 IDs, bringing the shared lookup to 621,997. All 548 alternate names are preserved.

The import adds 7,027 candidate IDs, 988 model IDs, 163 reconstructed model IDs and 50 bagged item GUIDs. Four of the 50 occur in the v1.0.2 reference save. None of the additions match the 466 recorded card GUIDs or their prop IDs. No editor writes changed.

[Import changes](../../generated/hashmap-0b4304954f34-additions.tsv)

## 24 December 2026 import

Skiller's 24 December hashmap contains 619,014 IDs. It adds 168 new IDs, covers five existing wardrobe IDs and adds 49 task display names. Ten additional local catalogue references bring the combined lookup to 622,175 IDs. All 548 alternate names are preserved.

The v1.0.3 reference save contains all 112 artwork IDs, all 30 card pickup IDs and both card placements. The 30 pickups and Gerry Northgate match the card catalogue. The other placement matches the isolated Gold suppression record in the Genesis tests. The Chastity and Bryson Powers scenario IDs are absent and do not replace the fixed pickup IDs. The nine opaque item candidates remain unverified. No save writes changed.

[Import changes](../../generated/hashmap-81a50840bc2c-additions.tsv)
