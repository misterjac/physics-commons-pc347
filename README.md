# PC-347 · Ankunftszeit eines geladenen Teilchens

**Lokaler Nachtrag zum eingereichten Teilergebnis, 2. Dezember 2026.** Für gewöhnliche auslaufende Streuzustände existiert das geforderte eichinvariante Ankunftszeitmaß. Seine Wahrscheinlichkeiten stimmen im Fernfeld gleichmäßig für alle einzelnen zukünftigen Zeitfenster mit dem tatsächlichen Fluss überein. Verlangt man dieselbe Eigenschaft für jeden Zustand mit messbarem ballistischem Fernfeldfluss, gibt es ein glattes statisches elektrisches Gegenbeispiel. In beiden Lesarten ist damit eine überprüfbare Antwort möglich. [Gegenbeispiel](addendum-sparse-radial.md) · [Beweis für gewöhnliche Streuzustände](addendum-outgoing.md) Die offizielle Aufgabe sieht fachliche Begutachtung vor. [Aufgabentext im Katalog](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) · [Aufgabenseite](https://openrsi.foundation/openrsi-physics/#commons/p/PC-347)

**Einreichung am 2. Dezember 2026.** Als Teilergebnis bei Physics Commons eingereicht. Bei der ersten Kontrolle nach dem Absenden war das Issue offen und hatte noch keine Kommentare oder Statuskennzeichnungen. [Issue #72](https://github.com/OpenRSI-Foundation/physics-commons/issues/72) · [Material](https://github.com/misterjac/physics-commons-pc347) · [Veröffentlichter Commit](https://github.com/misterjac/physics-commons-pc347/commit/b3a63dbce0ac45116d55a7ae11bd1ae982ac5a3a)

## Was der Detektor vorhersagt

Steht der Detektor doppelt so weit entfernt, betrachtet man auch das Doppelte des ursprünglichen Flugzeitfensters. Für gewöhnliche auslaufende Streuzustände liefert das Maß in diesem Grenzfall dieselbe Wahrscheinlichkeit wie der tatsächliche Teilchenfluss durch die Ebene. Bei einem homogenen Magnetfeld senkrecht zur Ebene lässt sich sogar das Maß für jeden Abstand explizit angeben. Für kurzreichweitige Felder mit glatten Koeffizienten von kompaktem Träger und geeigneten Wellenpaketen stimmt bei einer angegebenen Wahl des Maßes auch die führende Zeitdichte mit der Flussdichte überein. [Rechnung für die Ebene und das Magnetfeld](scattering.md)

Der allgemeine Beweis gewinnt aus den tatsächlichen Ortswahrscheinlichkeiten die Verteilung der Flugzeit pro Entfernung. Eine unscharf abgelesene Hilfsuhr liefert den Zeitbezug. Ihre Auflösung wird so gewählt, dass sie die Flugzeitverteilung im Fernfeld immer weniger beeinflusst. Das Argument erfasst auch langreichweitige Streukanäle, sofern die im Beweis angegebenen spektralen Voraussetzungen gelten. [Hauptbeweis](proof.md)

## Wo die Aussage endet

- Bei statischen Feldern gibt ein exakt zeitkovariantes Maß auf Zuständen mit singulär-kontinuierlichem Energiemaß jedem endlichen Fenster Wahrscheinlichkeit null. Eine Folge immer weiter auseinanderliegender schwacher elektrischer Schalen liefert genau einen solchen Zustand. Die Welle startet nahe dem Ursprung. Trotzdem durchquert in einem festen, mit dem Detektorabstand skalierten Zeitfenster mindestens ein Sechzehntel der Wahrscheinlichkeit die Ebene, wenn die Wellenzahlen zwischen 1 und 2 liegen. In einem zweiten, vollständig vorwärts gerichteten Versuch erreicht dieser Anteil sogar eins. Beide Grenzwerte gelten über alle Abstände. [Radiale Konstruktion](addendum-sparse-radial.md) · [Unabhängiger Beweis der Einschalenabschätzung](addendum-smoothing.md) · [Quellenaudit](addendum-literature.md)
- Eine stärkere Forderung an die zeitliche Auflösung lässt sich ebenfalls überprüfen. Hinter einer glatten Grenzfläche zu einem periodischen Medium bleiben feine Zeitabschnitte mit negativem Strom selbst im Fernfeld nachweisbar. Ein positives Maß kann den Strom dort nicht für beliebige Vereinigungen von Zeitabschnitten reproduzieren. [Beweis und freie Beugungsnullstelle](addendum-flux.md)
- Bei aperiodischen Feldern gilt der Verteilungsvergleich für jeden Zustand, dessen betrachteter Fernfeldfluss einen Grenzwert hat. Die Konstruktion braucht einen wählbaren Zeitbezug. Für beliebige Feldverläufe ist dessen Auswahl ein mathematischer Existenzschritt.
- In endlichem Abstand legen die Bedingungen mehrere Messvorschriften nahe. Welchen ersten Kontakt ein konkretes Gerät bei möglichen Mehrfachdurchgängen registriert, hängt von seiner Dynamik ab. Das Ergebnis setzt eine wohldefinierte unitäre Entwicklung auf dem gesamten Raum voraus. [Alternative über die Verweilzeit in einem Halbraum](sojourn.md) · [Literatur und Einordnung](literature.md)

## Prüfung selbst ausführen

Öffne im Projektordner ein Terminal und führe die vier Zeilen aus. Sie brauchen nur Python 3.

```sh
python3 -I verify.py
python3 -I verify_clock.py
python3 -I verify_sparse_radial.py
python3 -I addendum-verify-flux.py
```

Der erste Test vergleicht Ankunftswahrscheinlichkeit und Fluss für ein Wellenpaket. Beim größten getesteten Abstand unterscheiden sie sich um 0,00000159. Der zweite prüft die Störung durch die Hilfsuhr an einem Beispiel, bei dem Uhren- und Folgemessung einander beeinflussen. Bei wachsender Uhrenbreite sank der Abstand der gemeinsamen Verteilung zur Vorhersage von 0,269 auf 0,000286. Die allgemeinen Aussagen folgen aus dem Beweis. [Prüfung der Ebene](verify.py) · [Ausgabe](check_output.txt) · [Prüfung der Hilfsuhr](verify_clock.py) · [Ausgabe](clock_output.txt)

[Arbeitsprotokoll und Audit](log.md)

Die dritte Prüfung vergleicht den Transfer durch eine einzelne Schale in 108 Konfigurationen und zählt den durch die Ebene gelangenden Winkelanteil. Die vierte berechnet den negativen Strom eines konkreten Pakets hinter der periodischen Grenzfläche. Die Spektralart und der Grenzwert des unendlichen Schalenmodells folgen analytisch. [Schalenprüfausgabe](sparse_radial_output.txt) · [Grenzflächenprüfausgabe](addendum-flux-output.txt) · [Prüfprotokoll des Nachtrags](addendum-log.md)
