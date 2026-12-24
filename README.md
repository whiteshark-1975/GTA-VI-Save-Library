# GTA VI save knowledge

[Progression evidence and cross-table lookups](sections/README.md)

[Browse by section](sections/README.md) · [AI topic map](sections/topics.json) · [Lookup rules](AGENTS.md)

[Local engine rules](03-engine-modules.md) · [Packaged modules](sections/format/packaged-engine.tsv) · [Editor field index](sections/stats/field-index.tsv)

[Single hash and pairing file](generated/hashes-and-pairings.tsv) · [Column guide](sections/hashes/lookup.md)

The topic indexes include the editor's local rules as `.py.txt` references. Start with the relevant field guide, then check the reader and writer for that topic. Shared validation and export logic is under [Format](sections/format/README.md). These excerpts depend on the editor and its data files. They are not standalone scripts. The equipment and outfit references include pre-made outfits by XenonKing. Thanks to Skiller for hash research.

Start with one section. For example, [Guns](sections/guns/README.md) covers the menu, extra discovery records, ownership, ammo, parent weapons, slots and unlocks. [Hash lookup](sections/hashes/README.md) contains the cross-domain tables. The 191 open records refer to tracked pairing work, not every unidentified game hash.

The only real save included is [SARC0001](sample-save/SARC0001). Keep it read-only and experiment on a copy. Its SHA-256 is in manifest.json. Historical reports describe their own snapshots and may differ from this save. The editor, hotfix applications and local build tools are omitted.

Based on Save Garage by NotHGM (https://github.com/NotHGM/save-garage)

This is a modified library distribution, independent of the official application. NotHGM does not make, check or support this distribution. See [LICENSE](engine/LICENSE), [NOTICE](engine/NOTICE) and [upstream support](https://savegarage.dev/support).

## Offline checkout

Run `python restore.py` to obtain the complete lookup. Use ID and namespace together. See [change history](CHANGELOG.md) for the engine revision and [manifest](manifest.json) for file checksums. The bundled sample is a development reference. The separately released 999% save has its own checksum and documentation.

Run `python restore.py` from the repository root after cloning. It joins the large files offline and checks SHA-256 before installing each one. The manifest covers the restored workspace.
