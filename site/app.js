// Viewer for the SKOS vocabularies; reads data.json produced by tools/build.py.
"use strict";

const UI = {
  de: { title: "DMS-Taxonomie", draft: "Entwurf", version: "Version", search: "Suchen …", download: "Download",
        definition: "Definition", scope: "Abgrenzung", alt: "Synonyme", broader: "Übergeordnet",
        narrower: "Untergeordnet", related: "Verwandt", notation: "Notation", mappings: "Mappings",
        pick: "Wähle links ein Konzept.", none: "Keine Treffer.", kinds: "Klasse",
        ontology: "Ontologie", yes: "Ja", no: "Nein", years: "Jahre", months: "Monate", days: "Tage" },
  en: { title: "DMS Taxonomy", draft: "Draft", version: "Version", search: "Search …", download: "Download",
        definition: "Definition", scope: "Scope note", alt: "Synonyms", broader: "Broader",
        narrower: "Narrower", related: "Related", notation: "Notation", mappings: "Mappings",
        pick: "Pick a concept on the left.", none: "No matches.", kinds: "Class",
        ontology: "Ontology", yes: "Yes", no: "No", years: "years", months: "months", days: "days" },
};

const state = { data: null, lang: localStorage.getItem("lang") || "de", scheme: null, selected: null, query: "" };
const $ = (s) => document.querySelector(s);
const el = (tag, attrs = {}, ...kids) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") e.className = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v);
  }
  for (const k of kids.flat()) if (k != null) e.append(k);
  return e;
};
const t = (key) => UI[state.lang][key];
const pick = (m) => (m && (m[state.lang] ?? m[state.lang === "de" ? "en" : "de"])) || "";
const label = (iri) => pick(state.data.concepts[iri]?.pref) || iri;

function highlight(text) {
  const q = state.query.trim().toLowerCase();
  if (!q) return text;
  const i = text.toLowerCase().indexOf(q);
  if (i < 0) return text;
  return [text.slice(0, i), el("mark", { class: "hit" }, text.slice(i, i + q.length)), text.slice(i + q.length)];
}

function matches(iri) {
  const q = state.query.trim().toLowerCase();
  if (!q) return true;
  const c = state.data.concepts[iri];
  const texts = [...Object.values(c.pref), ...Object.values(c.alt).flat(), ...Object.values(c.definition), ...Object.values(c.scope), c.notation || ""];
  return texts.some((s) => s.toLowerCase().includes(q));
}

function subtreeMatches(iri, memo = new Map()) {
  if (memo.has(iri)) return memo.get(iri);
  const r = matches(iri) || state.data.concepts[iri].narrower.some((n) => subtreeMatches(n, memo));
  memo.set(iri, r);
  return r;
}

function renderTree() {
  const scheme = state.data.schemes.find((s) => s.iri === state.scheme);
  $("#scheme-def").textContent = pick(scheme.definition) + (scheme.version ? ` (${t("version")} ${scheme.version})` : "");
  const tree = $("#tree");
  tree.replaceChildren();
  const memo = new Map();
  const searching = state.query.trim() !== "";
  const path = new Set(ancestors(state.selected));
  const node = (iri) => {
    if (!subtreeMatches(iri, memo)) return null;
    const c = state.data.concepts[iri];
    const kids = c.narrower.map(node).filter(Boolean);
    const open = searching || path.has(iri);
    const li = el("li", { role: "treeitem", "aria-expanded": kids.length ? String(open) : null });
    if (!kids.length) li.removeAttribute("aria-expanded");
    const toggle = el("span", { class: "toggle" }, kids.length ? (open ? "▾" : "▸") : "·");
    const row = el("div", { class: "node", "aria-selected": String(iri === state.selected), tabindex: "0",
      onclick: (ev) => {
        if (ev.target === toggle && kids.length) {
          const isOpen = li.getAttribute("aria-expanded") === "true";
          li.setAttribute("aria-expanded", String(!isOpen));
          toggle.textContent = isOpen ? "▸" : "▾";
        } else select(iri);
      },
      onkeydown: (ev) => { if (ev.key === "Enter") select(iri); } },
      toggle, c.notation ? el("span", { class: "notation" }, c.notation) : null, el("span", {}, highlight(pick(c.pref))));
    li.append(row);
    if (kids.length) li.append(el("ul", { role: "group" }, kids));
    return li;
  };
  const items = scheme.top.map(node).filter(Boolean);
  tree.append(...(items.length ? items : [el("li", { class: "muted" }, t("none"))]));
}

function ancestors(iri) {
  const out = [];
  let cur = iri && state.data.concepts[iri];
  while (cur && cur.broader.length) { out.push(cur.broader[0]); cur = state.data.concepts[cur.broader[0]]; }
  return out;
}

const termLabel = (name) => pick(state.data.terms[name]?.label) || name;

// "P8Y" -> "8 Jahre"; other lexical forms stay as written.
function duration(v) {
  const m = /^P(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)D)?$/.exec(v);
  if (!m) return v;
  return [[m[1], "years"], [m[2], "months"], [m[3], "days"]].filter(([n]) => n).map(([n, u]) => `${n} ${t(u)}`).join(" ");
}

// Value of an ontology property on a concept: concept IRIs become chips, literals plain text.
function propValue(v) {
  if (v.iri) return state.data.concepts[v.iri] ? chips([v.iri])[0] : el("a", { class: "chip", href: v.iri }, v.iri);
  if (v.type?.endsWith("#boolean")) return v.lit === "true" ? t("yes") : t("no");
  if (v.type?.endsWith("#duration")) return duration(v.lit);
  return v.lit;
}

function propRows(c) {
  const out = [];
  for (const [name, values] of Object.entries(c.props || {})) {
    const own = values.filter((v) => !v.lang || v.lang === state.lang);
    const shown = own.length ? own : values.filter((v) => v.lang === (state.lang === "de" ? "en" : "de"));
    if (!shown.length) continue;
    out.push(el("dt", {}, termLabel(name)), el("dd", {}, shown.flatMap((v, i) => [i ? ", " : "", propValue(v)])));
  }
  return out;
}

function chips(iris) {
  return iris.map((i) => el("a", { class: "chip", href: "#" + i, onclick: (e) => { e.preventDefault(); select(i); } }, label(i)));
}

function renderDetail() {
  const d = $("#detail");
  const c = state.selected && state.data.concepts[state.selected];
  if (!c) { d.replaceChildren(el("p", { class: "muted" }, t("pick"))); return; }
  const crumbs = ancestors(state.selected).reverse();
  const rows = [];
  const add = (key, value) => { if (value && (!Array.isArray(value) || value.length)) rows.push(el("dt", {}, t(key)), el("dd", {}, value)); };
  add("definition", pick(c.definition));
  add("scope", pick(c.scope));
  add("alt", (c.alt[state.lang] || []).join(", "));
  add("notation", c.notation);
  add("broader", chips(c.broader));
  add("narrower", chips(c.narrower));
  add("related", chips(c.related));
  for (const [rel, targets] of Object.entries(c.mappings || {})) {
    add("mappings", [rel + ": ", ...targets.map((i) => state.data.concepts[i] ? chips([i])[0] : el("a", { class: "chip", href: i }, i))]);
  }
  if ((c.kinds || []).length) rows.push(el("dt", {}, t("kinds")), el("dd", {}, c.kinds.map((k) => termLabel(k)).join(", ")));
  rows.push(...propRows(c));
  d.replaceChildren(
    el("div", { class: "crumbs" }, crumbs.flatMap((i, n) => [n ? " › " : "", chips([i])[0]])),
    el("h2", {}, pick(c.pref)),
    el("div", { class: "iri" }, state.selected),
    el("dl", {}, rows),
  );
}

function select(iri) {
  const c = state.data.concepts[iri];
  if (!c) return;
  state.selected = iri;
  if (state.scheme !== c.scheme) state.scheme = c.scheme;
  if (location.hash.slice(1) !== iri) history.replaceState(null, "", "#" + iri);
  render();
}

function renderChrome() {
  document.documentElement.lang = state.lang;
  document.querySelectorAll("[data-i18n]").forEach((e) => (e.textContent = t(e.dataset.i18n)));
  document.querySelectorAll("[data-i18n-placeholder]").forEach((e) => (e.placeholder = t(e.dataset.i18nPlaceholder)));
  document.querySelectorAll(".lang button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === state.lang)));
  $("#schemes").replaceChildren(...state.data.schemes.map((s) =>
    el("button", { "aria-current": String(s.iri === state.scheme), onclick: () => { state.scheme = s.iri; state.selected = null; history.replaceState(null, "", "#"); render(); } }, pick(s.pref))));
  $("#downloads").replaceChildren(...state.data.schemes.flatMap((s, i) => [i ? ", " : "", el("a", { href: "vocab/" + s.file }, s.file)]));
  $("#ontology-links").replaceChildren(...state.data.ontologies.flatMap((o, i) => [i ? ", " : "", el("a", { href: "vocab/" + o.file }, o.file)]),
    ", ", el("a", { href: "ontology/" }, t("ontology") + " (HTML)"));
  const versions = [...new Set([...state.data.schemes, ...state.data.ontologies].map((x) => x.version).filter(Boolean))];
  $("#version").textContent = versions.length ? `${t("version")} ${versions.join(", ")}` : "";
}

function render() { renderChrome(); renderTree(); renderDetail(); }

async function init() {
  state.data = await (await fetch("data.json")).json();
  state.scheme = state.data.schemes[0].iri;
  document.querySelectorAll(".lang button").forEach((b) => b.addEventListener("click", () => {
    state.lang = b.dataset.lang; localStorage.setItem("lang", state.lang); render();
  }));
  $("#search").addEventListener("input", (e) => { state.query = e.target.value; renderTree(); });
  const fromHash = () => {
    const hash = decodeURIComponent(location.hash.slice(1));
    // w3id sends <base>ontology#Term here and the browser keeps the fragment: go on to the ontology page.
    if (Object.hasOwn(state.data.terms, hash)) { location.replace("ontology/#" + hash); return; }
    if (state.data.concepts[hash]) select(hash); else render();
  };
  window.addEventListener("hashchange", fromHash);
  fromHash();
}

init();
