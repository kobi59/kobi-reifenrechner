# KOBI's Reifen- und Felgenrechner

Zwei Rad-Reifen-Kombinationen vergleichen, **vorher und nachher**, mit Seitenansicht,
bemaßtem Frontschnitt des ganzen Rads und Vergleichstabelle in Werten und Prozent.

**[⬇ Download für Mac und Windows](https://github.com/kobi59/kobi-reifenrechner/releases/latest)** ·
**[▶ Im Browser öffnen](https://kobi59.github.io/kobi-reifenrechner/)** ·
Deutsch · English · Français

![Screenshot des Reifen- und Felgenrechners](docs/screenshot.png)

## Funktionen

- Abrollumfang, Reifenumfang, Außendurchmesser, Flankenhöhe und Umdrehungen pro km bzw. Meile
- Tachoabweichung: tatsächliche Geschwindigkeit für jeden Tachowert, mit Tabelle
- Änderung der Bodenfreiheit und der Motordrehzahl (wirksame Übersetzung)
- Felgenbreite mit Richtwert je Reifenbreite und Reifenbreite auf der gewählten Felge
- Einpresstiefe (ET) oder Backspacing, Distanzscheiben, Lage der Reifenkanten,
  Spurweite und Lenkrollradius
- ET-Rechner: welche Distanzscheibe für gleiche Radmitte oder bündige Außenkante nötig ist
- Reifengrößen aus der Liste (R13 bis R22, Transporter, US LT-Metric, US Flotation) oder frei eingegeben,
  metrisch (`205/55 R16 91V`) und amerikanisch (`P225/60R16`, `LT265/75R16`, `31x10.50R15`)
- Ausgabe metrisch (mm, km/h) oder US (inch, mph)
- Hinweise zu Toleranz, Last- und Speedindex, Freigängigkeit und Distanzscheiben
- Läuft offline, Eingaben werden gespeichert

## Installation

| System | Datei im [Release](https://github.com/kobi59/kobi-reifenrechner/releases/latest) | Hinweis |
|---|---|---|
| **Windows 10/11** | `…_x64-setup.exe` | Bei „Der Computer wurde durch Windows geschützt“: „Weitere Informationen“ > „Trotzdem ausführen“ |
| **Mac** (Apple Silicon und Intel) | `…_universal.dmg` | App in „Programme“ ziehen; erster Start mit Rechtsklick > „Öffnen“ |
| **Handy, Tablet, Linux** | – | Die [Web-Version](https://kobi59.github.io/kobi-reifenrechner/) im Browser nutzen |

Die Warnungen beim ersten Start erscheinen, weil das Programm nicht bei Apple
bzw. Microsoft signiert ist.

## So wird gerechnet

    Flankenhöhe        = Reifenbreite × Querschnitt ÷ 100
    Außendurchmesser   = Felgendurchmesser × 25,4 + 2 × Flankenhöhe
    Reifenumfang       = π × Außendurchmesser
    Abrollumfang       ≈ Reifenumfang × 0,97   (Einfederung unter Last)
    Tatsächlich        = Tachowert × Abrollumfang neu ÷ Abrollumfang alt
    Bodenfreiheit      = (Außendurchmesser neu − alt) ÷ 2
    Wirksame ET        = ET der Felge − Distanzscheibe
    Spurweite          = 2 × (ET alt − ET neu, jeweils wirksam)
    Backspacing        = (Felgenbreite + 1 Zoll) ÷ 2 + ET

Empfohlene Felgenbreiten und die Toleranz −2 % / +1,5 % sind Richtwerte. Verbindlich sind
Fahrzeugpapiere (CoC), Reifen- und Felgengutachten bzw. ABE und die Abnahme durch eine Prüfstelle.

## English

Tire and rim calculator comparing two wheel and tire setups (before / after): rolling
circumference, speedometer error, ground clearance, offset (ET) or backspacing, wheel spacers
and track width, with a side view, a dimensioned front section and a comparison table.
Metric and US tire sizes. Download the [latest release](https://github.com/kobi59/kobi-reifenrechner/releases/latest) for Windows or
Mac, or use the [web version](https://kobi59.github.io/kobi-reifenrechner/). The language can be switched inside the app.

## Français

Calculateur de pneus et jantes comparant deux montages (avant / après) : circonférence de
roulement, écart du compteur, garde au sol, déport (ET) ou backspacing, cales et voie, avec vue
latérale, coupe cotée de la roue et tableau comparatif. Tailles métriques et américaines.
Télécharger la [dernière version](https://github.com/kobi59/kobi-reifenrechner/releases/latest) pour Windows ou Mac, ou utiliser la
[version web](https://kobi59.github.io/kobi-reifenrechner/). La langue se change dans l’application.

## Selbst bauen und Mitmachen

Anleitung zum Bauen der Programme: [docs/BUILD.md](docs/BUILD.md).
Neue Versionen entstehen über „Actions“ > „Release bauen“.

Lizenz: [MIT](LICENSE) © 2026 KOBI
