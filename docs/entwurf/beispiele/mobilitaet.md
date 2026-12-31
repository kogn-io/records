# Beispiel Mobilität: Fahrzeug, Kfz-Versicherung, Kfz-Steuer, Hauptuntersuchung

Abnahme für Issue #11. Die Daten in [`mobilitaet.ttl`](mobilitaet.ttl) sind erfunden;
`python3 tools/build.py` prüft die Datei zusammen mit den Vokabularen.

## Welche Arten sie nutzt

Die Arten stehen in `vocab/item-kind.ttl`, `vocab/relationship-kind.ttl` und
`vocab/term-kind.ttl`; die Datei enthält nur Instanzen.

| Art | Klasse | Eigenschaften der Art |
|---|---|---|
| Fahrzeug | Gegenstandsart | Bereich: Mobilität |
| Kfz-Versicherung | Verhältnisart | Rechtsgrund: Vertrag · gilt für Fahrzeug |
| Kfz-Steuer | Verhältnisart | Rechtsgrund: Gesetz · gilt für Fahrzeug |
| Hauptuntersuchung | Leistungsart | gilt für Fahrzeug · Zyklus: alle 2 Jahre ab der letzten Erfüllung |

Kfz-Versicherung und Kfz-Steuer stehen beide beim Fahrzeug und unterscheiden sich nur im
Rechtsgrund (E21).

## Einordnung der Dokumente

Die Einordnung folgt aus dem Ding, an dem das Dokument hängt (`ont:attachedTo`), in der Reihenfolge
Stamm › Bereich › Ding › Verhältnis (E14). Wie daraus der Ziel-Container folgt, regelt künftig das Vokabular
placement, nicht records. Der Stamm ist der Haushalt der Person, die den
Kauf-, Leasing- oder Mietvertrag geschlossen hat; das Beispiel führt keinen Kaufvertrag, deshalb
entscheidet die Eigentümerin Erika (E24). Ihr Haushalt (`ont:memberOfHousehold`, E32) umfasst
Erika Mustermann und Max Muster.

```
Haushalt Mustermann/Muster (Erika, Max)
├── Arbeit & Einkommen / Keramikshop  (Verhältnis „Selbstständige Tätigkeit“, auf das die betriebliche Verwendung verweist)
└── Mobilität                         (Bereich der Art „Fahrzeug“)
    └── Ford Fiesta                   (Marke und Modell)
        ├── Prüfbericht Hauptuntersuchung 2025-03-14      (hängt am Fahrzeug, kein Vertrag)
        ├── Kfz-Versicherung: Beispiel-Versicherung AG    (Police, Makler-Brief, Beitragsrechnung)
        └── Kfz-Steuer: AB-CD 123                          (Steuerbescheid)
```

- Der Makler-Brief hängt an der Versicherung; Absender ist der Makler, Gegenpartei bleibt der
  Versicherer (E27).
- Die Hauptuntersuchung hängt an keinem Vertrag, deshalb hängt ihr Bericht am Fahrzeug (E9, E15).

## Abgeleitete Werte (werden nicht gespeichert)

- **Nächste Hauptuntersuchung:** je Fälligkeit eine Leistung; `hu-2025` ist erfüllt, `hu-2027` offen mit Startdatum 2025-03-14 (letzte Erfüllung) + 2 Jahre = fällig 2027-03-14. Die tatsächliche Fälligkeit nach StVZO gilt bis Monatsende; das Beispiel rechnet tagesgenau [Annahme].
- **Aufbewahrung der Beitragsrechnung** (Record vom 2026-01-05): Kategorie Buchungsbeleg, 8 Jahre ab
  Ende des Kalenderjahres, also bis 2034-12-31. Weil das Fahrzeug zu 60 % betrieblich
  verwendet wird (Tätigkeit: das Verhältnis „Keramikshop“ der Art Selbstständige Tätigkeit, E36; notwendiges Betriebsvermögen), ist die Rechnung eindeutig
  Buchungsbeleg und die Frist gilt für das ganze Dokument (E13, E29); bei rein privater Verwendung
  griffe sie meist nicht. Das Fristende heißt nur „darf gelöscht werden“, nie automatisches Löschen.
- **Prüferzugriff:** Alle Dokumente, deren Gegenstand oder Verhältnis eine Verwendung „betrieblich“
  trägt (hier das Fahrzeug), bilden die Sicht für die Prüferin; die Einordnung bleibt unverändert (E14, A3, E24).
