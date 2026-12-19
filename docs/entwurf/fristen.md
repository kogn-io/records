# Entwurf: gesetzliche Aufbewahrungsfristen je Dokumenttyp (Issue #5)

Stand der Recherche: 2026-12-17, am Gesetzestext nachgeprüft am 2026-12-18. Übernommen in
`vocab/retention-category.ttl` und `vocab/start-event.ttl` (Umfang: Privathaushalt und Tätigkeit einer
natürlichen Person; Gesellschaften und Arbeitgeberpflichten folgen mit #15). Abschnitt 8 nennt, was wohin ging.
Dokumenttypen aus `vocab/doctype.ttl` (15 Konzepte). Schreibweise nach E25: **Dauer + Startereignis**.

## 0. Prüfstatus der Quellen (ehrlich)

| Quelle | Primär geprüft? |
|---|---|
| § 147 AO https://www.gesetze-im-internet.de/ao_1977/__147.html | ja (Abs. 1, 3, 4, Fußnote zu Art. 97 §§ 19a, 19b, 37 EGAO) |
| § 257 HGB https://www.gesetze-im-internet.de/hgb/__257.html | ja (Abs. 1–5) |
| § 14b UStG https://www.gesetze-im-internet.de/ustg_1980/__14b.html | ja (Abs. 1 Sätze 1–5; Satz 5 verweist für die zwei Jahre auf die Sätze 2 und 3, also Beginn mit Schluss des Kalenderjahres der Rechnungsausstellung); Übergang § 27 Abs. 40 UStG |
| Art. 97 § 19a EGAO https://www.gesetze-im-internet.de/aoeg_1977/art_97__19a.html | ja (Abs. 1–3); Änderung von Abs. 3 durch Art. 17 G. v. 22.12.2025 über https://www.buzer.de/gesetz/1652/al233399-0.htm (Sekundärquelle) |
| § 41 EStG https://www.gesetze-im-internet.de/estg/__41.html | ja (Abs. 1 Satz 9, Lohnkonto); § 35a Abs. 5 EStG, § 23 EStG |
| § 28f SGB IV https://www.gesetze-im-internet.de/sgb_4/__28f.html | ja |
| § 50 Abs. 8 EStDV https://www.gesetze-im-internet.de/estdv_1955/__50.html | ja |
| § 169 AO https://www.gesetze-im-internet.de/ao_1977/__169.html | ja (Dauer 1/4/5/10 Jahre); § 170 AO (Beginn, Anlaufhemmung) und § 171 AO (Ablaufhemmung) ebenfalls |
| § 22 UStG https://www.gesetze-im-internet.de/ustg_1980/__22.html | ja (nur 10 Jahre für Sonderfälle § 18 Abs. 4c–4e, 18i–18k, 21a; kein Bezug zu Privathaushalt) |
| **GoBD (BMF)** | ja: Grundfassung 28.11.2019 (Kopie LfSt Bayern), Rz. 61–66 und 113–135; 2. Änderung vom 14.07.2025 (BMF-PDF). Die Änderung vom 11.03.2024 nur aus Sekundärquelle. **Die GoBD nennen keine Aufbewahrungsdauern**; die stehen in § 147 Abs. 3 AO und § 257 Abs. 4 HGB. Die GoBD regeln Form, Umfang und Ordnung. |
| Übrige Aussagen zur Auslegung (EÜR, Verträge, Dauerverhältnisse, Empfehlungen) | Sekundärquellen/Praxis, jeweils als solche markiert |

## 1. Kernregeln (Primärquelle)

**Fristen nach § 147 Abs. 3 Satz 1 AO / § 257 Abs. 4 HGB (Fassung ab 01.01.2025):**

| Unterlagenart | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Bücher, Aufzeichnungen, Inventare, Jahresabschlüsse, Lageberichte, Eröffnungsbilanz, Organisationsunterlagen (Nr. 1) | 10 Jahre | Schluss des Kalenderjahres der letzten Eintragung bzw. der Aufstellung/Feststellung des Abschlusses | § 147 Abs. 1 Nr. 1, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 1, Abs. 4, 5 HGB |
| Buchungsbelege (Nr. 4) | **8 Jahre** (zuvor 10) | Schluss des Kalenderjahres, in dem der Beleg entstanden ist | § 147 Abs. 1 Nr. 4, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 4, Abs. 4, 5 HGB |
| Empfangene Handels-/Geschäftsbriefe (Nr. 2), Wiedergaben abgesandter (Nr. 3), sonstige steuerlich bedeutsame Unterlagen (Nr. 5) | 6 Jahre | Schluss des Kalenderjahres des Empfangs bzw. Absendens bzw. der Entstehung | § 147 Abs. 1 Nr. 2, 3, 5, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 2, 3, Abs. 4, 5 HGB |
| Rechnungen (Doppel ausgestellter, alle erhaltenen) beim Unternehmer | 8 Jahre | Schluss des Kalenderjahres der Rechnungsausstellung; § 147 Abs. 3 AO bleibt unberührt | § 14b Abs. 1 Satz 1, 3 UStG |
| Rechnung, Zahlungsbeleg oder andere beweiskräftige Unterlage beim Leistungsempfänger, der nicht Unternehmer ist oder die Leistung nichtunternehmerisch verwendet; Leistung: **steuerpflichtige** Werklieferung oder sonstige Leistung im Zusammenhang mit einem Grundstück | **2 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung | § 14b Abs. 1 Satz 5 i. V. m. § 14 Abs. 2 Satz 2 Nr. 3 UStG |
| Lohnkonto | bis Ablauf des 6. Kalenderjahres nach der letzten eingetragenen Lohnzahlung | Jahr der letzten Lohnzahlung | § 41 Abs. 1 Satz 9 EStG |
| Entgeltunterlagen, Beitragsabrechnungen/-nachweise (Arbeitgeber) | bis Ablauf des Kalenderjahres, das auf die letzte Betriebsprüfung folgt | letzte Prüfung nach § 28p SGB IV; Privathaushalte als Arbeitgeber nach Satz 2 ausgenommen | § 28f Abs. 1 SGB IV |
| Zuwendungsbestätigung (Spendenquittung) beim Spender | 1 Jahr | Bekanntgabe der Steuerfestsetzung | § 50 Abs. 8 Satz 2 EStDV |

**Ablaufhemmung** (§ 147 Abs. 3 Satz 5 AO): Die Frist läuft nicht ab, „soweit und solange die Unterlagen für Steuern von Bedeutung sind, für welche die Festsetzungsfrist noch nicht abgelaufen ist“; § 169 Abs. 2 Satz 2 AO gilt nicht. Festsetzungsfrist nach § 169 Abs. 2 AO: 4 Jahre (Regel), 5 Jahre (leichtfertige Verkürzung), 10 Jahre (Hinterziehung). Beginn nach § 170 Abs. 1 AO mit Ablauf des Jahres, in dem die Steuer entstanden ist; ist eine Erklärung oder Anmeldung einzureichen, erst mit Ablauf des Jahres der Einreichung, **spätestens mit Ablauf des dritten Kalenderjahres** nach der Entstehung (Anlaufhemmung, § 170 Abs. 2 Nr. 1 AO). Beispiel: Einkommensteuer 2026 entsteht am 31.12.2026, die Frist beginnt spätestens am 31.12.2029 und endet in der Regel spätestens am 31.12.2033. Bei Erbschaft beginnt sie erst mit Ablauf des Jahres, in dem der Erwerber vom Erwerb erfährt, bei Schenkung erst mit Ablauf des Jahres, in dem der Schenker stirbt oder das Finanzamt von der Schenkung erfährt (§ 170 Abs. 5 AO). § 171 AO hemmt den Ablauf, u. a. bei Antrag, Einspruch oder Klage, Außenprüfung, vorläufiger Festsetzung, Grundlagenbescheid. Folge für das Modell (E29): Das Ende ist das spätere von Fristende und Ende der Festsetzungsfrist; die Festsetzungsfrist ist eine Bindung nach E6, keine eigene Kategorie und kein Startereignis.

**Weitere Primärbefunde:**
- Kürzere Fristen nach außersteuerlichen Gesetzen ändern § 147 AO nicht (Abs. 3 Satz 2). Außersteuerliche Fristen sind für uns nicht gefragt.
- Empfangene/abgesandte Lieferscheine, die keine Buchungsbelege sind: Frist endet mit Erhalt bzw. Versand der Rechnung (Abs. 3 Satz 3, 4). Kein Dokumenttyp im Vokabular, aber Sonderfall von „Zahlungsbeleg/Rechnung“.
- Wiedergabe statt Original zulässig (Abs. 2), nicht für Jahresabschluss/Eröffnungsbilanz und bestimmte Zollunterlagen. Betrifft nicht den Dokumenttyp, sondern Form.

## 2. BEG IV: 8 Jahre und Übergangsregel

- § 147 Abs. 3 Satz 1 AO und § 257 Abs. 4 HGB nennen für Buchungsbelege jetzt 8 Jahre; § 14b Abs. 1 UStG ebenfalls 8 Jahre (alle geprüft).
- Gesetz: Viertes Bürokratieentlastungsgesetz, BGBl. 2024 I Nr. 323, verkündet am 29.10.2024 (geprüft); das Gesetzesdatum 23.10.2024 nur aus Sekundärquelle.
- **Übergangsregel Art. 97 § 19a Abs. 2 EGAO (geprüft):** Die Fassung ab 01.01.2025 gilt erstmals für **alle** Unterlagen, deren Frist nach der bis 31.12.2024 geltenden Fassung am Stichtag noch nicht abgelaufen war. Die Annahme „gilt nur für Belege ab 2025“ ist **falsch**. Beispiel: Ein Beleg von 2016 hätte nach alter Frist bis 31.12.2026 gelaufen; nach neuer Frist endet er mit Ablauf von 2024 (8 Jahre ab Ende 2016) und war am Stichtag 31.12.2024 nach altem Recht noch nicht abgelaufen, also gilt die neue Frist: er darf ab 01.01.2025 vernichtet werden (vorbehaltlich Ablaufhemmung). Für das Vokabular heißt das: 8 Jahre ohne Stichtagsstaffel; das Datum ist eine abgeleitete Sicht. Für Rechnungen nach § 14b UStG gilt dieselbe Übergangsregel in § 27 Abs. 40 UStG (geprüft).
- **Ausnahme Kreditinstitute, Versicherungsunternehmen unter Versicherungsaufsicht, Wertpapierinstitute:** 10 Jahre für Buchungsbelege (§ 147 Abs. 3 Satz 1 AO a. F. gilt nach Art. 97 § 19a Abs. 3 EGAO weiter; § 257 Abs. 4 Satz 2 HGB). Abs. 3 wurde durch Art. 17 G. v. 22.12.2025 (BGBl. 2025 I Nr. 369) neu gefasst; zuvor Übergang nur bis 01.01.2026 (Sekundärquelle buzer.de). **Für die Taxonomie irrelevant**, solange keine Banken/Versicherer als Rechtsträger vorgesehen sind (E3: Akteure sind keine Konzepte).
- Ab 01.01.2027 ändert sich keine Dauer, aber die Grenze in § 147a Abs. 1 AO (Überschusseinkünfte) steigt von 500.000 € auf 750.000 € (Abschnitt 8).

## 3. Tabelle je Dokumenttyp

Legende Spalten: **U** = Unternehmer mit Buchführung/Bilanz (Kaufmann, § 238 HGB, § 140/141 AO) · **S** = Selbstständiger ohne Bilanz (EÜR § 4 Abs. 3 EStG, Freiberufler, Kleingewerbe; nur AO, nicht HGB) · **P** = Privatperson · **E** = Empfehlung, keine Pflicht.
Fristende immer: **späteres von** Fristablauf und Ablaufhemmung (§ 147 Abs. 3 Satz 5 AO) und den Bindungen aus E6.

### 3.1 `dt:contract` Vertrag
| Fall | Dauer | Startereignis | Grundlage | Anmerkung |
|---|---|---|---|---|
| U | 6 Jahre (Handelsbrief) | Schluss des Kalenderjahres des Empfangs/Absendens der Vertragsurkunde bzw. Vertragskorrespondenz | § 257 Abs. 1 Nr. 2/3, Abs. 4, 5 HGB; § 147 Abs. 1 Nr. 2/3, Abs. 3, 4 AO | Vertrag ist Handelsbrief, wenn er ein Handelsgeschäft betrifft (§ 257 Abs. 2 HGB). |
| U | 8 Jahre | Schluss des Kalenderjahres der Entstehung | § 147 Abs. 1 Nr. 4 AO | nur, wenn der Vertrag **selbst Buchungsbeleg** ist (etwa Kaufvertrag/Leasingvertrag als Grundlage einer Buchung). Praxisregel, nicht gesetzlich eindeutig. |
| S | 6 Jahre | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 2/3 bzw. Nr. 5 AO | Auch EÜR-Pflichtige bewahren nach § 147 Abs. 1 AO auf (GoBD Rz. 115). |
| P | keine Pflicht | – | – | Ausnahme Verwendung: wird der Vertrag steuerlich bedeutsam (Vermietung, Kapitalanlage, Haltefrist § 23 EStG) → Nr. 5/Bindung (E6, E13). |
| E | solange Vertrag läuft + 3 Jahre (Verjährungsorientierung) | Ende des Vertragsverhältnisses | – | Verjährung § 195, 199 BGB wäre Anspruchsfrist, gehört zu den Arten. Als Empfehlung hier nur Hinweis. Verträge mit Dauerwirkung (Lebens-/Rentenversicherung, Kauf Immobilie, Darlehen, Erbschaft): unbefristet/bis Ende der Bindung. |

**Unscharf:** Wann beginnt die Frist bei Dauerverträgen? Gesetz: Kalenderjahr „des Empfangs/der Entstehung“ → Vertragsabschluss. Praxis/Literatur: Ende des Kalenderjahres, in dem der Vertrag endet (Sekundärquelle, nicht geprüft). Festgelegt in E37: Vertragsunterlage drei Jahre ab Ende des Kalenderjahres, in dem das Verhältnis endet; ein Vertrag des Betriebs ist zusätzlich Geschäftsbrief (sechs Jahre ab Empfang bzw. Absendung).

### 3.2 `dt:policy` Versicherungsschein (broader contract)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | wie Vertrag (6 Jahre, ggf. 8 wenn Beleg für Prämienbuchung) | wie Vertrag | § 257 Abs. 1 Nr. 2/3 HGB; Nr. 4 |
| S | wie Vertrag | wie Vertrag | § 147 AO |
| P | keine Pflicht | – | – |
| E | Vertragslaufzeit + mehrere Jahre; Lebens-/Renten-/Berufsunfähigkeitsversicherung unbefristet | Ende des Vertrags | – |

Betriebliche Steuerrelevanz: Prämien sind Betriebsausgaben (Nr. 4 am Zahlungsbeleg), die Police selbst ist Nr. 5 oder Handelsbrief.

### 3.3 `dt:general-terms` AGB
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | folgt dem Vertrag (6 Jahre als Anlage zum Handelsbrief) | wie Vertrag | § 257 Abs. 1 Nr. 2/3 HGB; § 147 AO |
| P | keine Pflicht | – | – |
| E | in der bei Vertragsschluss geltenden Fassung bis Vertragsende + Verjährung | Vertragsende | – |

**Unscharf:** AGB sind selten eigene Belege; sie hängen am Vertrag. Frist ableiten über `skos:broader`/Bindung statt eigener Frist? → Frage an die Modellierung (siehe 6).

### 3.4 `dt:invoice` Rechnung
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U (Ein- und Ausgang) | **8 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung (UStG) bzw. der Belegentstehung (AO/HGB) | § 14b Abs. 1 UStG; § 147 Abs. 1 Nr. 4, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 4, Abs. 4, 5 HGB |
| S (EÜR, Freiberufler, Kleinunternehmer) | **8 Jahre für Rechnungen** | wie oben | § 14b Abs. 1 UStG gilt für **Unternehmer** unabhängig von der Gewinnermittlung. § 19 Abs. 1 Satz 2 UStG nimmt § 14b nicht aus, also auch für **Kleinunternehmer** (Wortlaut geprüft; Folgerung ohne Verwaltungsquelle). |
| S (sonstige Betriebsausgabenbelege ohne Rechnung) | 6 oder 8 Jahre | Schluss des Kalenderjahres der Entstehung | § 147 Abs. 1 Nr. 4 bzw. 5 AO | Nr. 4 oder 5 bei EÜR entscheiden weder Gesetz noch GoBD (Rz. 115 sagt nur, dass EÜR-Pflichtige nach § 147 Abs. 1 AO aufbewahren). Vorsichtig: 8 Jahre (Buchungsbeleg). |
| P (Bau/Grundstück) | **2 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung | § 14b Abs. 1 Satz 5 i. V. m. § 14 Abs. 2 Satz 2 Nr. 3 UStG | Pflicht des **Leistungsempfängers**, der nicht Unternehmer ist oder die Leistung nicht unternehmerisch nutzt; nur **steuerpflichtige** Leistungen (nicht Vermietung). Gegenstand: Rechnung, Zahlungsbeleg oder andere beweiskräftige Unterlage, nicht „Baumarkteinkauf“. Verstoß = Ordnungswidrigkeit, Geldbuße bis 1.000 € (§ 26a Abs. 2 Nr. 3, Abs. 3 UStG). Hinweispflicht des Leistenden § 14 Abs. 4 Nr. 9 UStG. |
| P (sonst) | keine Pflicht | – | – | Ausnahme: Rechnung als Beleg für Steuerermäßigung, Abschreibung, Werbungskosten; dann Verwendung/Bindung nach E6, E13. |
| E | siehe 5 | | | |

**Unscharf:** Eine Rechnung an einen Privathaushalt, die zugleich anteilig betrieblich genutzt wird (E13): 8 Jahre überschreiben 2 Jahre (längste Frist). Umgekehrt braucht die Rechnung beim Privaten **ohne** Unternehmerbezug für Bau/Grundstück 2 Jahre, nicht 8.

### 3.5 `dt:reminder` Mahnung (broader invoice)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | 6 Jahre (Handelsbrief, Korrespondenz); 8 Jahre, wenn sie Buchungsbeleg ist (z. B. Buchung von Mahngebühren/Verzugszinsen) | Schluss des Kalenderjahres des Empfangs/Absendens bzw. der Entstehung | § 257 Abs. 1 Nr. 2/3 HGB; § 147 Abs. 1 Nr. 2/3 bzw. Nr. 4 AO |
| P | keine Pflicht | – | – |
| E | bis Forderung beglichen + 3 Jahre | Zahlung | – |

**Unscharf:** Das Vokabular ordnet Mahnung unter Rechnung (`skos:broader`). Rechtlich ist sie Handelsbrief (6 Jahre), nicht Rechnung (8 Jahre), es sei denn, sie wird gebucht. Vererbung der Rechnungsfrist wäre hier falsch.

### 3.6 `dt:receipt` Zahlungsbeleg (Quittung, Kassenbon)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | 8 Jahre | Schluss des Kalenderjahres der Belegentstehung | § 147 Abs. 1 Nr. 4 AO; § 257 Abs. 1 Nr. 4 HGB |
| S | 8 Jahre (wenn Kleinbetragsrechnung/Rechnung: § 14b UStG), sonst 6 Jahre | wie oben | § 14b UStG; § 147 Abs. 1 Nr. 4 bzw. 5 AO |
| P | keine Pflicht; bei Bau/Grundstücksleistung 2 Jahre | Schluss des Kalenderjahres der Rechnungsausstellung | § 14b Abs. 1 Satz 5 UStG (Beleg) |
| E | Garantiefall, Steuerabzug § 35a EStG bis Bescheid bestandskräftig | Bekanntgabe des Bescheids | – (§ 35a Abs. 5 Satz 3 EStG verlangt Rechnung und unbare Zahlung, nennt aber keine Aufbewahrungsfrist) |

**Unscharf:** „Zahlungsbeleg“ umfasst Quittung (Nachweis Zahlung) und Kassenbon (oft zugleich Kleinbetragsrechnung nach § 33 UStDV bis 250 €). Dann ist er rechtlich Rechnung → § 14b UStG, auch beim Privatmann bei Bau/Grundstück. Die Taxonomie müsste entweder zwei Typen trennen oder die Frist an Verwendung/Bindung hängen.

### 3.7 `dt:statement` Abrechnung (Kontoauszug, Gehaltsabrechnung, Nebenkostenabrechnung, Jahresabrechnung Strom)
Sammeltyp mit **verschiedenen** Rechtsfolgen; Konzept müsste in Unterarten oder Bindung gespalten werden.

| Unterart / Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Kontoauszug, U | 8 Jahre (Buchungsbeleg) | Schluss des Kalenderjahres der Belegentstehung | § 147 Abs. 1 Nr. 4 AO; § 257 Abs. 1 Nr. 4 HGB (Kontoauszüge als Belegart: GoBD Rz. 62) |
| Kontoauszug, S (EÜR) | 8 oder 6 Jahre | s. o. | Nr. 4 bzw. Nr. 5; uneinheitlich |
| Kontoauszug, P | keine Pflicht | – | – |
| Gehaltsabrechnung beim Arbeitgeber (U/S) | Lohnkonto: bis Ablauf des **6.** Kalenderjahres nach der letzten Lohnzahlung; Entgeltunterlagen: bis Ablauf des Jahres nach der nächsten Betriebsprüfung | Jahr der letzten Lohnzahlung bzw. letzte Prüfung nach § 28p SGB IV | § 41 Abs. 1 Satz 9 EStG; § 28f Abs. 1 SGB IV | Privathaushalt als Arbeitgeber von § 28f Abs. 1 Satz 1 SGB IV ausgenommen (Satz 2). Zusätzlich Lohnabrechnung als Buchungsbeleg (8 Jahre): in der Literatur uneinheitlich, nicht geprüft. |
| Gehaltsabrechnung beim Arbeitnehmer (P) | keine Pflicht | – | – (E: bis Rentenbeginn/Rentenbescheid) |
| Nebenkostenabrechnung, Vermieter | 6 Jahre (Nr. 5) bzw. 8 Jahre als Beleg, wenn Umsatzsteuer/Unternehmer | Schluss des Kalenderjahres | Nr. 5/Nr. 4 AO | Einordnung Vermietung (steuerfrei § 4 Nr. 12 UStG) nicht eindeutig; offen. |
| Nebenkostenabrechnung, Mieter (P) | keine Pflicht | – | – (E: 3 Jahre ab Ende des Abrechnungsjahres bzw. bis Abrechnung bestandskräftig) |
| Jahresabrechnung Strom/Gas/Wasser, U | 8 Jahre (Rechnung/Buchungsbeleg) | Ende des Kalenderjahres | § 14b UStG, § 147 Nr. 4 AO |
| Jahresabrechnung, P | keine Pflicht (Bau/Grundstück: Rechnung 2 Jahre nur wenn Leistung nach § 14 Abs. 2 Nr. 3) | – | – |

### 3.8 `dt:notice` Bescheid (Steuerbescheid, Leistungsbescheid, Bußgeldbescheid)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S Steuerbescheide | 6 Jahre als sonstige Unterlage; **Ablaufhemmung** bis Ende der Festsetzungsfrist des betreffenden Steuerjahres | Schluss des Kalenderjahres der Entstehung/Bekanntgabe + Festsetzungsfrist | § 147 Abs. 1 Nr. 5, Abs. 3 Satz 5 AO; § 169 Abs. 2 AO | Bescheide sind amtlich, keine Handelsbriefe (Zuordnung zu Nr. 5 nur Auslegung). |
| P Steuerbescheid | keine gesetzliche Pflicht | – | – (E: bis zum nächsten Bescheid der Folgejahre bzw. 4–7 Jahre ab Ende des Veranlagungsjahres; Dauerwirkung etwa Feststellungsbescheid, Verlustvortrag: bis Verlustverbrauch + Festsetzungsfrist) |
| P Leistungsbescheid (Rente, Pflegegrad, Schwerbehinderung, Bafög) | keine Pflicht | – | – (E: unbefristet bzw. bis Ende der Leistung + mehrere Jahre) |
| P Bußgeldbescheid | keine Pflicht | – | – (E: bis bezahlt + Verjährung/Löschung im Register) |
| Bescheid mit Dauerwirkung (Grundsteuer, Feststellungsbescheide) | Frist hängt an Bindung, nicht am Typ | Ende der Wirkung | E6 |

### 3.9 `dt:application` Antrag
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | 6 Jahre, wenn steuerlich bedeutsam (z. B. Fördermittel, Vorsteuervergütung) | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 5 AO | sonst Handelsbrief nur, wenn an Geschäftspartner |
| P | keine Pflicht | – | – (E: bis Bescheid bestandskräftig + Zeitraum möglicher Rückforderung) |

**Unscharf:** Antrag an die Behörde ist weder Handelsbrief noch Buchungsbeleg; Zuordnung zu Nr. 5 nur über „für die Besteuerung von Bedeutung“. Dokumenttyp allein reicht nicht; Verwendung (E13) entscheidet.

### 3.10 `dt:certificate` Bescheinigung/Nachweis, `dt:qualification-certificate` Zeugnis
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Zuwendungsbestätigung (Spende), Spender | 1 Jahr, soweit nicht schon dem Finanzamt vorgelegt | Bekanntgabe der Steuerfestsetzung | § 50 Abs. 8 Satz 2 EStDV |
| Lohnsteuerbescheinigung | keine gesetzliche Frist in § 41b EStG (geprüft); Arbeitgeber: Lohnkonto/Beleg 6 bzw. 8 Jahre; Arbeitnehmer: keine Pflicht (E: bis Veranlagung bestandskräftig) | – | § 41b EStG (negativer Befund) |
| Sonstige steuerlich bedeutsame Bescheinigung (U/S) | 6 Jahre | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 5 AO |
| Zeugnis, Abschluss, Qualifikation (P; `dt:qualification-certificate`, schlägt `rc:permanent` vor) | keine Pflicht | – | – (E: unbefristet) |
| Arbeitsunfähigkeits-/Versicherungs-Nachweis | keine Pflicht | – | – |

**Unscharf:** „Bescheinigung“ ist Sammelbegriff; Fristen hängen am Anlass (Spende, Lohn, Qualifikation), nicht am Typ.

### 3.11 `dt:civil-record` Urkunde (Personenstand)
Keine gesetzliche Aufbewahrungspflicht in AO/HGB/UStG. **E: unbefristet** (Nachweis Abstammung, Erbe, Rente, Namensführung); Startereignis entfällt. Keine Fristen aus Verhältnissen.

### 3.12 `dt:identity-document` Ausweisdokument
Keine Aufbewahrungspflicht in den hier gefragten Gesetzen. E: bis Ablauf der Gültigkeit bzw. Ersatzdokument; abgelaufene Ausweise vernichten (Personenausweis-/Passregelungen sind hier nicht geprüft und nicht Teil der Aufgabe). Dokumenttyp trägt eher **Gültigkeitsende als Ablaufdatum** (Gestaltungsfrist/Termin, E22) statt Aufbewahrungsfrist.

### 3.13 `dt:correspondence` Korrespondenz
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | 6 Jahre (Handelsbriefe empfangen; Wiedergabe abgesandter) | Schluss des Kalenderjahres des Empfangs/Absendens | § 257 Abs. 1 Nr. 2, 3, Abs. 2, 4, 5 HGB; § 147 Abs. 1 Nr. 2, 3 AO |
| S | 6 Jahre (Geschäftsbriefe), soweit Aufzeichnungspflicht nach Steuergesetz besteht | wie oben | § 147 Abs. 1 Nr. 2, 3 AO (gilt auch bei EÜR, GoBD Rz. 115) |
| P | keine Pflicht (Privatbrief ist kein Handelsbrief, § 257 Abs. 2 HGB) | – | – |
| Beleg-Eigenschaft | wenn Brief Buchungsbeleg ist (z. B. Bestellbestätigung, die gebucht wird): 8 Jahre | Entstehung | § 147 Abs. 1 Nr. 4 AO |
| E | 3 Jahre bei erledigter Angelegenheit; bei laufendem Streit bis Abschluss | Erledigung | – |

**Unscharf:** Nur Briefe, die ein Handelsgeschäft betreffen (§ 257 Abs. 2 HGB), unterliegen der Pflicht. E-Mails zählen, wenn geschäftsrelevant. Abgrenzung geschäftlich/privat → Verwendung (E13), nicht Typ.

### 3.14 `dt:termination` Kündigung (broader declaration), `dt:declaration` Erklärung/Meldung (broader correspondence)
Seit E37 schlägt die Kündigung Vertragsunterlage und Geschäftsbrief vor; die Erklärung/Meldung schlägt nichts vor, weil die Frist vom Inhalt abhängt (Schadenmeldung am Vertrag, Verzicht auf die Kleinunternehmerregelung steuerlich). Ursprüngliche Recherche zur Kündigung: wie Korrespondenz: U/S 6 Jahre ab Ende des Kalenderjahres des Zugangs/Absendens; P keine Pflicht. E: Nachweis des Zugangs bis Vertragsende + mehrere Jahre (Verjährung). Das Datum des Zugangs ist das Startereignis (nicht Kündigungsdatum). Zusatz: Kündigung kann Beleg einer Änderung der Buchung sein (z. B. Mietvertrag) → Nr. 4/Nr. 5 selten.

### 3.15 `dt:manual` Anleitung / Garantieschein
Keine Pflicht in AO/HGB/UStG. Für den Nachweis eines Mängelanspruchs gelten die Kategorien „Nachweis für Gewährleistung“ (zwei Jahre) bzw. „am Bauwerk“ (fünf Jahre), Abschnitt 8. Für Anlagevermögen im Betrieb: Anschaffungsrechnung ist Beleg (3.4); Anleitung selbst keine Pflicht. E: Nutzungsdauer des Geräts.

## 4. Empfehlungen ohne Pflicht (privat), gesondert

Quellen: Sekundärliteratur/Praxis, nicht gesetzlich. Daher ausdrücklich als Empfehlung zu modellieren (Eigenschaft `Empfehlung` vs. `Pflicht`), mit Begründung statt Rechtsgrundlage.

| Unterlage | Empfehlung | Begründung (nicht Rechtsgrundlage) |
|---|---|---|
| Kontoauszüge (privat) | 3 Jahre ab Ende des Kalenderjahres | Regelmäßige Verjährung § 195 BGB, 3 Jahre ab Schluss des Jahres, in dem der Anspruch entstand und der Gläubiger davon erfuhr (§ 199 Abs. 1 BGB); Höchstfristen 10 bzw. 30 Jahre (§ 199 Abs. 3, 4), Titel 30 Jahre (§ 197); Nachweis Zahlung |
| Lohn-/Gehaltsabrechnungen (Arbeitnehmer) | bis Rentenbeginn bzw. unbefristet | Nachweis Rentenansprüche, Rentenversicherungsverlauf |
| Rentenunterlagen (Rentenbescheid, Versicherungsverlauf, Kontenklärung) | unbefristet | Nachweis von Ansprüchen |
| Steuerbescheide + Steuererklärung | 4–7 Jahre ab Ende des Veranlagungsjahres; bei Verlustvorträgen/Feststellungen bis Verbrauch + Festsetzungsfrist | § 169 AO (4 Jahre Regelfrist; 5/10 bei Leichtfertigkeit/Hinterziehung) |
| Spendenbescheinigungen | 1 Jahr nach Bekanntgabe (§ 50 Abs. 8 EStDV, ausnahmsweise Pflicht) | siehe 3.10 |
| Nachweise Handwerker-/Haushaltsnahe Leistungen (§ 35a EStG) | bis Steuerbescheid bestandskräftig | Praxis; § 35a Abs. 5 Satz 3 EStG nennt keine Frist. Bei Leistungen am Grundstück gilt zusätzlich die Pflicht von 2 Jahren (§ 14b Abs. 1 Satz 5 UStG) |
| Rechnungen Bau/Grundstück (Privat) | 2 Jahre = **Pflicht** (§ 14b Abs. 1 Satz 5 UStG), nicht Empfehlung | siehe 3.4 |
| Versicherungspolicen | Vertragslaufzeit + 3 Jahre; Lebens-/Rentenversicherung unbefristet | |
| Kfz-Unterlagen (Kaufbeleg, Zulassung, TÜV) | bis Verkauf; Kaufbeleg wie Gewährleistung | Keine gesetzliche Pflicht im Privatbereich; bei betrieblicher Nutzung Beleg bzw. Aufzeichnung (Abschnitt 8) |
| Personenstandsurkunden, Zeugnisse | unbefristet | |
| Kaufbelege Wertgegenstände | bis Verkauf/Haltefrist § 23 EStG + Festsetzung | Haltefrist ist keine Aufbewahrungsfrist (E22, Issue #5) |
| Nebenkostenabrechnung (Mieter) | 3 Jahre | Verjährung, Belegeinsicht |

Für Lohnabrechnungen, Versicherungsverlauf und Rentenbescheid gibt es keine gesetzliche Pflicht der Versicherten (§ 28f SGB IV betrifft nur Arbeitgeber), außer bei hohen Überschusseinkünften (§ 147a AO). `rc:permanent` nennt Versicherungsverlauf und Rentenbescheid als Empfehlung; Lohnabrechnungen bekommen keine Kategorie, sie werden bis zur Kontenklärung gebraucht (E37).

## 5. Wo die handelsrechtlichen Kategorien nicht passen

Handelsrechtliche Kategorien: **Buch** (10 J.), **Buchungsbeleg** (8 J.), **Handelsbrief** (6 J.), **sonstige steuerlich bedeutsame Unterlage** (6 J., nur AO). Die Taxonomie bildet nach Dokumenttyp (Form/Funktion) ab, das Recht nach **Funktion im Buchführungsprozess**. Diese Achsen sind unabhängig:

- **Gleicher Typ, verschiedene Kategorie:** Eine Rechnung ist Buchungsbeleg (8 J.); die Mahnung dazu Handelsbrief (6 J.); der Vertrag Handelsbrief (6 J.), ggf. Buchungsbeleg. Die Kategorie hängt an der **Funktion** (wird es gebucht? Ist es Korrespondenz?), nicht am Typ.
- **Sammeltypen** (`statement`, `certificate`, `notice`) mischen Kategorien.
- **Buchungsbeleg-Begriff ist nicht abschließend gesetzlich definiert:** GoBD Rz. 62/63 nennen Belegarten (Kontoauszüge, Lohnabrechnungen, Bescheide, Verträge, Zahlungsbelege); ein Handels- oder Geschäftsbrief wird erst mit Kontierung und Buchung zum Buchungsbeleg (Rz. 63).
- **Selbstständige ohne Bilanz:** HGB gilt nicht, AO schon, aber ob Nr. 4 (Buchungsbeleg, 8 J.) oder Nr. 5 (6 J.) für **Betriebsausgabenbelege der EÜR** gilt, ist uneinheitlich; für **Rechnungen** greift in jedem Fall § 14b UStG (8 J.).
- **Privatperson:** keine Kategorie, außer § 14b-Sonderfall und Verwendung (E13).

## 6. Offene Fragen an die Modellierung

1. Erledigt (E29): Die Frist hängt an der Aufbewahrungskategorie, der Dokumenttyp schlägt sie nur vor.
2. **Sammeltypen `statement` / `certificate`** zerlegen (Kontoauszug, Lohnabrechnung, Nebenkostenabrechnung, Zuwendungsbestätigung, Lohnsteuerbescheinigung) oder die Frist über die Bindung bestimmen?
3. **Zahlungsbeleg vs. Rechnung:** Kassenbon ≤ 250 € ist Rechnung (§ 33 UStDV), damit § 14b-Fall; trennt die Taxonomie Quittung und Kassenbon?
4. Erledigt (E29): Die Mahnung ist Geschäftsbrief, außer die Gebühr wird gebucht; `skos:broader` vererbt keine Frist.
5. Erledigt (E29): Die Ablaufhemmung durch eine offene Festsetzungsfrist ist eine Bindung nach E6, kein eigenes Startereignis und keine Kategorie.
6. **Startereignis-Vorrat (E25)** mindestens: Schluss des Kalenderjahres der letzten Eintragung · des Belegs/Rechnungsausstellung · des Empfangs/Absendens · der letzten Lohnzahlung · Bekanntgabe der Steuerfestsetzung · letzte Betriebsprüfung (§ 28p SGB IV, Folgejahr).
7. Erledigt (E37): Vertragsunterlagen laufen drei Jahre ab Ende des Kalenderjahres, in dem das Verhältnis endet (`rc:contract-document`, `se:relationship-end-year`); ein Vertrag des Betriebs ist zusätzlich Geschäftsbrief.
8. **EÜR und Nr. 4/5:** Welche Dauer für Betriebsausgabenbelege ohne Rechnung bei Selbstständigen ohne Bilanz? Auch die GoBD entscheiden es nicht (Abschnitt 7).
9. Erledigt: Kleinunternehmer fallen unter § 14b UStG (3.4); die Grundstücksleistung an Private ist eine eigene Kategorie (Abschnitt 8).
10. **Empfehlung vs. Pflicht** als Unterscheidung am Frist-Objekt (nötig: Rechtsgrundlage vs. Begründung).
11. **Ausweis/Urkunde/Anleitung:** keine Aufbewahrungsfrist, aber Gültigkeit/Termin; Zuordnung zu Terminen (E22) statt Fristen?
12. **Institute (Banken, Versicherer):** 10 Jahre für Buchungsbelege (Art. 97 § 19a Abs. 3 EGAO, § 257 Abs. 4 Satz 2 HGB), aber außerhalb des Zielkreises; bewusst ausschließen?

## 7. Nicht geprüft
- Nr. 4 oder Nr. 5 für Betriebsausgabenbelege der EÜR ohne Rechnung (3.4): weder Gesetz noch GoBD entscheiden es.
- Gesetzesdatum des BEG IV (23.10.2024) und die GoBD-Änderung vom 11.03.2024 nur aus Sekundärquellen.
- Einordnung des Fahrtenbuchs als Aufzeichnung (§ 147 Abs. 1 Nr. 1 AO) nur aus Sekundärquellen.

## 8. Ergänzungen und Übernahme ins Vokabular

Umfang: Privathaushalt und Tätigkeit einer natürlichen Person (Freiberuf, Einzelunternehmen, EÜR). Alle
Angaben am Gesetzestext geprüft (gesetze-im-internet.de, Stand 2026-12-18).

| Frist | Dauer | Startereignis | Grundlage | Im Vokabular |
|---|---|---|---|---|
| Aufzeichnungen Selbstständiger (EÜR-Aufzeichnungen, Anlageverzeichnis, Kassenaufzeichnungen) und Umsatzsteuer-Aufzeichnungen | 10 Jahre | Ende des Kalenderjahres der letzten Eintragung | § 147 Abs. 1 Nr. 1, Abs. 3, 4 AO; § 4 Abs. 3 Satz 5 EStG; § 22 UStG; GoBD Rz. 115 | `rc:books-and-statements` (gleiche Norm und Dauer, keine eigene Kategorie) |
| Rechnungen des Unternehmers, auch Kleinunternehmer | 8 Jahre | Ende des Kalenderjahres der Ausstellung | § 14b Abs. 1 Satz 1, 3 UStG | `rc:booking-receipt` |
| Steuererklärungen, Umsatzsteuer-Voranmeldungen, Steuerbescheide eines Selbstständigen | 6 Jahre | Ende des Kalenderjahres der Entstehung | § 147 Abs. 1 Nr. 5 AO (Zuordnung nur Auslegung) | `rc:other-tax-document` |
| Rechnung über Grundstücksleistung an Private | 2 Jahre | Ende des Kalenderjahres der Ausstellung | § 14b Abs. 1 Satz 5 i. V. m. § 14 Abs. 2 Satz 2 Nr. 3 UStG | `rc:property-service-invoice` |
| Überschusseinkünfte über 500.000 € (ab 01.01.2027: 750.000 €): Aufzeichnungen und Unterlagen zu Einnahmen und Werbungskosten (nichtselbständige Arbeit, Kapital, Vermietung, Sonstige) | 6 Jahre | Ende des Kalenderjahres | § 147a Abs. 1 AO; gilt ab dem Folgejahr, endet nach fünf Jahren unter der Grenze | `rc:surplus-income-records` |
| Zuwendungsbestätigung beim Spender | 1 Jahr | Bekanntgabe der Steuerfestsetzung | § 50 Abs. 8 Satz 2 EStDV | `rc:donation-receipt` |
| Gewährleistung Kauf und Werk | 2 Jahre | Ablieferung bzw. Abnahme | § 438 Abs. 1 Nr. 3, Abs. 2; § 634a Abs. 1 Nr. 1, Abs. 2 BGB | `rc:warranty` |
| Gewährleistung Bauwerk, auch Kauf eines Bauwerks oder von Baustoffen dafür | 5 Jahre | Abnahme bzw. Ablieferung | § 634a Abs. 1 Nr. 2, § 438 Abs. 1 Nr. 2 BGB | `rc:warranty-construction` |
| Ablaufhemmung durch offene Festsetzungsfrist (§ 147 Abs. 3 Satz 5, §§ 169–171 AO) | – | – | – | Bindung nach E6, E29, keine Kategorie |

Neue Startereignisse: „Ende der Periode“ (`se:period-end`, z. B. Umsatzsteuer-Voranmeldung, fällig zehn
Tage nach Ende des Voranmeldungszeitraums, in der Regel das Quartal, § 18 Abs. 1, 2 UStG) und „Bekanntgabe oder Zugang“
(`se:notification`, z. B. Einspruch ein Monat, § 355 AO; Widerruf eines Fernabsatzkaufs 14 Tage,
§ 355 Abs. 2, § 356 Abs. 2 BGB). „Abnahme“ umfasst jetzt die Ablieferung beim Kauf. Für das Ausstellungsdatum
eines Ausweises reicht das Belegdatum.

Nicht aufgenommen:
- § 147a Abs. 2 AO (Beherrschung einer Drittstaat-Gesellschaft): für den Zielkreis selten.
- Haltefrist nach § 23 EStG: keine Aufbewahrungsfrist, sondern ein Stichtag (E26).
- Regelmäßige Verjährung (§§ 195, 199 BGB): Ende eines Anspruchs, keine Aufbewahrungspflicht; nur als Begründung von Empfehlungen (Abschnitt 4).
- Rentenversicherung, Lohnabrechnungen der Arbeitnehmer (außer bei hohen Überschusseinkünften, § 147a AO), Kfz: keine gesetzliche Pflicht, nur Empfehlung (Abschnitt 4).
- Arbeitgeberpflichten (Lohnkonto § 41 EStG, Entgeltunterlagen § 28f SGB IV), Gesellschaften und Bilanzierende nach HGB, Institute: #15.
