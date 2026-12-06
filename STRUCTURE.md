# Aufbau des Repositorys

**Deutsch** · **[Or read it in English](STRUCTURE.en.md)**

Jedes Gesetz liegt in `<Art>/<Jahr>/<Kurzname>/`, jede Bestimmung ist eine Datei darin.

| Ordner | Inhalt | Beispiel |
| --- | --- | --- |
| `bundesverfassungsgesetze/` | Bundesverfassungsgesetze (RIS-Typ BVG) | `bundesverfassungsgesetze/1930/b-vg/art-010.md`: Art. 10 B-VG |
| `bundesgesetze/` | Bundesgesetze (RIS-Typ BG), auch solche mit einzelnen Verfassungsbestimmungen | `bundesgesetze/1811/abgb/par-1295.md`: § 1295 ABGB |
| `verordnungen/` | Verordnungen (RIS-Typ V) | `verordnungen/<Jahr>/<Kurzname>/par-0001.md` |
| `kundmachungen/` | Kundmachungen (RIS-Typ K), sobald welche angefügt sind | `kundmachungen/<Jahr>/<Kurzname>/` |
| `data/` | Tabellen: `ordner.json` (Kurzname → Ordner), `fassungen.json` und `fassungen/` (jedes verwendete RIS-Dokument mit SHA-256), die Diagramme oben im README | |
| `tools/` | Build, Prüfungen und `stand_am.py` | |
| `vulnerabilities/`, `visualisations/` | mögliche Redaktionsfehler und Diagramme, wie bei global-law | |

- **Art:** der Typ, den das RIS für das Gesetz angibt. Staatsverträge und Vereinbarungen nach Art. 15a B-VG sind nicht Teil dieses Bestands.
- **Jahr:** das Jahr der Kundmachung der Stammfassung, wie es das RIS nennt (`JGS Nr. 946/1811` → `1811`, `BGBl. Nr. 461/1969` → `1969`), nicht das Jahr einer späteren Wiederverlautbarung.
- **Kurzname:** die Abkürzung des RIS in Kleinbuchstaben, Umlaute als ae/oe/ue, ß als ss (`azg`, `estg-1988`, `oesg-2012`); ohne Abkürzung der Kurztitel. Ist ein Kurzname schon vergeben, folgt die Gesetzesnummer (`fbg-10002997`). Jeder Kurzname kommt nur einmal vor; `data/ordner.json` nennt seinen Ordner.
- **Dateien:** `titel.md` (§ 0, Titel und Promulgationsklausel), `par-0009.md` (§ 9), `art-010.md` (Art. 10), `anl-1.md` (Anlage 1); Paragraphen innerhalb eines Artikels liegen in dessen Ordner (`bundesgesetze/1999/dsg/art-002/par-0024.md`).

Bis 2026-12-06 lag jedes Gesetz auf oberster Ebene unter seinem Kurznamen (`azg/`). Die Ordner wurden mit einem Commit verschoben, der jede Datei unverändert umbenennt; die Historie davor bleibt, wie sie veröffentlicht wurde. `git log --follow` und `git blame` folgen einer Datei über die Verschiebung, `tools/stand_am.py` liest beide Orte; für einen ganzen Ordner beide Pfade angeben (`git log -- bundesgesetze/1969/azg azg`).

Das Landesrecht des Burgenlands liegt in [austria-burgenland-law](https://github.com/lexifina/austria-burgenland-law).
