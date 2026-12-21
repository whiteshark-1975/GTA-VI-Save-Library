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
