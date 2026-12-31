# records

## Projekt

Modulare SKOS-Taxonomie für die Dokumentenablage von Privathaushalten und Selbstständigen in
Deutschland, mit einem generierten Viewer auf GitHub Pages. Unabhängig von einem bestimmten
Dokumentenmanagementsystem. Entscheidungen mit Begründung: `docs/decisions.md`; offene Fragen
und geplante Arbeit sind GitHub-Issues, nicht Markdown-Listen.

## Struktur

- `vocab/*.ttl`: die Vokabulare, Turtle, maßgebliche Quelle. Eine Datei je `skos:ConceptScheme`
  oder `owl:Ontology`; Dateiname = letztes Segment der IRI (`vocab/<slug>.ttl`), weil die
  w3id-Weiterleitung Turtle allgemein dorthin führt (E30). `ontology.ttl` ist die Ontologie der
  zweiten Schicht, `alignment.ttl` die Verknüpfung zu RiC-O, PROV-O und DCTERMS; `ontology`,
  `alignment` und `vocab` sind als Schema-Slug gesperrt.
- `vocab/module.ttl`: die Module als Wertebereich von `ont:module` (E35); `module` ist als Schema-Slug
  belegt. Jede Gegenstands-, Verhältnis-, Termin- und Vorgangsart trägt genau ein Modul, das erste, das sie braucht.
- `vocab/actor-category.ttl` und `vocab/actor-trait.ttl`: Akteurskategorien (mit `skos:closeMatch` auf
  höchstens eine Wikidata-Klasse, E28) und Akteursmerkmale (E36); Konzepte tragen als zweiten Typ
  `ont:ActorCategory` bzw. `ont:ActivityTrait` / `ont:EntrepreneurTrait` (das Schema `actor-trait` hält zwei Klassen, E36). Die Merkmale setzt eine
  `ont:TraitAssignment` mit „gilt ab“ und „gilt bis“, nie das Konzept selbst.
- `tools/build.py`: prüft die Vokabulare und die Beispiele und erzeugt `_site/` (Viewer,
  `data.json`, eine Seite je Konzept unter seinem IRI-Pfad, `ontology/` mit Ankern je Klasse und
  Eigenschaft, Kopie der Turtle-Dateien).
- `docs/entwurf/beispiele/*.ttl`: erfundene Instanzdaten zum Durchspielen der Ontologie (nie unter
  `vocab/`, E10); `tools/build.py` prüft sie zusammen mit den Vokabularen.
- `site/`: statischer Viewer (HTML, CSS, JavaScript ohne Abhängigkeiten).
- `.github/workflows/pages.yml`: prüft jeden Push und Pull Request, veröffentlicht `main` per
  GitHub Actions auf Pages (kein `gh-pages`-Branch).

## Modellierungsregeln

- **Facetten statt eines Baums.** Ein Modulbaum gliedert nur nach Lebensbereich bzw. Funktion.
  Dokumenttyp, Gegenpartei, Steuerbezug und Status sind eigene Facetten, keine Äste.
- **Module:** Privathaushalt (für jeden nutzbar), Geschäft-Kern (jede Geschäftstätigkeit),
  Erweiterungen je Rechtsform, gemeinsame Facetten. Kein Modul setzt eine Selbstständigkeit voraus,
  der Privathaushalt keine Ehe.
- **Akteure** (Personen, Haushalte, Unternehmen) sind keine Konzepte der Taxonomie.
  Merkmale hängen dort, wo das Recht sie festmacht (E36): Kleinunternehmer und Regelbesteuerung am Rechtsträger,
  Gewerbe und freiberuflich am Verhältnis „Selbstständige Tätigkeit“. Das Vokabular hält nur fest, welcher
  Status ab wann gilt; Pflichten und Termine leitet es nicht daraus ab.
- **Klassifikation statt Aufstellung (E39):** records beschreibt, was ein Record ist (Stamm, Bereich, Ding,
  Verhältnis, Vorgang, Facetten), nicht wo er liegt. Ordner, Pfad, Ordnernamen, Belegstapel und
  Zeitordner gehören in die Platzierungsregeln (`plcm:`), nicht hierher. Der Bereich (`ont:area`) folgt
  aus der Art des Dings, nie aus Eigentum oder Verwendung (E24). Ein Record je Exemplar in der
  Wirklichkeit; jeder weitere Fundort ist ein Verweis (`ont:refersTo`).
- **Record (E42):** Es gilt die Beschreibung von `rico:Record` (RiC-O 1.1), auf Deutsch heißt es ebenfalls „Record“,
  nicht „Beleg“. Zusammensetzungen mit eigener Bedeutung (Buchungsbeleg, Zahlungsbeleg;
  [Annahme] ebenso Kaufbeleg und Belegdatum) bleiben.
- **Zweite Schicht:** `vocab/ontology.ttl` hält nur Klassen und Eigenschaften, nie Instanzen.
  Arten (Gegenstands-, Verhältnis-, Termin-, Vorgangsarten, Aufbewahrungskategorien) sind
  SKOS-Konzepte mit einer Klasse der Ontologie als zweitem Typ, in einem Schema je Artklasse
  (`item-kind`, `relationship-kind`, `proceeding-kind`, `term-kind`; E31); ihre Eigenschaften
  (Bereich, Dauer, Startereignis) stehen als Eigenschaften, nicht im Text der `skos:scopeNote`.
  Dazu gehören Zugehörigkeit (`ont:appliesToRelationship`, `ont:appliesTo`) und Modul (`ont:module`) einer Art (E35).
- **Aufbewahrung** reicht bis zum Ende der Frist der Aufbewahrungskategorie des Records oder der
  Pflichten und Ansprüche, an denen er hängt, je nachdem, was später kommt; nie am Bereich (E6).
  Dokumenttyp, Verhältnis- und Leistungsart schlagen die Kategorie nur vor; sie hängt am Record und
  ist dort änderbar (E29). Jede Frist nennt Dauer und Startereignis (E25); nur „dauerhaft“ hat
  keine. Fristende heißt „darf gelöscht werden“, nie automatisches Löschen.
- Jedes Konzept: genau ein `skos:prefLabel` je `@de` und `@en`, `skos:definition` in beiden
  Sprachen, `skos:scopeNote` mit Beispielen und Abgrenzung, genau ein `skos:inScheme`. Eine
  inhaltliche Änderung ist erst vollständig, wenn beide Sprachen sie tragen.
- Jedes Schema trägt `dcterms:license <https://creativecommons.org/licenses/by/4.0/>` und `owl:versionInfo`
  (eine Version für alle Dateien, `docs/feedback.md`).
- Top-Konzepte tragen `skos:topConceptOf` und stehen in `skos:hasTopConcept` des Schemas.
- Deutsche Texte mit echten Umlauten und ß, nicht ae/oe/ue/ss.

## IRIs

- Basis `https://w3id.org/kognio/records/` (Präfix `rec:`); Schema `rec:<modul>`, Konzepte
  `rec:<modul>/<slug>`. Die Ontologie liegt unter `https://w3id.org/kognio/records/ontology#` (E7).
- Slugs englisch, klein, mit Bindestrich (`work-income`). Notationen (`P01`) sind
  Sortierschlüssel, keine Identität.
- Bis Version 1.0 (Feldversuch) dürfen Konzepte umbenannt, verschoben und gelöscht werden.
  Ab 1.0 wird ein Konzept nicht mehr umbenannt oder gelöscht, sondern mit `owl:deprecated`
  und `dcterms:isReplacedBy` stillgelegt.

## Bauen

```sh
pip install rdflib
python3 tools/build.py --check-only   # nur prüfen
python3 tools/build.py                # prüfen und _site/ erzeugen
```

Neue Prüfregeln gehören in `validate()` in `tools/build.py`, damit sie auch im Workflow greifen.
