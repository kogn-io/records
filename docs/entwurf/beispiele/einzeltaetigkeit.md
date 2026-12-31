# Beispiel Einzeltätigkeit: Keramikshop, Töpferkurse, Umsatzsteuerstatus

Abnahme für Issue #22. Die Daten in [`einzeltaetigkeit.ttl`](einzeltaetigkeit.ttl) sind erfunden;
`python3 tools/build.py` prüft die Datei zusammen mit den Vokabularen.

## Die Geschichte

Erika eröffnet am 02.05.2024 einen Keramikshop (Gewerbe) und gibt ab 01.09.2025 Töpferkurse
(freiberuflich). Sie ist Kleinunternehmerin bis 31.12.2026; ab 01.01.2027 gilt die Regelbesteuerung.

## Wo welches Merkmal hängt (E36)

| Merkmal | Hängt an | Grund |
|---|---|---|
| Kleinunternehmer, Regelbesteuerung | Erika (Rechtsträger) | ein Unternehmen je Person, § 2 Abs. 1 UStG; § 19 UStG |
| Gewerbe | Verhältnis „Keramikshop“ | Einkünfte aus Gewerbebetrieb, § 15 EStG; Gewerbesteuer je Betrieb, § 2 GewStG |
| freiberuflich | Verhältnis „Töpferkurse“ | Einkünfte aus freiberuflicher Tätigkeit, § 18 Abs. 1 Nr. 1 EStG |

Die Tätigkeiten sind Verhältnisse der Art Selbstständige Tätigkeit, keine neuen Dinge. Der Wechsel
zur Regelbesteuerung ist eine zweite Zuordnung mit „gilt ab“ 2027-01-01; die erste behält ihr „gilt bis“
2026-12-31. Die Prüfregeln verlangen, dass sich beide am selben Träger nicht überlappen.

## Woran die Records hängen

- Haushalt Mustermann (Erika)
  - Verhältnis „Keramikshop“ (Bereich Arbeit & Einkommen): Gewerbeanmeldung, Fragebogen zur steuerlichen Erfassung
  - Verhältnis „Töpferkurse“ (Bereich Arbeit & Einkommen): Anmeldung der freiberuflichen Tätigkeit; im Beispiel kein Record
  - Kundenbeziehung „Töpferschule Musterstadt GmbH“ (Bereich Kunden): Kursvertrag; betriebliche Verwendung für die Töpferkurse
  - Verhältnis „Umsatzsteuer“ (Bereich Steuern): Verzichtserklärung zum Wechsel
  - Verhältnis „Gewerbesteuer: Stadt Musterstadt“ (Bereich Steuern): Messbescheid

- Der Fragebogen zur steuerlichen Erfassung hängt an der Tätigkeit, begründet aber den Kleinunternehmerstatus
  der Person: Anhängen und Begründen sind getrennt.
- Die Verzichtserklärung vom 2026-11-20 (§ 19 Abs. 3 UStG) begründet die Regelbesteuerung und beendet den
  Kleinunternehmerstatus; sie hängt an der Umsatzsteuer, die es nur einmal gibt.
- Der Gewerbesteuer-Messbescheid hängt an der Gewerbesteuer und verweist auf den Keramikshop
  (`ont:refersTo`); die Töpferkurse sind freiberuflich und tragen keine Gewerbesteuer.
- Wie daraus der Ziel-Container folgt, regelt künftig das Vokabular placement, nicht records.

## Was das Vokabular nicht tut

Es hält nur fest, welcher Status ab wann gilt. Dass ab 2027 Umsatzsteuer-Voranmeldungen anfallen,
steht nirgends im Vokabular; das leitet die Anwendung aus dem Status ab (E36).
