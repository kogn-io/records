# DMS-Taxonomie

Modulare SKOS-Taxonomie für die Dokumentenablage von Privathaushalten und Selbstständigen in
Deutschland. Die Taxonomie ist zweisprachig (Deutsch, Englisch) und unabhängig von einem
bestimmten Dokumentenmanagementsystem.

**Viewer:** https://kogn-io.github.io/records/
**Basis-IRI:** `https://w3id.org/kognio/records/` (leitet auf den Viewer; die IRIs der Vokabulare, Konzepte
und der Ontologie liefern Programmen mit `Accept: text/turtle` die Turtle-Datei)

> Status: Entwurf im Feldversuch. Bis Version 1.0 können sich IRIs, Notationen und Struktur
> ohne Übergang ändern; erst ab 1.0 werden Konzepte nur noch stillgelegt, nicht entfernt.

## Aufbau

Die Records werden nicht in einem einzigen Baum gegliedert, sondern über **Facetten**. Der Bereich
ordnet nur nach Lebensbereich bzw. Funktion; alles andere ist eine eigene Achse. records beschreibt,
was ein Record ist, nicht wo er liegt: Ordner und Pfade regeln eigene Platzierungsregeln (E39).
Was ein digitales Objekt, ein System und ein Container ist, erklärt
[digital-objects](https://github.com/kogn-io/digital-objects).

| Facette | Frage | Datei |
|---|---|---|
| Bereich / Funktion | Worum geht es? | `vocab/private.ttl`, `vocab/business.ttl` (später weitere Module) |
| Dokumenttyp | Was für ein Dokument ist es? | `vocab/doctype.ttl` |
| Gegenpartei | Mit wem besteht das Verhältnis? | Rolle am Verhältnis, Akteure sind Instanzdaten (E27) |
| Steuerbezug | Für welche Anlage bzw. welches Konto relevant? | geplant |
| Verwendung | Privat, betrieblich, Vermietung, mit Anteil? | `vocab/usage.ttl` (E13, E19) |
| Aufbewahrung | Welche Frist gilt, ab welchem Ereignis? Dokumenttyp, Verhältnis- oder Leistungsart schlagen eine Kategorie vor (E37) | `vocab/retention-category.ttl` (E6, E25, E29), Startereignisse in `vocab/start-event.ttl` |
| Status | Aktiv, abgeschlossen? | Sicht aus Ende des Verhältnisses und Fristende, nicht gepflegt (E6) |

Wem ein Dokument gehört (Person, Haushalt, Unternehmen), ist keine Kategorie der Taxonomie. Jeder
Record hat einen Stamm, der sein Exemplar hält (E14, E32, E39): Privatperson, Freiberufler und
Einzelunternehmer teilen den Stamm Haushalt, jede juristische Person und jede rechtsfähige
Personengesellschaft hat einen eigenen; ein System kann mehrere Stämme halten. Privat oder
geschäftlich ist kein Bereich, sondern die Facette Verwendung.

## Module

| Modul | Inhalt | Stand |
|---|---|---|
| Privathaushalt | Lebensbereiche, nutzbar für jeden Haushalt | Bereiche und Arten im Entwurf |
| Geschäft-Kern | Funktionen jeder Geschäftstätigkeit: Kunden, Lieferanten, Betriebsausstattung (E34) | Bereiche im Entwurf; Arten für jede Geschäftstätigkeit (Kunden, Lieferanten, Umsatzsteuer, Künstlersozialabgabe …) im Entwurf |
| Erweiterung Einzeltätigkeit | Freiberufler und Einzelunternehmer (EÜR, §19 UStG) | Arten im Entwurf (Gewerbeanmeldung, Künstlersozialversicherung); Akteursmerkmale im Entwurf (E36) |
| Erweiterung Gesellschaft | GmbH, Personengesellschaften | mitgedacht, später |
| Gemeinsame Facetten | Dokumenttyp, Verwendung, Aufbewahrungskategorie, Steuerbezug | Dokumenttyp, Verwendung, Aufbewahrungskategorie im Entwurf |

Die Module sagen, welche Arten für wen relevant sind. Die Arten
selbst stehen in je einem Vokabular je Artklasse (E31): `vocab/item-kind.ttl` (Gegenstände),
`vocab/relationship-kind.ttl` (Verhältnisse), `vocab/proceeding-kind.ttl` (Vorgänge) und
`vocab/term-kind.ttl` (Leistungen und Stichtage). Jede Gegenstands-, Verhältnis-, Termin- und Vorgangsart nennt ihr Modul selbst (`ont:module`, Wert aus
`vocab/module.ttl`, E35); Vorgangs- und Terminarten nennen die Verhältnis- oder Gegenstandsart, zu der sie gehören.

## Zielmodell (Entwurf)

Über den Facetten entsteht eine zweite Schicht: die Dinge im Leben (Gegenstände, Verhältnisse,
Pflichten und Ansprüche, Gestaltungsfristen, Vorgänge), an denen Records hängen.
Ein Record hängt an höchstens einem Ding (`ont:attachedTo`), alles Weitere ist Verweis (E15). Der Bereich
folgt aus der Art des Dings, nicht aus Eigentum oder Verwendung; ein vermietetes Haus bleibt in
„Wohnen & Immobilien“ (E24). Den Ziel-Container berechnet ein System daraus und aus den Platzierungsregeln (E39). Aufbewahrungsfristen nennen Dauer und Startereignis (E6,
E25). Die Taxonomie liefert dafür nur die Arten; die Dinge selbst legt ein Ablagesystem an.

- Skizze (Stand vor 0.3.0, mit Ordnerpfaden): [`docs/entwurf/skizze.html`](docs/entwurf/skizze.html)
- Test an drei erfundenen Beispielfiguren (Stand vor 0.3.0, mit Ordnerpfaden): [`docs/entwurf/simulation.html`](docs/entwurf/simulation.html)
- Beide Seiten erzeugt `docs/entwurf/build.sh` (benötigt Graphviz).
- Geprüfte Vorbilder (xdomea, MoReq2010, RiC-O, PROV-O, DCTERMS, schema.org, E-Rechnung): [`docs/entwurf/vorbilder.md`](docs/entwurf/vorbilder.md)

Als Turtle umgesetzt (Entwurf):

- [`vocab/ontology.ttl`](vocab/ontology.ttl): Klassen und Eigenschaften (Rechtsträger, Haushalt,
  Akteur, Gegenstand, Verhältnis, Termin mit Leistung, Gestaltungsfrist und Stichtag, Vorgang, Record);
  HTML-Darstellung mit Ankern unter `ontology/` im Viewer.
- [`vocab/alignment.ttl`](vocab/alignment.ttl): Verknüpfung zu RiC-O, PROV-O und DCTERMS.
- Vokabulare `usage`, `start-event`, `legal-ground`, `retention-category`, `module`, `actor-category`
  (Kategorien von Organisationen mit Wikidata-Verweis) und `actor-trait` (Gewerbe, freiberuflich,
  Kleinunternehmer, Regelbesteuerung; E36).
- Artvokabulare `item-kind`, `relationship-kind`, `proceeding-kind`, `term-kind` für den
  Feldversuch; Fälle, die das Modell noch nicht abbildet:
  [`docs/entwurf/offene-faelle.md`](docs/entwurf/offene-faelle.md).
- Durchgespielt an erfundenen Daten: [`docs/entwurf/beispiele/`](docs/entwurf/beispiele/)
  (Mobilität mit Einordnung der Dokumente, Haltefrist nach § 23 EStG, Einzeltätigkeit mit Merkmalen). Verhältnis, Leistung,
  Gestaltungsfrist und Gegenstand sind Eigenbau.

## Entscheidungen und offene Fragen

Entscheidungen mit Begründung: [`docs/decisions.md`](docs/decisions.md). Offene Fragen und
geplante Arbeit stehen als [Issues](https://github.com/kogn-io/records/issues).

## Feedback aus der Anwendung

Wer die Vokabulare anwendet (Agent, Programm), schreibt ein lokales Protokoll im Format JSON Lines:
Art (`human-corrected`, `missing`, `ambiguous`, `rule-fails`), betroffenes Konzept, Version der
Vokabulare und der Fall als anonymer Satz. Format und Beispiele: [`docs/feedback.md`](docs/feedback.md).
Anwendungen legen nie selbst Issues an, weil dieses Repository öffentlich ist und Records
private Unterlagen sind: Eine Triage bündelt gleiche Fälle, entfernt Persönliches und legt dann
Issues mit der Vorlage „Feedback aus der Anwendung“ an. Jedes Schema und die Ontologie tragen ihre
Version als `owl:versionInfo` (im Viewer sichtbar).

## Feldversuch

Ab `0.3.0`: zwei kopierfertige Prompts, einer lässt einen Agenten Unterlagen erfinden, der andere ordnet
sie gegen die Vokabulare ein (ohne Ordner) und schreibt dabei das Feedback-Protokoll, dazu eine
Anleitung für den Menschen und ein Durchspiel: [`docs/feldversuch-einordnung.md`](docs/feldversuch-einordnung.md).
Der Prompt für echte Unterlagen mit Ordnerregeln gilt nur für `v0.2.0`:
[`docs/feldversuch.md`](docs/feldversuch.md). Unterlagen und Protokolle bleiben beim Anwender.

## Bauen und prüfen

```sh
pip install rdflib
python3 tools/build.py              # prüft die Vokabulare und erzeugt _site/
python3 tools/build.py --check-only # nur prüfen
```

Der Workflow `.github/workflows/pages.yml` prüft jeden Push und Pull Request und
veröffentlicht `main` auf GitHub Pages.

## Bearbeiten

Die Turtle-Dateien in `vocab/` sind die maßgebliche Fassung. Externe Editoren wie
[Intentional Arrangement SKOS](https://github.com/jesstalisman-ia/intentional-arrangement-skos)
eignen sich zum Prüfen, Visualisieren und für Crosswalks; das Ergebnis wird als Turtle
zurückgeschrieben.

## Lizenz

- Vokabulare in `vocab/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
  (`vocab/LICENSE`); jedes Schema nennt das als `dcterms:license`. Die Beschreibung von `ont:Record`
  stammt aus [RiC-O 1.1](https://www.ica.org/standards/RiC/ontology) (Copyright 2019-, International Council on
  Archives (ICA), Expert Group on Archival Description, CC BY 4.0), deutsch in eigener Übersetzung (E42).
- Code in `tools/` und `site/`: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
  (`LICENSE`).
