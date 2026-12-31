#!/bin/sh
# Rendert die Skizzen (Graphviz) und setzt skizze.html zusammen.
set -eu
cd "$(dirname "$0")"
for f in modell beispiel ablage figur1 figur2 figur3; do
  dot -Tsvg "$f.dot" -o "$f.svg"
done
svg() { sed -n '/<svg/,$p' "$1.svg"; }
{
cat <<'EOF'
<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Skizze Zielmodell</title>
<style>body{font-family:sans-serif;max-width:1200px;margin:2em auto;line-height:1.45;color:#222}svg{max-width:100%;height:auto}h2{margin-top:2em}.k{display:inline-block;padding:0 .4em;border-radius:4px}li{margin:.2em 0}</style></head><body>
<h1>Skizze Zielmodell, Stand 3. Fassung</h1>
<p style="background:#fff3cd;border:1px solid #e0c060;padding:.6em;border-radius:4px"><b>Stand vor 0.3.0.</b> Diese Seite zeigt das Modell noch als Ordnerpfade. Seit 0.3.0 beschreibt records nur, was ein Record ist; Ordner, Pfade und Ablagebaum regeln künftig die Platzierungsregeln (placement, E39). Die Seite bleibt als Ausgangsmaterial dafür.</p>
<p>Farben: <span class="k" style="background:#dce8f7">blau = Arten (SKOS) und Dokumente</span>
<span class="k" style="background:#dff3e6">grün = Dinge</span>
<span class="k" style="background:#fff6c8">gelb = Rechtsträger</span>
<span class="k" style="background:#ffe1cc">orange = Pflicht</span>
<span class="k" style="background:#d8f0d0">hellgrün = Anspruch</span>
<span class="k" style="background:#f3dcf3">lila = Gestaltungsfrist</span></p>

<h2>1. Drei Schichten</h2>
<p>Im öffentlichen Repo stehen die <b>Arten</b> (Schicht 1, SKOS) und die <b>Ontologie</b> (Schicht 2: welche
Dinge es gibt, welche Beziehungen erlaubt sind, geprüft per SHACL). Die echten Dinge (Schicht 3) legt nur der
Agent an; jedes verweist per „hat Art“ auf ein Konzept aus Schicht 1.</p>
EOF
svg modell
cat <<'EOF'
<h2>2. Beispiel: ein gemischt genutztes Auto einer Einzelunternehmerin</h2>
<p>Ein Rechtsträger, kein Ordner „Privat“ oder „Geschäft“. Dass das Auto zu 60 % betrieblich genutzt wird,
steht am Gegenstand (Facette Verwendung). Pflichten und Ansprüche haben eine Richtung: wer schuldet wem.</p>
EOF
svg beispiel
cat <<'EOF'
<h2>3. Ablagebaum (E14)</h2>
<p>Oben der Rechtsträger. Die Einzelunternehmerin hat keinen eigenen Stamm, die GmbH schon.</p>
EOF
svg ablage
cat <<'EOF'
<h2>4. Aus der Simulation übernommen (3. Fassung)</h2>
<p>Die Annahmen A1–A9 der <a href="simulation.html">Simulation</a> stehen jetzt im Modell; in der Grafik mit ihrer Nummer markiert.</p>
<ul>
<li><b>A1:</b> Die Ding-Ebene des Ablagebaums kann ein Gegenstand, ein Verhältnis ohne Gegenstand oder ein Vorgang sein. Verhältnisse und Vorgänge dürfen verschachtelt werden (Projekt unter Rahmenvertrag), höchstens drei Ebenen unter dem Bereich (E16).</li>
<li><b>A2:</b> Neben „gehört“ gibt es „nutzt“, vermittelt über ein Verhältnis (Miete, Leasing).</li>
<li><b>A3:</b> Verwendung steht an Gegenstand, Verhältnis oder Dokument und kann Nutzer und Tätigkeit nennen (E19).</li>
<li><b>A4:</b> Ein Akteursmerkmal löst keine Pflicht direkt aus, sondern begründet ein gesetzliches Verhältnis (Umsatzsteuer, Sozialversicherung); daran hängen die Pflichten, und es ist ihre Ding-Ebene.</li>
<li><b>A5:</b> Ein Dokument kann einen Rechtsträger oder ein Akteursmerkmal begründen, ändern oder beenden (Gesellschaftsvertrag, Gewerbeanmeldung).</li>
<li><b>A6:</b> Gestaltungsfristen haben wie Leistungen einen Berechtigten und einen Verpflichteten.</li>
<li><b>A7:</b> Ein Verhältnis zwischen Personen desselben Stamms braucht keine Gegenpartei von außen (Ehe); Verhältnisse über zwei Stämme bleiben erlaubt (E18).</li>
<li><b>A8:</b> Bereichsnamen kommen aus dem Vokabular („Versicherungen“, nicht „Absicherung“). Geschäftliche Bereiche: Kunden, Lieferanten, Betriebsausstattung (E34).</li>
<li><b>A9:</b> Ein Ordner mit Akteursnamen („Kunde K“) steht für das Verhältnis zum Akteur, nicht für den Akteur.</li>
</ul>

<h2>5. Was sich gegenüber der ersten Fassung geändert hat</h2>
<ul>
<li><b>E14:</b> Rechtsträger statt Privat/Geschäft als oberste Ebene; Verwendung als Facette mit Anteil und Zeitraum.</li>
<li><b>Drei Schichten (Review K1):</b> Arten, Ontologie, Instanzen getrennt.</li>
<li><b>Ansprüche und Richtung (K2):</b> der alte Topf „Fristen und Pflichten“ ist geteilt in Leistung (Pflicht ↔ Anspruch, mit Schuldner und Gläubiger) und Gestaltungsfrist (Kündigung, Einspruch). Ausgangsrechnung und Erstattung sind jetzt abbildbar.</li>
<li><b>„Beleg für“ aufgeteilt (K3):</b> begründet, ändert, beendet, erfüllt, betrifft.</li>
<li><b>Aufbewahrung (K4):</b> am Dokument abgeleitet aus Dokumenttyp, Verwendung und Laufzeit des Dings, nicht nur aus dem Dokumenttyp.</li>
<li><b>Verhältnisarten (W2, E21):</b> gegliedert nach Gegenstand, Rechtsgrund als Merkmal.</li>
<li><b>Gegenpartei (W3):</b> nur noch Akteurskategorien; Rollen wie „Vermieter“ folgen aus dem Verhältnis.</li>
<li><b>W4:</b> Zeitraum an Dokument, Verhältnis und Vorgang; Bezüge zwischen Dokumenten (ersetzt, Nachtrag zu, Antwort auf).</li>
<li><b>W6:</b> Akteursmerkmale (Gewerbe, umsatzsteuerpflichtig …) lösen Pflichten aus, seit A4 über ein gesetzliches Verhältnis.</li>
<li>Ausweis als Gegenstandsart gestrichen.</li>
</ul>

<h2>6. Annahmen und offene Punkte</h2>
<ul>
<li>Pfadregel (E14): Rechtsträger / Bereich / Ding / Verhältnis am Ding / Jahr oder Monat. Der Bereich folgt aus der Art des Dings.</li>
<li>Gestaltungsfristen sind eine eigene Klasse, keine Pflicht; gemeinsame Oberklasse mit der Leistung ist „Termin“ (E22).</li>
<li>Neue Dinge bekommen ihren Ordner ohne Rückfrage: Jede Art sagt, ob sie einen eigenen Ordner bildet, in welchem Bereich er liegt und welches Merkmal ihn benennt; die Pfadregel ist eine feste Zitierreihenfolge (E23).</li>
<li>Entschieden nach der <a href="simulation.html">Simulation</a>: Belegstapel (E17), Aufbewahrung (E6), Zeitgliederung am Dokumenttyp (E12), dazu E15–E20.</li>
<li>Eine Versicherung liegt bei dem Ding, das sie absichert; die Berufsgenossenschaft steht ohne Beschäftigte unter „Arbeit &amp; Einkommen“ (E21, E34).</li>
<li>Eigentum ist kein Bereich: Ein Ding liegt im Bereich seiner Art; ändert sich die Verwendung, bekommt die Facette einen neuen Zeitraum, der Ordner bleibt (E24).</li>
<li>Vorbilder geprüft (<a href="vorbilder.md">vorbilder.md</a>): Verhältnis, Leistung, Gestaltungsfrist und Gegenstand bleiben Eigenbau; RiC-O, PROV-O und DCTERMS werden verknüpft, schema.org und die E-Rechnung nur verwiesen. Fristen nennen ihr Startereignis (E25).</li>
</ul>
</body></html>
EOF
} > skizze.html

# Simulationsseite: <!--svg:NAME--> wird durch die Grafik ersetzt, <!--count--> durch die Auszählung.
n() { grep -c "<tr class=\"$1\">" simulation.src.html || true; }
count="$(n ok) glatt, $(n ann) mit Annahme, $(n zwei) mit zwei Antworten, $(n luecke) ohne Ergebnis."
while IFS= read -r line; do
  case "$line" in
    '<!--svg:'*) name=${line#<!--svg:}; svg "${name%-->}" ;;
    *'<!--count-->'*) printf '%s\n' "$line" | sed "s|<!--count-->|$count|" ;;
    *) printf '%s\n' "$line" ;;
  esac
done < simulation.src.html > simulation.html
