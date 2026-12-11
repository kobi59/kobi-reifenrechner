# KOBI's Reifen- und Felgenrechner

Vergleicht zwei Rad-Reifen-Kombinationen (vorher / nachher) und zeigt das Ergebnis grafisch und als Tabelle:
Abrollumfang, Reifenumfang, Tachoabweichung, Bodenfreiheit, Reifendurchmesser, Felgenbreite,
Einpresstiefe (ET) bzw. Backspacing, Distanzscheiben, Spurweite und Lenkrollradius.

- Reifengrößen metrisch (`205/55 R16 91V`) und amerikanisch (`P225/60R16`, `LT265/75R16`, `31x10.50R15`)
- Ausgabe metrisch (mm, km/h) oder US (inch, mph)
- Oberfläche auf Deutsch, Englisch und Französisch
- Seitenansicht und Frontschnitt des ganzen Rads mit Abmessungen
- ET-Rechner: welche Distanzscheibe für gleiche Radposition nötig ist

## Herunterladen

Fertige Programme gibt es unter **Releases** (rechts auf der GitHub-Seite):

| Datei | System |
|---|---|
| `KOBI-Reifenrechner-Windows.zip` | Windows 10/11, eine einzelne `.exe`, keine Installation |
| `KOBI-Reifenrechner-Mac.zip` | macOS 10.15+, Intel und Apple Silicon |
| `KOBI-Reifenrechner-offline.html` | jeder Browser, ohne Internet |

Die Programme sind nicht mit einem kostenpflichtigen Entwicklerzertifikat signiert.
Beim ersten Start warnt das System; wie man trotzdem öffnet, steht in der `LIESMICH.txt` im ZIP.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `index.html` | der komplette Rechner (eine Datei, im Browser lauffähig) |
| `scripts/build_offline.py` | bettet die Schriften ein → `desktop/resources/index.html` |
| `desktop/` | Desktop-Hülle mit [Neutralinojs](https://neutralino.js.org): Konfiguration, Symbole, Info.plist |
| `.github/workflows/build.yml` | baut die Programme auf Windows- und macOS-Rechnern von GitHub |

## Neue Version veröffentlichen

1. Änderungen an `index.html` committen und pushen. Jeder Push baut die Programme;
   sie liegen dann unter **Actions → letzter Lauf → Artifacts**.
2. Für ein Release einen Tag setzen, z. B. `v1.2`:

```bash
git tag v1.2
```

```bash
git push origin v1.2
```

Der Workflow hängt die drei Dateien automatisch an das Release an.

## Hinweis

Alle Ergebnisse sind Näherungen ohne Gewähr. Verbindlich sind Fahrzeugpapiere (CoC),
Reifen- und Felgengutachten bzw. ABE und die Abnahme durch eine Prüfstelle.
