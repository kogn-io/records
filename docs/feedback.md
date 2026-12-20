# Feedback aus der Anwendung

Jede Anwendung der Taxonomie und Ontologie (Agent, Programm) schreibt mit, was passt und was
nicht. Daraus werden die Vokabulare besser; im Feldversuch ist das die Hauptquelle.

## Weg

1. Die Anwendung schreibt ein **lokales Protokoll** (siehe unten). Es bleibt beim Anwender.
2. Eine **Triage** (Mensch oder Agent unter Aufsicht des Menschen) bündelt gleiche Fälle,
   prüft, dass nichts Persönliches mehr drinsteht, und legt erst dann Issues an, mit der
   Vorlage „Feedback aus der Anwendung“ und dem Label `feedback`.
3. **Anwendungen legen nie selbst Issues an.** Records sind private Unterlagen, dieses Repository
   ist öffentlich; ein unbeaufsichtigter Agent könnte Persönliches veröffentlichen.

## Format des Protokolls

Eine Datei im Format JSON Lines (`feedback.jsonl`): eine Zeile, ein Eintrag, ein JSON-Objekt,
UTF-8, Zeilen mit `\n` getrennt. Die Anwendung hängt nur an und ändert nie bestehende Zeilen.

| Feld | Pflicht | Inhalt |
|---|---|---|
| `kind` | ja | Art des Eintrags, einer der Werte unten |
| `concept` | ja | IRI des betroffenen Konzepts oder der Ontologie-Klasse bzw. -Eigenschaft; `null`, wenn nichts passt |
| `version` | ja | `owl:versionInfo` der Vokabulare, mit denen gearbeitet wurde, z. B. `"0.2.0"` |
| `case` | ja | der Fall als **ein anonymer Satz**, siehe Regeln unten |
| `suggestion` | ja | was sich ändern sollte, ein Satz; `null`, wenn die Anwendung keinen Vorschlag hat |
| `other` | nein | zweites Konzept (IRI): bei `human-corrected` der ursprüngliche Vorschlag der Anwendung, bei `ambiguous` das zweite passende Konzept |
| `date` | nein | Tag des Eintrags, `YYYY-MM-DD` (nie eine Uhrzeit) |

Werte von `kind`:

| Wert | Wann | Bedeutung für die Triage |
|---|---|---|
| `human-corrected` | Die Anwendung hat ein Konzept vorgeschlagen und ein Mensch hat es geändert. | stärkstes Signal; `concept` = das gewählte Konzept, `other` = der abgelehnte Vorschlag; hat der Mensch nur die Entscheidung geändert, ob etwas ein Record ist, oder ab `0.3.0` den Stamm, ist `concept` `null` und `other` fehlt |
| `missing` | Kein passender Dokumenttyp, keine Art, kein Bereich, keine Verwendung, keine Akteurskategorie einer Organisation. | `concept` ist `null` oder das nächstliegende Konzept |
| `ambiguous` | Zwei Konzepte passen gleich gut. | `concept` und `other` sind die beiden |
| `rule-fails` | Eine Regel greift nicht: Frist ohne Startereignis, Aufbewahrungskategorie ohne Dauer; ab `0.3.0` auch Art ohne Bereich oder Zugehörigkeit; bis `0.2.0` auch Ordner nicht ableitbar oder Zeitgliederung eines Belegstapels nicht festgelegt. | `concept` = das Konzept, dessen Regel fehlt |

### Der Fall als anonymer Satz

Der Satz sagt, was für ein Ding oder Dokument es war, nie wessen.

- **Nie** Namen, Beträge, Aktenzeichen, Kunden- oder Vertragsnummern, Adressen, Kennzeichen,
  Daten mit Personenbezug (Geburtstag, Kontonummer). Im Zweifel weglassen.
- Allgemein beschreiben: „Mietvertrag für ein Atelier, vom Vermieter gekündigt“, nicht
  „Kündigung durch Müller vom 3.5.“.
- Ein Satz, höchstens etwa 200 Zeichen. Lässt sich der Fall nicht ohne Persönliches sagen,
  bleibt `case` bei der Art des Dings und der Frage („Dokument unklar, ob Rechnung oder Mahnung“).

### Beispiele

```jsonl
{"kind":"human-corrected","concept":"https://w3id.org/kognio/records/doctype/invoice","other":"https://w3id.org/kognio/records/doctype/reminder","version":"0.2.0","date":"2026-12-20","case":"Rechnung mit Hinweis auf einen offenen Vorbetrag, die Anwendung hielt sie für eine Mahnung.","suggestion":"Scope note der Mahnung gegen die Rechnung mit Vorbetrag abgrenzen."}
{"kind":"missing","concept":null,"version":"0.2.0","date":"2026-12-20","case":"Bescheid über die Befreiung vom Rundfunkbeitrag; kein Dokumenttyp passt.","suggestion":"Neuer Dokumenttyp unter Verwaltung, Beleg einer Befreiung."}
{"kind":"rule-fails","concept":"https://w3id.org/kognio/records/retention-category/warranty","version":"0.2.0","case":"Kaufbeleg für ein Gerät ohne Lieferdatum; das Startereignis der Gewährleistung ist nicht ableitbar.","suggestion":null}
```

(Die Fälle sind erfunden; die IRIs stehen im Viewer.)

## Version der Vokabulare

Jedes Schema und die Ontologie tragen `owl:versionInfo`; der Viewer zeigt sie an (Fußzeile und
unter der Definition des Schemas), die Prüfung in `tools/build.py` verlangt genau einen Wert der
Form `MAJOR.MINOR.PATCH`. Alle Dateien eines Stands tragen dieselbe Version. Bis 1.0
(Feldversuch) steigt MINOR mit jedem Stand, der Konzepte, Klassen oder Eigenschaften hinzufügt oder ändert (`0.2.0` nach
Stufe 1 des Feldversuchs, `0.3.0` ohne Ordner, E39), PATCH bei reinen Textkorrekturen. Ein Feldversuch arbeitet mit einem
getaggten Stand (`vX.Y.Z`).
