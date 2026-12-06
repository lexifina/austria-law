# How this repository is laid out

**[Deutsch](STRUCTURE.md)** · **English**

Each act is in `<kind>/<year>/<short name>/`, and each provision is a file in it.

| Folder | What it holds | Example |
| --- | --- | --- |
| `bundesverfassungsgesetze/` | federal constitutional laws (RIS type BVG) | `bundesverfassungsgesetze/1930/b-vg/art-010.md`: Art. 10 B-VG |
| `bundesgesetze/` | federal acts (RIS type BG), including those with single constitutional provisions | `bundesgesetze/1811/abgb/par-1295.md`: § 1295 ABGB |
| `verordnungen/` | ordinances (RIS type V) | `verordnungen/<year>/<short name>/par-0001.md` |
| `kundmachungen/` | announcements (RIS type K), once any are appended | `kundmachungen/<year>/<short name>/` |
| `data/` | tables: `ordner.json` (short name → folder), `fassungen.json` and `fassungen/` (every RIS document used, with its SHA-256), the charts at the top of the README | |
| `tools/` | the build, the checks and `stand_am.py` | |
| `vulnerabilities/`, `visualisations/` | possible drafting mistakes and charts, as in global-law | |

- **Kind:** the type the RIS gives the act. Treaties and Art. 15a B-VG agreements are not part of this record.
- **Year:** the year of the original publication as the RIS names it (`JGS Nr. 946/1811` → `1811`, `BGBl. Nr. 461/1969` → `1969`), not the year of a later republication.
- **Short name:** the RIS abbreviation in lower case, umlauts as ae/oe/ue, ß as ss (`azg`, `estg-1988`, `oesg-2012`); the short title where there is no abbreviation. Where a short name is already taken, the Gesetzesnummer follows (`fbg-10002997`). Each short name occurs once; `data/ordner.json` gives its folder.
- **Files:** `titel.md` (§ 0, title and enacting clause), `par-0009.md` (§ 9), `art-010.md` (Art. 10), `anl-1.md` (Annex 1); sections inside an article sit in its folder (`bundesgesetze/1999/dsg/art-002/par-0024.md`).

Until 2026-12-06 each act was at the top level under its short name (`azg/`). The folders were moved by one commit that renames every file unchanged; the history before it stays as published. `git log --follow` and `git blame` follow a file across the move, and `tools/stand_am.py` reads both places; for a whole folder, give both paths (`git log -- bundesgesetze/1969/azg azg`).

Burgenland's provincial law is in [austria-burgenland-law](https://github.com/lexifina/austria-burgenland-law).
