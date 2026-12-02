# PC-347 · Ankunftszeit eines geladenen Teilchens

**Lokal gelöst für das übliche Fernfeld der Streutheorie, Stand 2. Dezember 2026.** Der Beweis konstruiert ein positives Wahrscheinlichkeitsmaß für die Ankunft an einer Ebene. Zwei Eichungen desselben elektromagnetischen Feldes liefern dieselben Wahrscheinlichkeiten. Bei verschwindenden Feldern erhält man exakt die freie Aharonov–Bohm–Kijowski-Verteilung. Die offizielle Aufgabe sieht fachliche Begutachtung vor. [Aufgabentext im Katalog](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) · [Aufgabenseite](https://openrsi.foundation/openrsi-physics/#commons/p/PC-347)

## Was der Detektor vorhersagt

Steht der Detektor doppelt so weit entfernt, betrachtet man auch das Doppelte des ursprünglichen Flugzeitfensters. Für gewöhnliche auslaufende Streuzustände liefert das Maß in diesem Grenzfall dieselbe Wahrscheinlichkeit wie der tatsächliche Teilchenfluss durch die Ebene. Bei einem homogenen Magnetfeld senkrecht zur Ebene lässt sich sogar das Maß für jeden Abstand explizit angeben. Für kurzreichweitige Felder mit glatten Koeffizienten von kompaktem Träger und geeigneten Wellenpaketen stimmt bei einer angegebenen Wahl des Maßes auch die führende Zeitdichte mit der Flussdichte überein. [Rechnung für die Ebene und das Magnetfeld](scattering.md)

Der allgemeine Beweis gewinnt aus den tatsächlichen Ortswahrscheinlichkeiten die Verteilung der Flugzeit pro Entfernung. Eine unscharf abgelesene Hilfsuhr liefert den Zeitbezug. Ihre Auflösung wird so gewählt, dass sie die Flugzeitverteilung im Fernfeld immer weniger beeinflusst. Das Argument erfasst auch langreichweitige Streukanäle, sofern die im Beweis angegebenen spektralen Voraussetzungen gelten. [Hauptbeweis](proof.md)

## Wo die Aussage endet

- Bei statischen oder periodischen Feldern zwingt die Zeitverschiebungssymmetrie jeden solchen Detektor, auf bestimmten Zuständen das Ergebnis „keine endliche Ankunft“ auszugeben. Für gewöhnliche gebundene Zustände verschwindet auch der tatsächliche Fernfeldfluss. Für exotische Systeme mit **singulär-kontinuierlichem Spektrum** gibt der Beweis ein notwendiges und hinreichendes Kriterium. Ob jedes glatte Feld dieses Kriterium erfüllt, bleibt offen.
- Bei aperiodischen Feldern gilt der Verteilungsvergleich für jeden Zustand, dessen betrachteter Fernfeldfluss einen Grenzwert hat. Die Konstruktion braucht einen wählbaren Zeitbezug. Für beliebige Feldverläufe ist dessen Auswahl ein mathematischer Existenzschritt.
- In endlichem Abstand legen die Bedingungen mehrere Messvorschriften nahe. Welchen ersten Kontakt ein konkretes Gerät bei möglichen Mehrfachdurchgängen registriert, hängt von seiner Dynamik ab. Das Ergebnis setzt eine wohldefinierte unitäre Entwicklung auf dem gesamten Raum voraus. [Alternative über die Verweilzeit in einem Halbraum](sojourn.md) · [Literatur und Einordnung](literature.md)

## Prüfung selbst ausführen

Öffne im Ordner dieses Repositorys ein Terminal und führe diese zwei Zeilen aus. Beide Programme brauchen nur Python 3 und geben am Ende jeweils `PASS` aus.

```sh
python3 -I verify.py
python3 -I verify_clock.py
```

Der erste Test vergleicht Ankunftswahrscheinlichkeit und Fluss für ein Wellenpaket. Beim größten getesteten Abstand unterscheiden sie sich um 0,00000159. Der zweite prüft die Störung durch die Hilfsuhr an einem Beispiel, bei dem Uhren- und Folgemessung einander beeinflussen. Bei wachsender Uhrenbreite sank der Abstand der gemeinsamen Verteilung zur Vorhersage von 0,269 auf 0,000286. Die allgemeinen Aussagen folgen aus dem Beweis. [Prüfung der Ebene](verify.py) · [Ausgabe](check_output.txt) · [Prüfung der Hilfsuhr](verify_clock.py) · [Ausgabe](clock_output.txt)

[Arbeitsprotokoll und Audit](log.md)
