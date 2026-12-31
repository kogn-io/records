# Entscheidungen

Ältere Einträge benutzen alte Wörter, etwa „Beleg“ für Record (es gilt E42) oder Ordner und Ablageort (es gilt E39).

## E1 Facetten statt eines einzigen Baums

Der erste Entwurf mischte Lebensbereich, Dokumenttyp, Gegenpartei, Steuerzweck und Lebenszyklus
in einer Hierarchie. Dadurch hätte ein Dokument mehrere Ablageorte (Handwerkerrechnung: Wohnen
und Steuern). Der Baum ordnet deshalb nur nach Lebensbereich bzw. Funktion (vgl. ISO 15489:
Gliederung nach Funktionen); Dokumenttyp, Gegenpartei, Steuerbezug und Status sind Facetten.

Folgen: „Behörden“ ist eine Gegenpartei, „Verträge & Abos“ ein Dokumenttyp, „Archiv“ ein Status.

Präzisiert durch E27: Die Gegenpartei ist eine Rolle am Verhältnis; als Facette am Dokument ist
sie eine abgeleitete Sicht. „Behörde“ ist eine Akteurskategorie. Präzisiert durch E6: Auch der
Status ist eine Sicht, kein gepflegter Wert.

## E2 Module: privater Kern, Geschäft als Kern plus Erweiterungen

Der private Teil muss ohne Selbstständigkeit nutzbar sein. Der Geschäftsteil wird nicht für
Freiberufler zugeschnitten, sondern als Kern für jede Geschäftstätigkeit; Rechtsformen ergänzen
ihn. Eine Person kann mehrere Tätigkeiten oder Unternehmen haben.

## E3 Akteure gehören nicht in die Taxonomie

Personen, Haushalte und Unternehmen sind Akteure. Ein Dokument wird einem oder mehreren Akteuren
zugeordnet (n:m). So sind WG, Familie, Kommune oder eine Person mit mehreren Firmen abgedeckt.

## E4 Unabhängig vom Familienstand

Die Struktur hängt nicht davon ab, ob Menschen verheiratet sind. Ehe, Lebenspartnerschaft oder
Lebensgemeinschaft sind Beziehungen zwischen Akteuren; als Thema erscheinen sie nur dort, wo sie
Dokumente erzeugen (Urkunden, Verträge, Zusammenveranlagung).

## E5 Steuerbezug als Markierung

„Steuern“ umfasst nur den Austausch mit dem Finanzamt (Erklärungen, Bescheide). Steuerlich
relevante Belege bleiben in ihrem Lebensbereich und bekommen eine Markierung, die später auf
Anlagen der Steuererklärung bzw. SKR03/04-Konten gemappt wird.

## E6 Aufbewahrung folgt Dokumenttyp und Bindungen

Ein Dokument wird aufbewahrt bis zum späteren von zwei Zeitpunkten: dem Ende der Frist seines
Dokumenttyps (z. B. 8 Jahre für Buchungsbelege seit 2025, 10 Jahre für Bücher und Abschlüsse, 6
Jahre für Geschäftsbriefe) und dem Ende der Pflichten und Ansprüche, an denen es hängt (etwa eine
Gewährleistung ab Abnahme, Eigentum am Haus). Bei mehreren Verwendungen gilt die längste Frist
(E13). Nie hängt die Aufbewahrung an einem Ordner. Auch ein Status „aktiv, abgeschlossen,
archiviert“ wird nicht gepflegt, sondern ist eine Sicht aus Ende des Verhältnisses und Fristende.
Die Laufzeit eines Dings allein reicht nicht: Eine Umsatzsteuer-Voranmeldung hinge sonst an der
unbefristeten Steuerpflicht. Das Datum ist abgeleitet (eine Sicht), kein gespeicherter Wert.

Geändert am 2026-12-17 nach der Simulation (`docs/entwurf/simulation.html`); vorher hing die
Frist nur am Dokumenttyp. Präzisiert durch E29: Die Frist hängt an der Aufbewahrungskategorie,
die der Dokumenttyp (und eine Verhältnis- oder Leistungsart) nur vorschlägt; sie wird am Beleg
gespeichert.

Präzisiert: Der zweite Zeitpunkt (Pflichten und Ansprüche) umfasst auch nicht gesetzliche Fristen,
etwa den Nachweis für Gewährleistung am Bauwerk (fünf Jahre ab Abnahme), und es gibt Belege, die
ohne Ende aufbewahrt werden (Urkunden, Zeugnisse, Rentennachweise). Grundsatz: Ein Fristende heißt
nur „darf gelöscht werden“, nie automatisches Löschen; die Entscheidung trifft ein Mensch.
Der zweite Zeitpunkt ist kein zweiter Mechanismus neben den Aufbewahrungskategorien (E29): Auch ein
Anspruch ist eine Kategorie. Ein Beleg trägt eine oder mehrere, das späteste Fristende gilt,
unabhängig vom Ablageort.

## E7 IRIs

Basis `https://w3id.org/kognio/records/`, je Konzeptschema ein Pfad (`private/`, `doctype/`, …),
Konzepte unter `records/<schema>/<slug>`. Die Ontologie der zweiten Schicht (E9) liegt unter
`https://w3id.org/kognio/records/ontology#`. Die Slugs sind englisch und sprachneutral lesbar;
Labels gibt es auf Deutsch und Englisch. Jedes Konzept hat auf der Page eine eigene Seite unter
seinem Pfad als Ziel der w3id-Weiterleitung, die über den gemeinsamen Namensraum `kognio` läuft.

Die Basis hieß zuerst `kognio/dms/`. „DMS“ benennt aber eine Software-Gattung; „Record“ im Sinn
von ISO 15489 und RiC ist der medienunabhängige Nachweis, unabhängig davon, ob er als Dokument,
Mail oder Bild vorliegt, und passt zum Alignment mit RiC-O. Der Name des Repositorys ist davon
unabhängig.

Seit E42: Was ein Record ist, sagt die Beschreibung aus RiC-O 1.1, nicht mehr „Nachweis“; Name und IRIs bleiben.

## E8 Turtle ist die Quelle, die Page wird erzeugt

`vocab/*.ttl` ist maßgeblich. `tools/build.py` prüft die Dateien und erzeugt den Viewer; GitHub
Pages veröffentlicht per Actions aus `main`, ohne eigenen Branch. Externe Editoren werden nicht
eingebunden, sondern als Werkzeug genutzt (Intentional Arrangement SKOS steht unter einer
größenabhängigen Lizenz).

## E9 Zweite Schicht: Dinge im Leben, Dokumente als Belege

Neben der Ablage beschreibt die Taxonomie, was aus Dokumenten folgt. Dazu kommen eigenständige,
miteinander verknüpfte Vokabulare: Verhältnisarten (Vertrag, Mitgliedschaft, gesetzliches
Verhältnis), Frist- und Pflichtarten (auch wiederkehrende wie die Hauptuntersuchung),
Gegenstandsarten und Vorgangsarten. Ein Agent legt die konkreten Dinge an und hängt Dokumente als
Belege daran. Das Zielmodell wird jetzt vollständig entworfen; ein Agent darf es gestuft nutzen.
Gegenstände gehören zur ersten Stufe, weil Fristen wie Hauptuntersuchung oder Wartung an keinem
Vertrag hängen. Skizze: `docs/entwurf/skizze.html`; die Befunde des Reviews sind dort
eingearbeitet (Abschnitt 5).

## E10 Nur Arten, keine Instanzen

Die Vokabulare enthalten Arten („Kfz-Versicherung“, „Fahrzeug“), nie konkrete Dinge, Verträge,
Organisationen oder Personen (vgl. E3). Ob auf externe Verzeichnisse bekannter Organisationen
verwiesen wird, klärt #10.

## E11 Ein Ablageort je Dokument, abgeleitet vom Ding

Jedes Dokument hat genau einen physischen Ablageort; das Ding gehört in den Pfad
(Organisation / Bereich / Ding / Zeit). Ein Dokument erbt seinen Ort vom Ding oder Verhältnis, an
dem es hängt: Die Kfz-Police liegt beim Auto, die Handwerkerrechnung beim Gebäude (entscheidet #1).
Nur Dokumente ohne Ding bekommen ihren Bereich direkt. Der Bereich eines Dings folgt aus seiner
Art (E24).

Geändert am 2026-12-17: Vorher folgte der Bereich aus der Verwendung, und offen war, ob Eigentum
unter Vermögen gehört. Beides entscheidet E24.

Seit E39: records beschreibt keinen Ablageort mehr. Es bleibt, dass ein Beleg an höchstens einem Ding hängt
(`ont:attachedTo`), von dem Platzierungsregeln einen Ort ableiten dürfen.

## E12 Zeit im Ordner bedeutet Belegdatum

Belegdatum ist das Ausstellungsdatum auf dem Dokument. Fehlt es, gibt es keinen Ersatzwert; wie
ein System dann vorgeht (etwa den Nutzer fragen), ist Ablauf und nicht Teil der Taxonomie. Die
Zeitgliederung hängt von der Art ab: keine für Dauerdokumente (Vertrag, Police, Urkunde), Jahr oder
Monat (etwa Kassenbons). Sie hängt am Dokumenttyp, nicht am Bereich, weil im selben Ding
Dauerdokumente und laufende Belege liegen (Kaufvertrag und Handwerkerrechnung am Haus). Unter
einem Vorgang (E16) gibt es keinen Zeitordner; der Vorgang trägt seinen Zeitraum. Steuerliche
Zeiträume (Zahlungs- oder Leistungsdatum) ergeben sich aus Bezügen zwischen Belegen und werden als
Sicht erzeugt.

Seit E39: Für records gilt nur noch die Bestimmung des Belegdatums; die Zeitgliederung von Ordnern ist
Ausgangsmaterial für die Platzierungsregeln.

## E13 Privat und geschäftlich ist Verwendung

Ein Dokument kann mehrere steuerliche Verwendungen haben, etwa eine Handwerkerrechnung am
selbst bewohnten Haus, die anteilig betrieblich genutzt wird. Für die Aufbewahrung gilt die
längste Frist aller Verwendungen; E6 wird daraufhin überarbeitet. Buchhaltung im Einzelnen
(Anteile, Gewinnermittlungsart, Steuerzeiträume, Konten) ist ein eigenes Thema (#4).

## E14 Oberste Ablageebene ist der Rechtsträger

Der Ablagebaum teilt sich oben nach Rechtsträger, nicht nach privat und geschäftlich. Eine
Privatperson, ein Freiberufler und ein Einzelunternehmer sind dieselbe natürliche Person und
teilen sich einen Stamm. Einen eigenen Stamm bekommt jede juristische Person (GmbH, UG, AG,
eingetragener Verein) und jede rechtsfähige Personengesellschaft (GbR, OHG, KG,
Partnerschaftsgesellschaft). Der Stamm der natürlichen Personen ist der Haushalt; er ist kein
Rechtsträger, sondern bündelt die Personen, damit gemeinsame Verträge einen Ort haben.

Unter dem Stamm folgt der Bereich, abgeleitet aus der Art des Dings, darunter das Ding und
die Verhältnisse, die daran hängen: Haushalt › Mobilität › Auto › Kfz-Versicherung. So liegt
alles zu einem Ding an einer Stelle. Ein gemischt genutztes Fahrzeug liegt einmal im Baum; ob
und zu welchem Anteil es betrieblich ist, sagt die Facette Verwendung (E13). Was Freiberufler und Gewerbetreibende unterscheidet (Gewerbeanmeldung,
Buchführungspflicht), sind Pflichten, die von Merkmalen des Akteurs abhängen (E36), kein eigener
Stamm. Die Module der Taxonomie (E2) bleiben: Sie sagen, welche Arten für wen relevant sind,
nicht, wo ein Ordner liegt.

Laufende Belege regelt E17. Einem Prüfer zeigt ein Ablagesystem die betrieblichen Unterlagen
als Sicht über die Facette Verwendung, nicht über Ordner.

Seit E39: Der Stamm bleibt Merkmal eines Belegs (wer das Exemplar hält), ist aber keine Ordnerebene mehr;
ein System kann mehrere Stämme halten. Die Reihenfolge Stamm › Bereich › Ding › Verhältnis ist
Ausgangsmaterial für die Platzierungsregeln.

## E15 Ablageort, wenn ein Dokument an mehreren Dingen hängt

Ein Dokument liegt beim Verhältnis, das es begründet oder erfüllt; „betrifft“ ist nur ein
Verweis. Ein Verhältnis liegt bei dem Gegenstand, um den es geht, nicht bei seiner Sicherheit:
Das Baudarlehen liegt unter Finanzen, die Grundschuld am Haus, die Kfz-Police am Auto. Ein
Sammelbeleg (Lohnabrechnungen aller Beschäftigten) liegt bei dem einen Verhältnis, das ihn
erzeugt, und erfüllt mehrere Ansprüche.

Eine Folge begründet die Handlung, die ein Dokument erzeugt, nicht ein anderes Dokument: Eine
Arztrechnung begründet nur die Zahlungspflicht an den Arzt. Den Erstattungsanspruch begründet
erst der Erstattungsantrag, den die Person stellen oder lassen kann. Die Rechnung bleibt an
ihrem ersten Ort; der Antrag liegt bei der Krankenversicherung und verweist auf sie („Anlage
zu“). Ein Dokument wechselt seinen Ablageort nicht wegen einer späteren Handlung.

Seit E39: Die Regel bestimmt, woran ein Beleg hängt (`ont:attachedTo`), nicht mehr seinen Ablageort; jeder
weitere Bezug ist ein Verweis (`ont:refersTo`), keine Kopie.

## E16 Vorgänge für Verfahren mit Bezugszeitraum

Bescheide und Abrechnungen für einen Zeitraum hängen an einem Vorgang, der den Zeitraum trägt
(„Veranlagung 2025“, „Nebenkosten 2025“); Erklärung, Bescheid und Einspruch liegen dort
zusammen. E12 bleibt: Der Zeitordner bedeutet Belegdatum. Vorgang wird nur ein echtes
Verfahren mit Frist oder mehreren Dokumenten; ein Jahreskontoauszug oder eine
Lohnabrechnung behalten ihr Belegdatum. Unter dem Bereich gibt es höchstens drei Ebenen
(Ding, Verhältnis, Vorgang).

Seit E39: Der Vorgang bleibt; Zeitordner und Zahl der Ebenen sind Ausgangsmaterial für die
Platzierungsregeln.

## E17 Belegstapel für Einzelgeschäfte (abgelöst durch E39)

Ein Einzelgeschäft ohne Laufzeit (Tanken, Kassenbon, Reise, Verkauf an einen Einmalkunden)
bekommt keinen eigenen Ordner. Hängt es an einem Ding, liegt es dort in einem Stapel mit Jahr
oder Monat („Auto / Belege / 2026-02“, „Projekt / Belege“); sonst im Stapel des Stamms
(„Belege / 2026 / 09“). Laufende Lieferverhältnisse (ein Holzhandel, der monatlich liefert)
sind Verhältnisse mit eigenem Ordner, keine Einzelgeschäfte.

Seit E39: Ausgangsmaterial für die Platzierungsregeln. Für records bleibt, dass ein Einzelgeschäft ohne
Laufzeit kein Verhältnis ist, ein laufendes Lieferverhältnis dagegen schon.

## E18 Ein Exemplar je Rechtsträger

Betrifft ein Verhältnis zwei Stämme (Anstellungsvertrag der Geschäftsführerin, Darlehen der
Gesellschafterin an ihre GmbH), hält jeder Stamm sein eigenes Exemplar als eigenen Beleg,
verbunden durch „Exemplar von“. Das gilt auch für zwei Haushalte: Schließt ein Paar, das nicht
zusammen wohnt, einen gemeinsamen Vertrag, hält jeder Haushalt ein eigenes Exemplar. Grund ist die
Wirklichkeit: Jede Partei hat ihr eigenes Papier, beim unterschriebenen Vertrag wie beim Notar, und es gibt
so viele Belege wie Exemplare (E39). Ob ein System gleiche Dateien zusammenführt, ist Ablauf.

Geändert am 2026-12-19 (E39): Vorher war der Grund, dass jedes Dokument genau einen Ablageort hat (E11).

## E19 Die Tätigkeit einer natürlichen Person ist ein Verhältnis, die Verwendung verweist darauf

Ein Einzelunternehmen oder eine freiberufliche Tätigkeit bekommt keinen eigenen Stamm; die
Tätigkeit ist das Verhältnis der Art „Selbstständige Tätigkeit“; die Facette Verwendung nennt
sie über `ont:forActivity` („betrieblich: Keramikshop“). Kunden und Lieferanten liegen direkt
unter dem Stamm; bei zwei Tätigkeiten trennt die Facette die Gewinnermittlungen. Der Ordner der Tätigkeit enthält nur ihre Anmeldung: Die Gewerbeanmeldung liegt in der
Verhältnisart „Selbstständige Tätigkeit“ unter „Arbeit & Einkommen“, benannt nach der Tätigkeit
(„Arbeit & Einkommen / Keramikshop“); Kammer, Künstlersozialkasse und Berufsgenossenschaft liegen
daneben (E34). Die Geschäftsvorfälle liegen bei ihren Dingen, nicht in diesem Ordner.

Seit E39: Es bleibt, dass die Tätigkeit ein Verhältnis ist und die Verwendung darauf verweist; was in
welchem Ordner liegt, ist Ausgangsmaterial für die Platzierungsregeln.

## E20 Der Haushalt bleibt Stamm, Dinge kennen ihre Beteiligten

Der Haushalt bündelt die natürlichen Personen, damit gemeinsame Dinge (ein Haus je zur Hälfte)
einen Ort haben. Jedes Ding und Verhältnis nennt seine Beteiligten; so lässt sich bei Auszug
oder Trennung bestimmen, was wohin gehört. Den Umzug selbst führt ein Agent aus; das ist Ablauf.

Seit E39: Der Haushalt hält als Stamm die Exemplare gemeinsamer Dinge; „Ort“ heißt hier nicht mehr Ordner.

## E21 Verhältnisarten nach Gegenstand gegliedert, Rechtsgrund als Merkmal

Das Vokabular der Verhältnisarten gliedert nach dem Gegenstand, um den es geht (Wohnen, Mobilität,
Versicherungen, Arbeit, Geld, Kunden …), nicht nach dem Rechtsgrund. Der Rechtsgrund (Vertrag,
Mitgliedschaft, Gesetz, Verwaltungsakt, einseitige Erklärung) ist ein Merkmal jeder Verhältnisart.
Beispiel: Kfz-Versicherung und Kfz-Steuer stehen beide beim Fahrzeug, die eine mit Rechtsgrund
Vertrag, die andere mit Rechtsgrund Gesetz. Grund: Der Bereich im Ablagebaum folgt aus der Art des
Dings (E14); eine Gliederung nach Rechtsgrund würde zusammengehörige Verhältnisse trennen und einen
zweiten Baum neben den Bereichen aufmachen. Nach dem Rechtsgrund bleibt filterbar.

Eine Versicherung liegt bei dem Ding, das sie absichert. Die Berufsgenossenschaft (gesetzliche
Unfallversicherung) ist dagegen keine Police, sondern gesetzliche Sozialversicherung des
Erwerbslebens; sie liegt nach dieser Funktion wie Künstlersozialkasse und Rentenversicherung nicht
unter „Versicherungen“, ohne Beschäftigte unter „Arbeit & Einkommen“ (E34); wo sie mit Personal
liegt, klärt die Erweiterung für Personal. Der Bereich „Versicherungen“ nimmt Policen ohne eigenes
Ding auf (Haftpflicht, Rechtsschutz).

Seit E39: Die Gliederung nach Gegenstand und der Rechtsgrund als Merkmal bleiben; der Grund ist jetzt,
dass der Bereich (`ont:area`) aus der Art des Dings folgt. Wo eine Versicherung oder die
Berufsgenossenschaft im Ablagebaum liegt, regeln die Platzierungsregeln.

## E22 Gestaltungsfristen sind eine eigene Klasse, keine Pflicht

Eine Frist zum Kündigen, Widerrufen, Widersprechen oder Einspruch-Einlegen ist ein Recht mit
Ablaufdatum, keine Pflicht. Sie bekommt eine eigene Klasse neben der Leistung. Wie eine Leistung
hat sie eine Richtung (Berechtigter, Verpflichteter, A6), aber keinen Betrag und keine
Erfüllung. Grund: Eine versäumte Pflicht bleibt offen und wird gemahnt; ist eine Gestaltungsfrist
versäumt, ist das Recht verfallen, ohne dass etwas offen bleibt (der Mobilfunkvertrag läuft
weiter, der Bescheid wird bestandskräftig). Als Unterart der Pflicht würde jede Auswertung sie
fälschlich als überfällig führen. Damit ein Kalender beide Arten von Terminen in einer Liste
zeigt, bekommen Leistung und Gestaltungsfrist eine gemeinsame Oberklasse „Termin“.

## E23 Das Vokabular trägt die Regel für eigene Ordner (abgelöst durch E39)

Ob ein neues Ding einen eigenen Ordner bekommt, wo er liegt und wie er heißt, folgt aus seiner
Art, nicht aus der Einschätzung eines Agenten. Jede Art von Ding trägt dazu drei Angaben als
eigene Eigenschaften (nicht im Text der `skos:scopeNote`, damit `tools/build.py` sie prüfen
kann): ob sie einen eigenen Ordner bildet, in welchem Bereich er liegt und welches Merkmal aus
dem Dokument ihn benennt (beim Fahrzeug Marke und Modell). Eine Art ohne eigenen Ordner nennt
höchstens einen Ort für ihre Belege: den Gegenstand (die Grundschuld liegt im Ordner der
Immobilie) oder den Bereich (der Ausweis direkt unter „Identität & Personenstand“); ohne beides
gehen sie in den Belegstapel (E17). Fehlt das benennende Merkmal im Dokument, gibt es keinen
abgeleiteten Ersatznamen; wie dann nachgefragt wird, ist Ablauf.

Die Pfadregel aus E14 (Stamm / Bereich / Ding / Verhältnis / Vorgang / Zeit) ist eine
feste Zitierreihenfolge: Aus den Facetten eines Dokuments entsteht in dieser Reihenfolge genau
ein Ablageort, so wie eine Bibliothek aus Notation und Autorzeichen eine Signatur bildet.
Vorbild ist die Trennung von Inhaltserschließung (beliebig viele Facetten) und Aufstellung (ein
Platz). Weil unsere Ordner über Jahre wachsen, liegt der Aktenplan der Verwaltung noch näher als
die Bibliothek; er wird bei der Prüfung der Vorbilder (xdomea) zuerst angesehen.

Seit E39: Eigener Ordner, benennendes Merkmal und Zitierreihenfolge sind Ausgangsmaterial für die
Platzierungsregeln. Für records bleibt, dass der Bereich aus der Art folgt und als Eigenschaft der Art
steht (`ont:area`), nicht im Text der `skos:scopeNote`.

## E24 Eigentum ist kein Bereich, der Ordner zieht nicht um

Ein Ding liegt im Bereich seiner Art, gleich ob es dem Rechtsträger gehört, gemietet oder
geleast ist: Eigenheim und Mietwohnung unter „Wohnen & Immobilien“, gekauftes und geleastes Auto
unter „Mobilität“. Eigentum ist die Beziehung „gehört“, die Verwendung (selbst bewohnt,
vermietet, betrieblich) eine Facette mit Anteil und Zeitraum (E13, A3). Ändert sich die
Verwendung, bekommt die Facette einen neuen Zeitraum; der Ordner bleibt, wie es E15 für
Dokumente verlangt. „Finanzen & Vermögen“ nimmt nur Geldverhältnisse auf (Konten, Kredite,
Depots, Beteiligungen); eine Vermögensübersicht ist eine Sicht über „gehört“. Das gilt auch für
Sachwerte, die als Geldanlage gehalten werden (Anlagegold, Kunst, Sammlermünzen, Uhren): Sie
liegen unter „Besitz & Anschaffungen“, weil die Absicht der Wertanlage wie die Verwendung nicht
den Bereich bestimmt; unter „Finanzen & Vermögen“ liegt nur, was eine Forderung oder ein
Wertpapier ist (Gold-ETC, Zertifikat, Goldkonto).

Auch den Stamm (E14) bestimmt Eigentum nicht allein: Ein Gegenstand liegt im Stamm der Person,
die den Kauf-, Leasing- oder Mietvertrag über ihn geschlossen hat; gibt es keinen solchen
Vertrag, entscheidet der Eigentümer. Das geleaste Auto liegt so im Haushalt der
Leasingnehmerin, obwohl es der Leasinggesellschaft gehört.

Grund: Ein Bereich aus dem Eigentum trennt Gleiches (gekauftes und geleastes Auto) und zwingt
beim Restkauf zum Umzug; ein Bereich aus der Verwendung scheitert an gemischter Nutzung (Haus zu
85 % bewohnt, zu 15 % betrieblich) und widerspricht E19. Für eine Vermieterin ist der Ordner des
Objekts die Einheit, nach der sie die Anlage V ausfüllt. Damit der Bereichsname zu vermieteten
Objekten passt, heißt „Wohnen“ jetzt „Wohnen & Immobilien“ (Slug `housing` bleibt). Unabhängig
geprüft von einem zweiten Agenten, der dieselbe Variante gewählt hat.

Seit E39: Bereich und Stamm bleiben, wie hier begründet; „der Ordner zieht nicht um“ ist Ausgangsmaterial
für die Platzierungsregeln.

## E25 Jede Frist nennt das Ereignis, mit dem sie beginnt

Eine Aufbewahrungsfrist (E6) besteht aus einer Dauer und einem benannten Startereignis, nicht
nur aus einer Dauer ab Belegdatum. Startereignisse sind etwa Belegdatum, Ende des
Kalenderjahres, Abnahme oder Ende des Verhältnisses. Beispiel: Eine Handwerkerrechnung vom
15.06.2026 wird als Beleg zwei Jahre ab Ende des Kalenderjahres aufbewahrt (bis 31.12.2028);
die Gewährleistung aus der Abnahme am 10.07.2026 läuft fünf Jahre (bis 10.07.2031). E6 nimmt
das spätere Ende. Die Arten tragen Dauer und Startereignis; das Datum bleibt eine Sicht. Ein Startdatum, das alle
Belege eines Verhältnisses teilen (die Abnahme eines Werkvertrags), steht einmal am Verhältnis
(`ont:startDate`), nicht an jedem Beleg; mehrere Teilabnahmen an einem Vertrag bildet das Modell
noch nicht ab. Eine Frist, die je Fälligkeit einer wiederkehrenden Leistung neu läuft, beginnt mit dem
Ende ihrer Periode (Umsatzsteuer-Voranmeldung), eine Frist aus einem Bescheid mit seiner Bekanntgabe.
Vorbild ist der Auslöser der Aufbewahrung in MoReq2010 (`docs/entwurf/vorbilder.md`).

Präzisiert durch E37: Das Startereignis „Ende des Kalenderjahres, in dem das Verhältnis endet“ trägt die
Vertragsunterlage; bei einem Kaufvertrag über einen Gegenstand gilt das Ende des Eigentums als Ende.

## E26 Stichtage sind eine dritte Art von Termin

Manche Fristen verpflichten zu nichts und lassen kein Recht verfallen, sondern ändern ab einem
Datum eine Rechtsfolge: Ein am 15.03.2020 gekauftes Grundstück ist bei Verkauf ab dem
16.03.2030 steuerfrei (Haltefrist nach § 23 EStG), vorher ist der Gewinn zu versteuern.
Ähnlich sind die Wartezeit einer Versicherung und das Ende einer Probezeit. Sie werden eine
eigene Unterklasse von „Termin“ (E22), neben Leistung und Gestaltungsfrist, mit Dauer und
Startereignis wie E25. Ein Stichtag ist nie überfällig oder verfallen. Er hängt an der Art des
Gegenstands. Die Art trägt die Regelfrist; ob sie im Einzelfall entfällt oder abweicht
(Eigennutzung, zehn Jahre bei Einkünften aus der Nutzung nach § 23 Abs. 1 Satz 1 Nr. 2 EStG,
Gegenstände des täglichen Gebrauchs), vermerkt ein Mensch am Einzelfall. Verjährung gehört nicht dazu, sie ist das
Ende einer Leistung. Für die Aufbewahrung zählt ein Stichtag nicht. Verworfen: nur eine
Eigenschaft der Gegenstandsart, weil der Kalender dann eine zweite Quelle bräuchte und die
Ausnahme im Einzelfall keinen Ort hätte.

## E27 Die Gegenpartei ist eine Rolle am Verhältnis

Gegenpartei ist die Beziehung eines Verhältnisses (bzw. einer Leistung oder Frist) zu einem
Akteur, weder Klasse noch Konzept noch eigene Facette. Die Facette „Gegenpartei“ am Dokument
(E1) ist eine Sicht über das Verhältnis. Akteur ist jede Partei, eigene wie fremde, und der
Haushalt (E32), der selbst nie Partei ist; Rechtsträger (E14) ist eine Unterklasse, weil die
eigene GmbH Gegenpartei der Geschäftsführerin sein kann (E18). Konkrete Akteure bleiben Instanzdaten (E3). Der Absender eines Dokuments ist
eine eigene Angabe: Schreibt ein Makler zur Kfz-Versicherung, bleibt der Versicherer die
Gegenpartei. Verworfen: eine Facette „Gegenpartei-Art“ am Dokument, weil sie die
Verhältnisarten (E21) doppelt und nie sagt, wer die Gegenpartei ist.

## E28 Akteure können eine externe Kennung tragen

Damit ein Agent „Allianz“ und „Allianz SE“ als denselben Versicherer erkennt, definiert die
Ontologie am Akteur eine Eigenschaft für externe Kennungen, vor allem Wikidata (CC0), wahlweise
LEI. Die Werte sind Instanzdaten, Organisationen stehen nie im Repo (E3). Die Arten von
Gegenparteien (Versicherer, Krankenkasse, Kammer) bekommen einen Verweis auf die passende
Wikidata-Klasse (`skos:closeMatch` im Vokabular `actor-category`, E36); welche Art eine
Organisation ist, bestimmt das eigene Vokabular, weil Wikidata darin uneinheitlich ist. Amtliche Listen (GKV-Spitzenverband, BaFin) sind nicht offen
nachnutzbar, GLEIF kennt keine Kammern und Behörden. Recherche in #10.

Seit E40: `ont:wikidata` und `ont:lei` entfallen; eine Kennung am Akteur folgt Standards. Der Verweis der
Akteurskategorien auf Wikidata-Klassen bleibt.

## E29 Gesetzliche Fristen hängen an der Aufbewahrungskategorie

Das Gesetz bemisst die Frist nach der Funktion eines Dokuments in der Buchführung, nicht nach
seinem Typ: Eine Rechnung ist Buchungsbeleg (8 Jahre ab Ende des Kalenderjahres), die Mahnung
dazu Geschäftsbrief (6 Jahre), außer die Mahngebühr wird gebucht. Ein eigenes Vokabular
„Aufbewahrungskategorie“ (Buch, Buchungsbeleg, Geschäftsbrief, sonstige Unterlage,
Rechnung über Grundstücksleistung an Private …) trägt Dauer, Startereignis (E25) und, wenn es
eine gibt, die Rechtsgrundlage. Der Dokumenttyp schlägt eine Standardkategorie nur vor; die
Pflicht greift je nach Verwendung (E13), privat meist nicht. Die Kategorie gilt auch für nicht
gesetzliche Fristen (Nachweis für Gewährleistung am Bauwerk, fünf Jahre ab Abnahme; E6): Eine
Verhältnis- oder Leistungsart schlägt sie vor wie der Dokumenttyp die gesetzliche, und am
einzelnen Beleg ist sie änderbar. Ein Beleg kann mehrere Kategorien tragen (`ont:retentionCategory`), unabhängig vom Ablageort; das
späteste Fristende gilt. Nur eine Kategorie „dauerhaft aufbewahren“ hat weder Dauer noch
Startereignis. Das Fristende heißt nur „darf gelöscht werden“, nie automatisches Löschen. Eine Verlängerung durch eine noch offene
Steuerfestsetzung (§ 147 Abs. 3 Satz 5 AO) ist eine weitere Bindung nach E6, keine Kategorie: Ihr Ende ist das der
Festsetzungsfrist, die eine Steuererklärung bis zu drei Jahre später beginnen lässt (Anlaufhemmung, § 170 AO) und ein
Einspruch oder eine Außenprüfung hinausschiebt (Ablaufhemmung, § 171 AO). Ein Anspruch aus Gewährleistung ist dagegen
eine Kategorie, weil Dauer und Startereignis feststehen (zwei Jahre ab Abnahme oder Ablieferung, am Bauwerk fünf).
Verworfen: Frist direkt am Dokumenttyp, weil sie bei Mahnungen und Sammeltypen falsch wäre.
Recherche: `docs/entwurf/fristen.md`. Präzisiert durch E37: welche Dokumenttypen welche Kategorie
vorschlagen, die Vertragsunterlage und die Regel für private und unbekannte Verwendung.

## E30 Ontologie und Alignment liegen in `vocab/`

Die Ontologie (`…/records/ontology`) und die Alignment-Datei zu RiC-O, PROV-O und DCTERMS
(`…/records/alignment`) liegen als `vocab/ontology.ttl` und `vocab/alignment.ttl` neben den
Schemas. Regel: eine Datei je `skos:ConceptScheme` oder `owl:Ontology`, Dateiname = letztes
Segment der IRI; `tools/build.py` prüft das. So bleibt die w3id-Weiterleitung eine allgemeine
Regel, `vocab/LICENSE` gilt ohne Zusatz, und die Prüfung sieht Ontologie und Schemas in einem
Graphen. `vocab/facet-doctype.ttl` wird dafür in `doctype.ttl` umbenannt; `ontology`,
`alignment` und `vocab` sind als Schema-Slug ausgeschlossen.

## E31 Arten sind SKOS-Konzepte mit Ontologieklasse, Wertebereiche sind eigene Vokabulare

Gegenstands-, Verhältnis-, Termin- und Vorgangsarten sowie Aufbewahrungskategorien sind
SKOS-Konzepte, die als zweiten Typ genau eine Artklasse der Ontologie tragen (`ont:ItemKind`
usw.); so bleiben sie in Viewer und Hierarchie, und `tools/build.py` prüft ihre Eigenschaften
(E23, E25) und dass jede `ont:`-Eigenschaft nur an Subjekten ihrer `rdfs:domain` steht. Startereignis
(`start-event`) und Rechtsgrund (`legal-ground`, E21) sind eigene Vokabulare, weil Dauer und
Verhältnisart einen benannten Wertebereich brauchen. `ont:appliesTo` (die Gegenstandsart, an der
eine Termin- oder Verhältnisart hängt) gilt entlang `skos:broader` abwärts. Eine wiederkehrende
Leistung (Hauptuntersuchung) nennt ihren Zyklus (`ont:cycle`) und ist je Fälligkeit eine eigene
Instanz. Eine Leistungsart darf Zyklus und Frist (`ont:duration` mit Startereignis) zugleich nennen
(Umsatzsteuer-Voranmeldung: monatlich, fällig zehn Tage nach Monatsende; die Frist zählt ab dem Ende
der jeweiligen Periode) oder nur eines von beiden (einmalige Leistung: Frist; Hauptuntersuchung: nur
Zyklus); ihr Startdatum ist nur beim Startereignis `last-performance` die
Erfüllung der vorigen, das Fälligkeitsdatum bleibt abgeleitet.

Die Arten stehen in einem Schema je Artklasse, nicht je Modul: `item-kind`, `relationship-kind`,
`proceeding-kind` und `term-kind` (Leistungen, Gestaltungsfristen und Stichtage, damit ein Kalender
eine Quelle hat). Eine Art wie das Konto dient privat wie geschäftlich, und ihren Bereich nennt sie
selbst (E23). Die Beispiele in `docs/entwurf/beispiele/` enthalten nur Instanzen dieser Arten.

## E32 Der Haushalt ist eine eigene Klasse

Der Stamm der natürlichen Personen (E14) ist in der Ontologie die Klasse Haushalt
(`ont:Household`). Er ist ein Akteur (E3), aber kein Rechtsträger: Partei eines Verhältnisses
bleiben die Personen, der Haushalt hält ihre gemeinsamen Belege. Eine Person gehört über
`ont:memberOfHousehold` zu genau einem Haushalt, auch allein. Beispiel: Erika und Max, nicht verheiratet,
schließen eine Hausratversicherung; Parteien sind beide, der Haushalt hält ein Exemplar der Police, nicht
jede Person eines (E39). Jede juristische Person und jede rechtsfähige Personengesellschaft bleibt ein eigener
Stamm. Die Mitgliedschaft hat noch keinen Zeitraum; Auszug und Trennung (E20) folgen später.

Geändert am 2026-12-19 (E39): Vorher gab der Haushalt den Personen einen gemeinsamen Ort, und ein
gemeinsamer Vertrag wurde einmal im Stamm abgelegt.

## E34 Einzeltätigkeit: drei Bereiche, keiner für Räume und Belege

Das Modul Geschäft-Kern (`vocab/business.ttl`) fügt dem Ablagebaum drei Bereiche nach Funktion
hinzu: Kunden (ein Ordner je Kundenbeziehung, nicht je Akteur), Lieferanten (laufende
Lieferverhältnisse für Material und Fremdleistungen, E17) und Betriebsausstattung (Maschinen
gewerblicher Bauart; ein Hobby-Brennofen bleibt auch nach der Gewerbeanmeldung ein Gerät). Bei einer
natürlichen Person liegen sie direkt unter dem Haushalt (E14, E19). Alles Übrige der Tätigkeit liegt
in den Bereichen des Privathaushalts nach der Art des Dings: Gewerbeanmeldung, Kammer,
Künstlersozialkasse und Berufsgenossenschaft unter „Arbeit & Einkommen“, Umsatz- und Gewerbesteuer
unter „Steuern“, die Berufshaftpflicht unter „Versicherungen“, Software- und Online-Abos unter
„Kommunikation & Medien“, Geschäftskonto und Firmenwagen wie die privaten.

Es gibt keinen Bereich „Betriebsstätte“: Ein gemietetes Atelier ist eine Immobilie wie die
Wohnung und liegt unter „Wohnen & Immobilien“, samt Gewerbemietvertrag und Inhaltsversicherung
(E24). Es gibt auch keinen Bereich „Belege“: Einzelgeschäfte ohne Ding gehen privat wie
geschäftlich in denselben Stapel des Rechtsträgers (E17); welche davon betrieblich sind, sagt die
Verwendung (E13).

Grund: Ein Bereich nach der Verwendung („betrieblich“) trennt Gleiches und zwingt beim Wechsel der
Nutzung zum Umzug, wie E24 für Eigentum zeigt. Gesellschaften und Personal regelt eine spätere
Erweiterung; Akteurskategorien und -merkmale (Gewerbe, Kleinunternehmer) regelt E36.

Seit E39: Die drei Bereiche bleiben; „ein Ordner je Kundenbeziehung“ heißt für records „ein Verhältnis je
Kundenbeziehung“, der Rest ist Ausgangsmaterial für die Platzierungsregeln.

## E35 Zugehörigkeit der Vorgangsarten und Modul der Arten

Wo ein Vorgang liegt, steht als Eigenschaft an seiner Art, nicht im Text: `ont:appliesToRelationship`
nennt die Verhältnisart, unter der eine Vorgangs- oder Terminart liegt (mehrwertig), `ont:appliesTo` die
Gegenstandsart (jetzt auch für Vorgangsarten), `ont:folderNameFeature` das Merkmal, das den Vorgangsordner
benennt. Beispiel: Die Nebenkostenabrechnung liegt unter Wohnraum- und Gewerbemietverhältnis und heißt nach
dem Abrechnungsjahr; die Abgabe der Einkommensteuererklärung liegt unter dem Verhältnis Einkommensteuer.
`tools/build.py` verlangt für jede Vorgangs- und Terminart einen Platz, für jede Vorgangsart genau ein
Merkmal je Sprache und für jedes Ziel einen eigenen Ordner. Welches konkrete Verhältnis ein einzelner
Vorgang trägt, ist Instanzdatum und noch nicht modelliert (#28).

Das Modul einer Art sagt `ont:module` (Wert aus `vocab/module.ttl`: `private`, `business-core`,
`sole-activity`), genau eines je Art: das erste Modul, das sie braucht. Eine Art, die auch ein Betrieb
nutzt (Konto, Fahrzeug), bleibt im Privathaushalt. Zum Geschäft-Kern gehören, was jede Geschäftstätigkeit
trifft, auch eine spätere Gesellschaft: Gewerbesteuer, Umsatzsteuer, Kammer, Berufsgenossenschaft, Kunden,
Lieferanten, Gewerbemiete, Betriebsversicherungen. Zur Erweiterung Einzeltätigkeit gehört nur, was eine
natürliche Person in eigener Tätigkeit trifft: Gewerbeanmeldung und die Künstlersozialversicherung des
Künstlers.

Die Künstlersozialkasse ist deshalb in zwei Verhältnisarten geteilt: Die Versicherung des Künstlers
(Erweiterung Einzeltätigkeit; Einkommensmeldung zum 1. Dezember) und die Künstlersozialabgabe des Verwerters
(Geschäft-Kern; Meldung der Honorare zum 31. März) haben je einen eigenen Ordner. Ihre Fristen sind noch
keine Terminarten. Verworfen: ein Modul je Schema (E31) und eine `skos:Collection` je Modul, weil die Art
ihr Modul selbst nennen soll, wie sie ihren Bereich nennt (E23).

Seit E39: `ont:appliesToRelationship` und `ont:appliesTo` sagen, wozu eine Vorgangs- oder Terminart gehört,
nicht wo ihr Ordner liegt; `ont:folderNameFeature` entfällt, ebenso die Prüfungen auf Merkmal und eigenen
Ordner des Ziels.

## E36 Merkmale hängen dort, wo das Recht sie festmacht

Akteurskategorien (Behörde, Versicherer, Kammer …) stehen im Vokabular `actor-category` und sind
mehrwertig am Akteur (`ont:actorCategory`); Wikidata-Klassen sind nur ein Verweis (`skos:closeMatch`, E28).
Steuerrechtliche Merkmale stehen im Vokabular `actor-trait` und hängen an der Stelle, an der das Recht sie
festmacht. Beispiel: Erika führt einen Keramikshop und gibt Töpferkurse.

- Kleinunternehmer (§ 19 UStG) und Regelbesteuerung gelten für das Unternehmen der Person, und es gibt eines je
  Person (§ 2 Abs. 1 UStG): Sie hängen am Rechtsträger (`ont:EntrepreneurTrait`).
- Gewerbe (§ 15 EStG; Gewerbesteuer je Betrieb, § 2 GewStG) und freiberuflich (§ 18 Abs. 1 Nr. 1 EStG) gelten je Tätigkeit: Sie
  hängen am Verhältnis „Selbstständige Tätigkeit“ (`ont:ActivityTrait`). Die Tätigkeit ist kein neues Ding,
  sondern dieses Verhältnis, das E19 schon als Verhältnis führt; die Verwendung verweist darauf
  (`ont:forActivity`, ersetzt den Freitext `ont:activity`).

Die Zuordnung ist ein eigenes Ding (`ont:TraitAssignment`, wie die Verwendungszuordnung) mit Merkmal,
„gilt ab“ und „gilt bis“, damit ein Wechsel die Vergangenheit nicht überschreibt: Erika ist Kleinunternehmerin
bis 31.12.2026, Regelbesteuerung gilt ab 01.01.2027 (`docs/entwurf/beispiele/einzeltaetigkeit.ttl`). Ein Beleg
darf die Zuordnung begründen oder beenden (`ont:establishes`, `ont:terminates`): Die Verzichtserklärung an das Finanzamt
begründet die Regelbesteuerung (§ 19 Abs. 3 UStG). „Gilt bis“ ist der letzte Tag, an dem das Merkmal gilt. `tools/build.py` prüft, dass ein Tätigkeitsmerkmal nur an einem Verhältnis der Art
Selbstständige Tätigkeit und ein Unternehmermerkmal nur an einem Rechtsträger hängt, dass jede Zuordnung ein
Merkmal und einen Beginn hat und dass Merkmale derselben Klasse am selben Träger zeitlich nicht überlappen. Das
setzt voraus, dass sich die Merkmale einer Klasse ausschließen; kommt eines hinzu, das sich nicht ausschließt
(Ist-Versteuerung, Buchführungspflicht), braucht der Ausschluss eine eigene Eigenschaft.

Das Schema `actor-trait` hält beide Merkmalsklassen und ist damit die Ausnahme zu „ein Schema je Artklasse“
(E31): Beide Klassen teilen die Zuordnung. Das Vokabular hält nur fest, welcher Status ab wann gilt. Es leitet daraus keine Pflichten und Termine ab
(keine Umsatzsteuer-Voranmeldung als Terminart, kein „verlangt Merkmal“): Das ist Anwendungslogik. Bewusst
offen: Gesellschaften und Abfärbung (#15), Buchführungspflicht und Gewinnermittlung (#4), Steuerbefreiung
einzelner Umsätze, die Verknüpfung von Merkmal und Pflicht. Die Rechtsgrundlagen sind am Gesetzestext geprüft;
die Grenzbeträge des § 19 UStG stehen bewusst nicht im Vokabular, weil sie sich ändern.

## E37 Vertragsunterlagen, Vorschläge der Dokumenttypen und Verwendung

Der Feldversuch (Stufe 1) zeigte drei Lücken bei der Aufbewahrung (#35, #36, #38).

- **Vertragsunterlage.** Verträge, Versicherungsscheine, Vertrags-AGB und Kündigungen sind der Nachweis für
  Ansprüche aus einem Verhältnis. Die Kategorie `rc:contract-document` läuft drei Jahre ab Ende des
  Kalenderjahres, in dem das Verhältnis endet (neues Startereignis `se:relationship-end-year`); bei einem
  Kaufvertrag über einen Gegenstand gilt das Ende des Eigentums als Ende, wie bei `se:relationship-end`. Grund: Die
  regelmäßige Verjährung beträgt drei Jahre ab Schluss des Jahres, in dem der Anspruch entsteht (§ 195, § 199
  Abs. 1 BGB), und die meisten Ansprüche aus einem Vertrag entstehen bis zu seinem Ende; Ansprüche aus der
  Abwicklung (Kaution, Nachforderung aus der Nebenkostenabrechnung) können später entstehen. Beispiel: Eine Kfz-Versicherung
  endet am 31.03.2026, ihre Police darf ab 01.01.2030 gelöscht werden. Verworfen: zehn Jahre nach der
  Höchstfrist für unbekannte Ansprüche (§ 199 Abs. 4 BGB; bei Schadensersatz bis zu dreißig Jahre, Abs. 2,
  3), weil sie jeden Vertrag ein Jahrzehnt im Archiv hielte; im Einzelfall trägt der Beleg ein späteres Ende. Ein Vertrag des Betriebs ist zusätzlich
  Geschäftsbrief (sechs Jahre, § 257 HGB, § 147 AO); das spätere Ende gilt (E6).
- **Gehaltsabrechnungen** sind nicht dauerhaft und bekommen keine Kategorie. Kein Gesetz verpflichtet
  Angestellte, sie aufzubewahren (außer bei hohen Überschusseinkünften, § 147a AO). Gebraucht werden sie, bis
  die Rentenversicherung den Versicherungsverlauf geklärt hat (Kontenklärung); danach belegt der
  Versicherungsverlauf die Zeiten und ist dauerhaft. Für diesen Zeitpunkt gibt es weder Dauer noch
  Startereignis, also entscheidet ein Mensch über das Löschen. `rk:employment` schlägt nichts vor.
  Verworfen: dauerhaft, weil monatliche Abrechnungen dann ohne Nutzen für immer blieben.
- **Dokumenttypen schlagen vor** (`ont:suggestedRetentionCategory`): Rechnung und Zahlungsbeleg den
  Buchungsbeleg, Mahnung den Geschäftsbrief, Vertrag, Versicherungsschein, AGB und Kündigung die
  Vertragsunterlage und den Geschäftsbrief (der nur bei betrieblicher Verwendung gilt, siehe Verwendung), Zeugnis (neuer engerer Typ unter Bescheinigung: Abschluss, Prüfung, beurteilte Leistung)
  und Urkunde „dauerhaft“. Ein engerer Typ trägt seinen Vorschlag selbst, er
  erbt ihn nicht, weil er abweichen kann (Mahnung unter Rechnung). Die Kündigungsbestätigung trägt den Typ
  Kündigung (unter Erklärung/Meldung) als Nachweis des Zugangs; verworfen wurde, sie als Korrespondenz einzuordnen,
  weil sie dann den Vorschlag Vertragsunterlage verlöre. Typen, deren Frist von Verhältnis oder
  Inhalt abhängt (Abrechnung, Bescheid, Antrag, Korrespondenz, Erklärung/Meldung, Bescheinigung: Spendenquittung ein Jahr,
  Immatrikulationsbescheinigung kurzlebig), schlagen nichts vor.
- **Verwendung.** Der Vorschlag des Dokumenttyps gilt unabhängig von der Verwendung; die gesetzliche Pflicht
  greift nur bei betrieblicher Verwendung (E13). Ist die Verwendung bekannt privat, entfallen die Kategorien
  der Buchführung (Buchungsbeleg, Geschäftsbrief, Bücher, sonstige steuerlich bedeutsame Unterlage); ist sie
  unbekannt, bleiben sie als Vorschlag mit Hinweis. Im Zweifel bleibt ein Beleg also länger. Verworfen: bei
  unbekannter Verwendung nichts Gesetzliches vorschlagen und fragen, weil das jede Tankquittung zur Rückfrage
  machte.

## E38 Erklärungen sind ein eigener Dokumenttyp, Praxen sind Unternehmen

Der Feldversuch (Stufe 1) sortierte eine Schadenmeldung und einen Verzicht gegenüber dem Finanzamt
uneinheitlich als Korrespondenz ein (#37). Der Typ `dt:declaration` „Erklärung/Meldung“ unter Korrespondenz
fasst einseitige Erklärungen, deren Rechtsfolge mit dem Zugang eintritt, ohne dass der Empfänger entscheidet:
Schadenmeldung, Verzicht auf die Kleinunternehmerregelung (§ 19 Abs. 3 UStG), Widerruf, Einspruch gegen einen
Bescheid (er hält den Bescheid offen, auch wenn die Behörde danach entscheidet). Ein Antrag bittet um eine
Entscheidung und wirkt erst durch sie; ein Schreiben ohne Rechtsfolge (Adressänderung, Bitte um eine Kopie)
bleibt Korrespondenz. Die Kündigung ist ein engerer Typ der Erklärung; ihre Bestätigung trägt denselben Typ als
Nachweis des Zugangs (E37). Passt für ein Schreiben mit eigener Rechtsfolge nur der Auffangtyp, meldet der
Feldversuch eine Lücke statt Korrespondenz zu setzen. Verworfen: jede eigene Mitteilung als Erklärung, weil
Korrespondenz dann fast nur eingehende Post wäre. Auch Steuererklärung und Steueranmeldung sind Erklärung/Meldung:
Mit dem Zugang ist die Erklärungspflicht erfüllt (§ 149 AO), die Anmeldung steht einer Festsetzung unter Vorbehalt
gleich (§ 168 AO; bei Erstattung erst mit Zustimmung des Finanzamts), und der Bescheid entscheidet über die Steuer, nicht über die Erklärung (§ 155 AO). Verworfen:
Einkommensteuererklärung als Antrag, weil die Unterscheidung beim Ablegen niemand trifft; das gilt auch für die
freiwillige Erklärung, obwohl sie rechtlich der Antrag auf Veranlagung ist (§ 46 Abs. 2 Nr. 8 EStG).

Eine freiberufliche Praxis oder Kanzlei ist ein Unternehmen (`ac:company`), keine eigene Akteurskategorie
(#39): Die Definition („beliebiger Rechtsform, das Waren oder Leistungen anbietet“) deckt sie, nur die scopeNote
nannte sie nicht. Steuerrechtlich freiberuflich ist ein Merkmal der Tätigkeit (E36), keine Kategorie.

## E39 records beschreibt, was ein Beleg ist; die Aufstellung regeln Platzierungsregeln

records klassifiziert einen Beleg: Stamm, Bereich, Ding (Gegenstand), Verhältnis und Vorgang, dazu die
Facetten (Dokumenttyp, Verwendung, Aufbewahrungskategorie), woran er hängt (`ont:attachedTo`) und worauf er
verweist (`ont:refersTo`). Ob ein Ding einen eigenen Ordner bekommt, wie ein Ordner heißt, in welcher
Reihenfolge Ebenen einen Pfad bilden, Belegstapel und Zeitordner beschreibt records nicht mehr. Diese
Regeln werden ein eigenes Vokabular als Daten in einem eigenen öffentlichen Repository: Platzierungsregeln
(Placement Rules), Präfix `plcm:`, Pfad `https://w3id.org/kognio/placement/`. Ein System, das Belege
ablegt, berechnet aus den Merkmalen eines Belegs und den Platzierungsregeln den Ziel-Container; die Regeln
gelten auch für Ablagen, die kein Baum sind.

Folgen im Vokabular:

- `ont:hasOwnFolder` und `ont:folderNameFeature` entfallen. Ihre Werte stehen im Stand `v0.2.0` und sind
  Ausgangsmaterial für die Platzierungsregeln.
- `ont:folderArea` heißt `ont:area` „Bereich“: ein Fachmerkmal der Art (Lebensbereich bzw. Funktion), das
  Platzierungsregeln als Ebene nutzen dürfen. Er folgt weiter aus der Art des Dings, nie aus Eigentum oder
  Verwendung (E24). Die Schemata `private` und `business` bleiben; ihre Definitionen sprechen von
  Zuordnung, nicht von Ablage.
- `ont:attachedTo` heißt „hängt an“: das Ding, zu dem der Beleg gehört (E15), kein Ablageort.
  `ont:appliesTo` und `ont:appliesToRelationship` sagen, wozu eine Art gehört, nicht wo ihr Ordner liegt.
- `tools/build.py` verlangt je Gegenstandsart genau einen Bereich, je Verhältnisart genau eines von
  Gegenstandsart und Bereich und je Vorgangs- und Terminart eine Zugehörigkeit (E35); die Prüfungen auf
  eigene Ordner und benennende Merkmale entfallen.

**Stamm.** Ein Stamm ist, wer eigene Exemplare von Belegen hält: jede juristische Person und jede
rechtsfähige Personengesellschaft, für natürliche Personen ihr Haushalt (E14, E32). Der Stamm ist ein
Merkmal des Belegs, weder Ordner noch System: Ein System kann Belege mehrerer Stämme halten, etwa die des
Haushalts und die der GmbH einer Gesellschafterin. Wie der Stamm bestimmt wird, regeln weiter E14, E24 und
E32.

**Belege und Exemplare.** Es gibt so viele Belege, wie es Exemplare in der Wirklichkeit gibt: Die
Handyrechnung ist ein Beleg, auch wenn sie Mobilfunkvertrag, Gerät und Steuer betrifft. Jeder weitere
Fundort ist ein Verweis (`ont:refersTo`), keine Kopie. Ein Vertrag zwischen zwei Stämmen sind zwei Belege,
weil jede Partei ihr eigenes Papier hat (E18). Enthält ein Medium Belege für verschiedene Orte (ein
Sammel-Scan), wird es geteilt, je Beleg ein neues Objekt; das ursprüngliche Medium bleibt Herkunft. Wie weit
ein System das Teilen unterstützt, ist offen.

**Ältere Entscheidungen.** Wo E11 bis E24, E32, E34 und E35 von Ordner, Pfad, Ablageort, Belegstapel oder
Zeitordner sprechen, gilt für records nur noch ihr klassifizierender Teil; der Rest ist Ausgangsmaterial
für die Platzierungsregeln. Die betroffenen Einträge tragen dazu einen Vermerk. Der Feldversuch Stufe 2
läuft noch auf `v0.2.0` mit den Ordnerregeln (`docs/feldversuch.md`).

Grund: Die Bedeutung eines Belegs hängt nicht davon ab, in welchem System und in welcher Form (Ordnerbaum,
Mailordner, Graph) er liegt; die Aufstellung ändert sich mit dem Zielsystem, die Klassifikation nicht. Ein
eigenes Vokabular ist wie records öffentlich auflösbar, hat eine eigene Quelle und einen eigenen Takt, und
die Abhängigkeit läuft in eine Richtung: Platzierungsregeln nutzen records, nicht umgekehrt. Verworfen:
die Ordnerregeln in records behalten, weil records dann an eine Form der Aufstellung gebunden bliebe; der
Name „shelving“, weil er an Regal und Papier gebunden ist.

Seit E42: Statt „Beleg“ heißt es „Record“, und das Original wird immer ganz aufgehoben; die Regel „ein Record je
Exemplar in der Wirklichkeit“ gilt weiter.

## E40 Akteure: Kennungen nach Standards, Kategorien ziehen um, Rollen bleiben

- `ont:wikidata` und `ont:lei` entfallen. Kein Abnehmer nutzt sie, und es gibt Standards (etwa
  `schema:sameAs` für die Wikidata-Entität, `schema:leiCode`). Der Verweis der Akteurskategorien auf
  Wikidata-Klassen (`skos:closeMatch`, E28) bleibt, solange die Kategorien hier stehen.
- Merkmale (E36, `actor-trait`) und Rollen (Partei, Gegenpartei, Berechtigter, Verpflichteter, Absender)
  bleiben in records, weil sie am Verhältnis, an der Leistung oder am Beleg hängen.
- `ont:actorCategory` und das Vokabular `actor-category` ziehen in einen eigenen Teil für Akteure,
  spätestens bevor ein System produktiv Akteure schreibt oder records 1.0 wird; das vermerken der Kopf der
  Ontologie und des Vokabulars. Die Identität von Akteuren regelt jener Teil nur über Standards.
- `ont:sender` bleibt in records. Der Absender ist eine Rolle am Beleg wie die Gegenpartei (E27), keine
  Eigenschaft des Trägers: Bei einem weitergeleiteten Anhang ist der Aussteller Absender, nicht der
  Weiterleitende, und eine Mail kann Belege verschiedener Aussteller tragen. Den Absender einer Mail als
  Träger führt das System, das die Mail hält; digital-objects nimmt ihn bewusst nicht auf (dort D1).
  Verworfen: `ont:sender` an das Wissensmodell abgeben, weil dort kein Abnehmer ihn als Rolle am Beleg
  braucht.

## E41 Herkunft von Werten und Vorgang im Alignment

- records sagt nicht, wer einen Wert gesetzt hat (Vorschlag eines Agenten, Regel, von Hand). Das regelt
  digital-objects über benannte Graphen je Herkunft (dort D6, D7). Ein Dokumenttyp oder eine
  Aufbewahrungskategorie am Beleg ist in records ein Wert ohne Herkunftsangabe; records bekommt keine
  Eigenschaft wie „vorgeschlagen von“ oder „bestätigt“. `ont:suggestedRetentionCategory` bleibt der
  Vorschlag einer Art, nicht eines Systems.
- `ont:Proceeding` ist im Alignment nur noch `rico:Activity`, nicht mehr `prov:Activity`. Ein Vorgang ist ein
  Verfahren mit Bezugszeitraum (Veranlagung 2025), kein Arbeitsschritt eines Systems; als `prov:Activity`
  würde er mit den Aktivitäten verwechselt, mit denen ein System Werte erzeugt oder ändert.

## E42 Record nach RiC-O, „Beleg“ entfällt als Fachbegriff

- **Beschreibung.** `ont:Record` übernimmt die Beschreibung von `rico:Record` aus
  [RiC-O 1.1](https://www.ica.org/standards/RiC/ontology#Record) (International Council on Archives, Expert Group
  on Archival Description, CC BY 4.0): „Discrete information content formed and inscribed, at least once, by any
  method on any carrier in any persistent, recoverable form by an Agent in the course of life or work activity.“
  Die deutsche Fassung ist eine eigene Übersetzung. Sie ersetzt „Nachweis für etwas“ (E7). Nach der Erläuterung
  in RiC-O dokumentiert oder belegt ein Record immer eine Aktivität.
- **Bezeichnung.** „Beleg“ entfällt als Fachbegriff; `ont:Record` heißt auch auf Deutsch „Record“. Wörter mit
  eigener Bedeutung bleiben: Buchungsbeleg (Aufbewahrungskategorie), Zahlungsbeleg (Dokumenttyp);
  [Annahme] ebenso Kaufbeleg und Belegdatum. Wo ältere Entscheidungen „Beleg“ für `ont:Record` sagen, ist Record gemeint.
- **Records in Records.** Ein Record kann Records enthalten. Ein Newsletter kann ein Record sein und weitere
  Records enthalten.
- **Original.** Das Original wird in jedem Eingangskanal ganz aufgehoben; ein einzelner Record kann
  herausgelöst werden.
- **Unverändert:** ein Record je Exemplar in der Wirklichkeit (E18, E39).

Offen, hier nicht entschieden:

- RiC-O lässt für einen Record mehrere Instantiations zu; eine abgeleitete Instantiation gilt je nach
  Zusammenhang als Instantiation desselben oder eines neuen Records. Wie sich das zu „ein Record je Exemplar“
  verhält und wie enthaltene Records gezählt werden, ist zu klären.
- E39 teilt ein Medium mit Records für verschiedene Orte immer; hier heißt es, ein Record kann herausgelöst
  werden. Ob das Teilen in diesem Fall Pflicht bleibt, ist zu klären.
- Welche Frist (E6) für das ganz aufgehobene Original gilt, wenn seine Records verschiedene Fristen haben.

Grund: Eine veröffentlichte Beschreibung muss niemand neu erklären, und sie passt zum Alignment
(`ont:Record` ist Unterklasse von `rico:Record`, E30). „Beleg“ und „Record“ nebeneinander waren zwei Wörter für
dasselbe.

## Offene Fragen

Offene Fragen und geplante Arbeit stehen als
[Issues im Repository](https://github.com/kogn-io/records/issues).
