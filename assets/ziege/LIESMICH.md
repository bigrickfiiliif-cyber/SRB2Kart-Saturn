# Ziege

Fahrermodell nach Zeichnung, in zwei Stilen: `neu` (rund, neues Kart) und `klassisch` (kantig, altes Kart).

| Datei | Zweck |
|---|---|
| `KZIEGE.md3`, `KZIEGE.png`, `KZIEGE_blend.png` | Spielmodell mit 19 Frames und Texturen; Jacke und Kart nehmen die Spielerfarbe an |
| `ZIEGE_*.blend`, `ZIEGE_*.glb` | Ansehen und Weiterbearbeiten, in Rot |

## Einbau

Ordner `KZIEGE` im Modellordner anlegen, die drei `KZIEGE`-Dateien **eines** Stils hineinlegen und in `mdls.dat` eintragen:

    ZIEGE KZIEGE/KZIEGE.md3 3.0 0.0

`ZIEGE` muss der Skin-Name einer geladenen Charakterdatei sein. Die gibt es fuer die Ziege noch nicht.

## Noch nicht im Spiel geprueft

- Die Bewegungen (Lenken, Driften, Treffer, Plattfahren) sind eigene, nicht die der Originalmodelle.
- Groesse und Hoehe des Zielschilds (Frame 18) sind geschaetzt.
- Das alte Kart ist nach Massen und Bildern nachgebaut, nicht die Originaldatei.

## Neu bauen

Braucht Python mit `bpy`, `numpy` und `Pillow`.

    python quellen/ziege.py  <ordner> neu
    python quellen/bemalen.py <ordner> neu
    python quellen/export.py <ordner> neu
