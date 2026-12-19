#!/usr/bin/env python3
"""Validate the SKOS vocabularies in vocab/ and build the static site in _site/.

Usage: python3 tools/build.py [--check-only]

Checks (build fails on any error):
  - every file parses as Turtle
  - every skos:Concept is in exactly one scheme
  - exactly one skos:prefLabel per language, for each of LANGS; a skos:definition per language, and
    a skos:scopeNote per language for the concepts of vocab/
  - skos:broader / skos:narrower / skos:related point to known concepts
  - top concepts have no broader concept; concepts without broader are top concepts
  - no cycles in the broader hierarchy
  - notations are unique within a scheme
  - every scheme and ontology states dcterms:license and owl:versionInfo (semantic version, equal across files)
  - one file per scheme or ontology, named after the last segment of its IRI (E30)
  - ontology terms have de/en labels and comments, domain and range; no unknown ont: term is used
  - every ont: property is used only on subjects typed with a class of its rdfs:domain; a concept
    carries at most one kind class
  - every item kind states exactly one area, every relationship kind exactly one of ont:appliesTo and
    ont:area (E24, E39); formative deadline kinds, key
    date kinds and retention categories (except rc:permanent) carry duration with start event,
    performance kinds cycle and/or duration with start event (E25), values come from the right
    vocabulary
  - proceeding and term kinds state what they belong to (ont:appliesToRelationship to a relationship kind,
    or ont:appliesTo); every item, relationship, proceeding and term kind has exactly one ont:module (E35)
  - domains and ranges are stated only in vocab/ontology.ttl; vocab/alignment.ttl holds only
    rdfs:subClassOf and rdfs:subPropertyOf
  - instances (only in docs/entwurf/beispiele/) match their kind
  - actor categories and traits (E28, E36): a scheme and the second type of its concepts agree; a category
    has at most one Wikidata skos:closeMatch; an activity trait hangs only on a self-employment relationship,
    an entrepreneur trait only on a legal entity; each trait assignment has one trait and one start, and
    traits of one class never overlap on one holder, dates are xsd:date; ont:forActivity at most one,
    only with business usage and only to a self-employment relationship
  - a household is never party, counterparty, entitled, obligated or owner; a person has one household (E32)
"""
import html
import json
import shutil
import sys
from pathlib import Path

import re
from datetime import date

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.collection import Collection
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS, XSD

ROOT = Path(__file__).resolve().parent.parent
VOCAB = ROOT / "vocab"
SITE_SRC = ROOT / "site"
OUT = ROOT / "_site"
EXAMPLES = ROOT / "docs" / "entwurf" / "beispiele"
BASE = "https://w3id.org/kognio/records/"
ONT = Namespace(BASE + "ontology#")
LANGS = ("de", "en")
# Slugs that cannot name a scheme: they are taken by other files or by site directories (E30).
RESERVED_SLUGS = {"ontology", "alignment", "vocab"}


def labels(g, s, p):
    out = {}
    for o in g.objects(s, p):
        if isinstance(o, Literal):
            out.setdefault(o.language or "", []).append(str(o))
    return out


def first(d):
    return {k: v[0] for k, v in d.items()}


def local(iri):
    return iri[len(BASE):] if iri.startswith(BASE) else iri


def load():
    g = Graph()
    files = sorted(VOCAB.glob("*.ttl"))
    errors = []
    scheme_files = {}
    ontology_files = {}
    for f in files:
        try:
            part = Graph().parse(f, format="turtle")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{f.name}: parse error: {e}")
            continue
        declared = {str(s): ("scheme", scheme_files) for s in part.subjects(RDF.type, SKOS.ConceptScheme)}
        declared.update({str(s): ("ontology", ontology_files) for s in part.subjects(RDF.type, OWL.Ontology)})
        if len(declared) != 1:
            errors.append(f"{f.name}: must declare exactly one skos:ConceptScheme or owl:Ontology, has {len(declared)}")
        for iri, (kind, target) in declared.items():
            slug = iri.rsplit("/", 1)[-1]
            if not iri.startswith(BASE) or slug == "" or "/" in iri[len(BASE):]:
                errors.append(f"{f.name}: {iri} must be {BASE}<slug>")
            elif f.stem != slug:
                errors.append(f"{f.name}: file name must be {slug}.ttl for {local(iri)}")
            if kind == "scheme" and slug in RESERVED_SLUGS:
                errors.append(f"{f.name}: {slug} is reserved and cannot be a scheme slug")
            if kind == "ontology" and slug not in RESERVED_SLUGS:
                errors.append(f"{f.name}: ontology slug must be ontology or alignment")
            target[iri] = f.name
        if f.stem == "alignment":
            heads = set(part.subjects(RDF.type, OWL.Ontology))
            for s_, p_, o_ in part:
                if s_ not in heads and p_ not in (RDFS.subClassOf, RDFS.subPropertyOf):
                    errors.append(f"{f.name}: only rdfs:subClassOf and rdfs:subPropertyOf allowed, "
                                  f"not {local(str(s_))} {p_.n3(part.namespace_manager)}")
        g += part
    return g, scheme_files, ontology_files, errors


# Scheme that the values of a property must come from (E21, E25, E26, E13).
VALUE_SCHEME = {
    ONT.startEvent: "start-event",
    ONT.ground: "legal-ground",
    ONT.usage: "usage",
    ONT.documentType: "doctype",
    ONT.module: "module",
    ONT.trait: "actor-trait",
    ONT.actorCategory: "actor-category",
}
# Schemes whose top concepts are the areas (E1, E24, E39); all others are facets.
AREA_SCHEMES = {"private", "business"}
INSTANCE_CLASSES = (ONT.Actor, ONT.LegalEntity, ONT.Household, ONT.Item, ONT.Relationship, ONT.DatedEvent,
                    ONT.Performance, ONT.FormativeDeadline, ONT.KeyDate, ONT.Proceeding, ONT.Record, ONT.UsageAssignment, ONT.TraitAssignment)
# Instance class -> class of its kind.
KIND_CLASS = {
    ONT.Item: ONT.ItemKind,
    ONT.Relationship: ONT.RelationshipKind,
    ONT.Proceeding: ONT.ProceedingKind,
    ONT.Performance: ONT.PerformanceKind,
    ONT.FormativeDeadline: ONT.FormativeDeadlineKind,
    ONT.KeyDate: ONT.KeyDateKind,
}
DURATION = re.compile(r"^P(?=\d)(\d+Y)?(\d+M)?(\d+D)?$")
# Classes of the kinds; a concept carries at most one of them.
KIND_CLASSES = (ONT.ItemKind, ONT.RelationshipKind, ONT.ProceedingKind, ONT.PerformanceKind,
                ONT.FormativeDeadlineKind, ONT.KeyDateKind, ONT.RetentionCategory,
                ONT.ActorCategory, ONT.ActivityTrait, ONT.EntrepreneurTrait)
# Second type of the concepts of a scheme (E31, E36): scheme slug -> classes of its concepts.
SCHEME_CLASSES = {
    "actor-category": (ONT.ActorCategory,),
    "actor-trait": (ONT.ActivityTrait, ONT.EntrepreneurTrait),
}
WIKIDATA_CLASS = re.compile(r"^http://www\.wikidata\.org/entity/Q\d+$")
EXTERNAL = {RDFS.Resource, RDFS.Literal, SKOS.Concept}


def class_members(g, node):
    """Classes named by a domain or range: the node itself or the members of an owl:unionOf."""
    if isinstance(node, BNode):
        lst = next(g.objects(node, OWL.unionOf), None)
        return list(Collection(g, lst)) if lst is not None else [node]
    return [node]


VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")


def version_errors(g, node, name, what):
    """Exactly one owl:versionInfo, a plain semantic version; feedback entries cite it (docs/feedback.md)."""
    vs = list(g.objects(node, OWL.versionInfo))
    if len(vs) != 1:
        return [f"{name}: {what} needs exactly one owl:versionInfo"]
    v = vs[0]
    if not isinstance(v, Literal) or v.language or v.datatype or not VERSION_RE.fullmatch(str(v)):
        return [f"{name}: owl:versionInfo {str(vs[0])!r} is not a version like 0.1.0"]
    return []


def validate_ontology(g):
    errors = []
    ont_classes = set(g.subjects(RDF.type, OWL.Class))
    props = set(g.subjects(RDF.type, OWL.ObjectProperty)) | set(g.subjects(RDF.type, OWL.DatatypeProperty))
    terms = {t for t in ont_classes | props if str(t).startswith(str(ONT))}
    known_classes = terms & ont_classes | EXTERNAL
    known_ranges = known_classes | {RDF.langString, XSD.boolean, XSD.date, XSD.decimal, XSD.duration, XSD.string}
    for o in sorted(g.subjects(RDF.type, OWL.Ontology)):
        name = local(str(o))
        for lang in LANGS:
            if len([x for x in g.objects(o, RDFS.label) if getattr(x, "language", None) == lang]) != 1:
                errors.append(f"{name}: ontology needs exactly one rdfs:label@{lang}")
        if (o, DCTERMS.license, None) not in g:
            errors.append(f"{name}: ontology needs dcterms:license")
        errors += version_errors(g, o, name, "ontology")
    # Every ont: term in use must be defined (catches typos and dangling links in the alignment file).
    used = {x for t3 in g for x in t3 if isinstance(x, URIRef) and str(x).startswith(str(ONT))}
    for x in sorted(used - terms):
        errors.append(f"ont:{term_name(x)}: used but not defined as class or property in the ontology")
    for t in sorted(terms):
        name = "ont:" + str(t)[len(str(ONT)):]
        for p, what in ((RDFS.label, "rdfs:label"), (RDFS.comment, "rdfs:comment")):
            for lang in LANGS:
                if len([x for x in g.objects(t, p) if getattr(x, "language", None) == lang]) != 1:
                    errors.append(f"{name}: needs exactly one {what}@{lang}")
        if (t, RDFS.isDefinedBy, URIRef(BASE + "ontology")) not in g:
            errors.append(f"{name}: needs rdfs:isDefinedBy rec:ontology")
        for sup in g.objects(t, RDFS.subClassOf):
            if sup not in known_classes and (str(sup).startswith(str(ONT)) or isinstance(sup, BNode)):
                errors.append(f"{name}: rdfs:subClassOf points to unknown class {sup}")
        if t in props:
            for p, allowed in ((RDFS.domain, known_classes), (RDFS.range, known_ranges)):
                values = list(g.objects(t, p))
                if not values:
                    errors.append(f"{name}: needs {p.split('#')[-1]}")
                for v in values:
                    for m in class_members(g, v):
                        if m not in allowed:
                            errors.append(f"{name}: {p.split('#')[-1]} contains unknown {m}")
    # Domains and ranges come only from vocab/ontology.ttl: another file must not add or widen them.
    ontology_file = VOCAB / "ontology.ttl"
    og = Graph().parse(ontology_file, format="turtle") if ontology_file.exists() else Graph()
    for t in sorted(terms):
        for p in (RDFS.domain, RDFS.range):
            if len(set(g.objects(t, p))) > len(set(og.objects(t, p))):
                errors.append(f"ont:{term_name(t)}: {p.split('#')[-1]} may only be stated in vocab/ontology.ttl")
    # Kinds are SKOS concepts.
    for cls in KIND_CLASSES:
        for c in g.subjects(RDF.type, cls):
            if (c, RDF.type, SKOS.Concept) not in g:
                errors.append(f"{local(str(c))}: a {cls.split('#')[-1]} must also be a skos:Concept")

    # Every ont: property is used on a subject typed with a class of its domain (subclasses count),
    # and a concept carries at most one kind class.
    def type_closure(s_):
        seen, stack = set(), list(g.objects(s_, RDF.type))
        while stack:
            t = stack.pop()
            if t not in seen:
                seen.add(t)
                stack.extend(g.objects(t, RDFS.subClassOf))
        return seen

    domains = {p: {m for d in g.objects(p, RDFS.domain) for m in class_members(g, d)} for p in props}
    for p in sorted(p for p in props if p in terms):
        if RDFS.Resource in domains[p]:
            continue
        for s_ in sorted({x for x in g.subjects(p, None) if not isinstance(x, Literal)}, key=str):
            if not domains[p] & type_closure(s_):
                errors.append(f"{local(str(s_))}: ont:{term_name(p)} is used on a subject that is no "
                              f"{' / '.join(term_name(m) for m in sorted(domains[p]))}")
    # A household is an actor but never a party: its members are (E32). A person has one household.
    for h in sorted(g.subjects(RDF.type, ONT.Household), key=str):
        for p in (ONT.party, ONT.counterparty, ONT.entitled, ONT.obligated, ONT.ownedBy):
            for s_ in sorted(g.subjects(p, h), key=str):
                errors.append(f"{local(str(s_))}: ont:{term_name(p)} names household {local(str(h))}; "
                              f"name its members instead (E32)")
    for s_ in sorted(set(g.subjects(ONT.memberOfHousehold, None)), key=str):
        if len(set(g.objects(s_, ONT.memberOfHousehold))) > 1:
            errors.append(f"{local(str(s_))}: belongs to more than one household (E32)")
    for c in sorted(g.subjects(RDF.type, SKOS.Concept)):
        kinds = [k for k in KIND_CLASSES if (c, RDF.type, k) in g]
        if len(kinds) > 1:
            errors.append(f"{local(str(c))}: carries more than one kind class: "
                          f"{', '.join(term_name(k) for k in kinds)}")

    def count(c, p):
        return len(list(g.objects(c, p)))

    def in_scheme(o, slug):
        return (o, SKOS.inScheme, URIRef(BASE + slug)) in g

    def check_area(c, name):
        for a in g.objects(c, ONT.area):
            schemes = {str(x) for x in g.objects(a, SKOS.topConceptOf)}
            if not schemes or any(x[len(BASE):] not in AREA_SCHEMES for x in schemes):
                errors.append(f"{name}: ont:area must be an area (a top concept of a module), not {local(str(a))}")

    # Item kinds (E24, E39): exactly one area.
    for c in sorted(g.subjects(RDF.type, ONT.ItemKind)):
        name = local(str(c))
        if count(c, ONT.area) != 1:
            errors.append(f"{name}: item kind needs exactly one ont:area")
        check_area(c, name)
    # Relationship kinds (E15, E21, E39): legal ground, and either the item kind it belongs to (ont:appliesTo)
    # or its own area (ont:area), exactly one of them.
    for c in sorted(g.subjects(RDF.type, ONT.RelationshipKind)):
        name = local(str(c))
        if count(c, ONT.ground) != 1:
            errors.append(f"{name}: relationship kind needs exactly one ont:ground")
        if count(c, ONT.appliesTo) + count(c, ONT.area) != 1:
            errors.append(f"{name}: relationship kind needs exactly one of ont:appliesTo and ont:area")
        check_area(c, name)
    # Durations, cycles and start events (E25, E26, E29): a deadline (duration) always has a start event; a
    # performance kind may state a cycle, a deadline or both; only a one-off performance kind and rc:permanent
    # (with its narrower concepts) may state none.
    term_kinds = {ONT.FormativeDeadlineKind, ONT.KeyDateKind}
    spans = (ONT.duration, ONT.cycle)
    for c in {x for p in spans + (ONT.startEvent,) for x in g.subjects(p, None)}:
        name = local(str(c))
        n_dur, n_cyc, n_ev = count(c, ONT.duration), count(c, ONT.cycle), count(c, ONT.startEvent)
        perf = (c, RDF.type, ONT.PerformanceKind) in g
        if max(n_dur, n_cyc, n_ev) > 1:
            errors.append(f"{name}: at most one each of ont:duration, ont:cycle and ont:startEvent (E25)")
        elif n_ev and not (n_dur or n_cyc):
            errors.append(f"{name}: has ont:startEvent but no ont:duration"
                          + (" or ont:cycle" if perf else "") + " (E25)")
        elif (n_dur or n_cyc) and not n_ev:
            errors.append(f"{name}: has {'ont:duration' if n_dur else 'ont:cycle'} but no ont:startEvent (E25)")
        for p in spans:
            for d in g.objects(c, p):
                if not (isinstance(d, Literal) and d.datatype == XSD.duration and DURATION.match(str(d))
                        and any(ch in "123456789" for ch in str(d))):
                    errors.append(f"{name}: ont:{term_name(p)} must be a positive xsd:duration, not {d}")
    for cls in term_kinds:
        for c in g.subjects(RDF.type, cls):
            if count(c, ONT.duration) != 1 or count(c, ONT.startEvent) != 1:
                errors.append(f"{local(str(c))}: {cls.split('#')[-1]} needs ont:duration and ont:startEvent (E25)")
    for c in g.subjects(RDF.type, ONT.KeyDateKind):
        if not count(c, ONT.appliesTo):
            errors.append(f"{local(str(c))}: key date kind needs ont:appliesTo (E26)")
    for c, o in g.subject_objects(ONT.appliesTo):
        if (o, RDF.type, ONT.ItemKind) not in g:
            errors.append(f"{local(str(c))}: ont:appliesTo must point to an item kind, not {local(str(o))}")
    # What proceeding and term kinds belong to (E35): a relationship kind (ont:appliesToRelationship) or an
    # item kind (ont:appliesTo).
    for c, o in g.subject_objects(ONT.appliesToRelationship):
        if (o, RDF.type, ONT.RelationshipKind) not in g:
            errors.append(f"{local(str(c))}: ont:appliesToRelationship must point to a relationship kind, "
                          f"not {local(str(o))}")
    place_classes = (ONT.ProceedingKind, ONT.PerformanceKind, ONT.FormativeDeadlineKind, ONT.KeyDateKind)
    for cls in place_classes:
        for c in sorted(g.subjects(RDF.type, cls)):
            if not (count(c, ONT.appliesTo) + count(c, ONT.appliesToRelationship)):
                errors.append(f"{local(str(c))}: {term_name(cls)} needs ont:appliesToRelationship or "
                              "ont:appliesTo (E35)")
    for c in sorted(set(g.subjects(ONT.appliesTo, None)) & set(g.subjects(ONT.appliesToRelationship, None))):
        errors.append(f"{local(str(c))}: states ont:appliesTo or ont:appliesToRelationship, not both (E35)")
    # Module (E35): every kind names exactly one module.
    for cls in (ONT.ItemKind, ONT.RelationshipKind, ONT.ProceedingKind) + place_classes[1:]:
        for c in sorted(g.subjects(RDF.type, cls)):
            if count(c, ONT.module) != 1:
                errors.append(f"{local(str(c))}: kind needs exactly one ont:module (E35)")
    for c in sorted(g.subjects(RDF.type, ONT.RetentionCategory)):
        name = local(str(c))
        if not in_scheme(c, "retention-category"):
            errors.append(f"{name}: retention category must be in rec:retention-category")
        # Duration and start event come together (checked above); neither means "keep permanently",
        # which only rc:permanent and its narrower concepts may state.
        ancestors, stack = {c}, [c]
        while stack:
            x = stack.pop()
            for y in set(g.objects(x, SKOS.broader)) | set(g.subjects(SKOS.narrower, x)):
                if y not in ancestors:
                    ancestors.add(y)
                    stack.append(y)
        permanent = URIRef(BASE + "retention-category/permanent") in ancestors
        if permanent and (count(c, ONT.duration) or count(c, ONT.startEvent)):
            errors.append(f"{name}: rc:permanent and its narrower concepts state neither duration nor start event")
        if not permanent and not count(c, ONT.duration):
            errors.append(f"{name}: retention category needs ont:duration and ont:startEvent; only rc:permanent "
                          "and its narrower concepts may state neither")
        if count(c, ONT.legalBasis) > 1:
            errors.append(f"{name}: retention category has at most one ont:legalBasis")
    for c in g.subjects(SKOS.inScheme, URIRef(BASE + "retention-category")):
        if (c, RDF.type, ONT.RetentionCategory) not in g:
            errors.append(f"{local(str(c))}: concept of rec:retention-category must be an ont:RetentionCategory")
    for c in g.subjects(ONT.suggestedRetentionCategory, None):
        if not ({ONT.RelationshipKind, ONT.PerformanceKind} & set(g.objects(c, RDF.type)) or in_scheme(c, "doctype")):
            errors.append(f"{local(str(c))}: ont:suggestedRetentionCategory only on a document type, "
                          "relationship kind or performance kind")
    for c, o in list(g.subject_objects(ONT.suggestedRetentionCategory)) + list(g.subject_objects(ONT.retentionCategory)):
        if (o, RDF.type, ONT.RetentionCategory) not in g:
            errors.append(f"{local(str(c))}: retention category link must point to an ont:RetentionCategory")
    for p, slug in VALUE_SCHEME.items():
        for s_, o in g.subject_objects(p):
            if not in_scheme(o, slug):
                errors.append(f"{local(str(s_))}: {p.split('#')[-1]} must be a concept of rec:{slug}, not {o}")
    # Instances (only in examples; the public vocabularies hold none, E10).
    for inst_cls, kind_cls in KIND_CLASS.items():
        for i in g.subjects(RDF.type, inst_cls):
            kinds = list(g.objects(i, ONT.kind))
            if len(kinds) != 1 or (kinds[0], RDF.type, kind_cls) not in g:
                errors.append(f"{local(str(i))}: {inst_cls.split('#')[-1]} needs exactly one ont:kind of class {kind_cls.split('#')[-1]}")
    for r in g.subjects(RDF.type, ONT.Record):
        if count(r, ONT.attachedTo) > 1:
            errors.append(f"{local(str(r))}: a record has at most one ont:attachedTo (E11)")
    for u in g.subjects(RDF.type, ONT.UsageAssignment):
        if count(u, ONT.usage) != 1:
            errors.append(f"{local(str(u))}: usage assignment needs exactly one ont:usage")
    errors += validate_actors(g)
    return errors


def validate_actors(g):
    """Actor categories and traits (E28, E36): scheme and second type agree, Wikidata link, where a
    trait hangs, dated assignments that do not overlap, the activity of a business usage."""
    errors = []
    SELF_EMPLOYMENT = URIRef(BASE + "relationship-kind/self-employment")
    BUSINESS = URIRef(BASE + "usage/business")
    for slug, classes in SCHEME_CLASSES.items():
        for c in sorted(g.subjects(SKOS.inScheme, URIRef(BASE + slug))):
            if sum((c, RDF.type, k) in g for k in classes) != 1:
                errors.append(f"{local(str(c))}: concept of rec:{slug} must carry exactly one of "
                              f"{', '.join('ont:' + term_name(k) for k in classes)} (E31, E36)")
        for k in classes:
            for c in sorted(g.subjects(RDF.type, k)):
                if (c, SKOS.inScheme, URIRef(BASE + slug)) not in g:
                    errors.append(f"{local(str(c))}: an ont:{term_name(k)} must be in rec:{slug} (E31, E36)")
    for c in sorted(g.subjects(RDF.type, ONT.ActorCategory)):
        links = list(g.objects(c, SKOS.closeMatch))
        if len(links) > 1:
            errors.append(f"{local(str(c))}: at most one skos:closeMatch (the Wikidata class)")
        for o in links:
            if not isinstance(o, URIRef) or not WIKIDATA_CLASS.match(str(o)):
                errors.append(f"{local(str(c))}: skos:closeMatch must be a Wikidata entity "
                              f"http://www.wikidata.org/entity/Q<number>, not {o}")
    # Trait assignments: one trait, one start; the trait hangs where the law fixes it.
    placed = {}
    for h, a in g.subject_objects(ONT.hasTrait):
        placed.setdefault(a, set()).add(h)
    for a in sorted(g.subjects(RDF.type, ONT.TraitAssignment), key=str):
        name = local(str(a)) if isinstance(a, URIRef) else "trait assignment"
        traits = list(g.objects(a, ONT.trait))
        if len(traits) != 1:
            errors.append(f"{name}: trait assignment needs exactly one ont:trait")
        if len(list(g.objects(a, ONT.validFrom))) != 1:
            errors.append(f"{name}: trait assignment needs exactly one ont:validFrom")
        if len(list(g.objects(a, ONT.validUntil))) > 1:
            errors.append(f"{name}: trait assignment has at most one ont:validUntil")
        if len(placed.get(a, ())) != 1:
            errors.append(f"{name}: trait assignment must hang on exactly one holder via ont:hasTrait")
    # Holder rules and overlap: per holder and trait class, the periods must not overlap.
    periods = {}
    for h, a in g.subject_objects(ONT.hasTrait):
        hname = local(str(h))
        if (a, RDF.type, ONT.TraitAssignment) not in g:
            errors.append(f"{hname}: ont:hasTrait must point to an ont:TraitAssignment, not {local(str(a))} (E36)")
            continue
        traits = list(g.objects(a, ONT.trait))
        if len(traits) != 1:
            continue
        t = traits[0]
        if (t, RDF.type, ONT.ActivityTrait) in g:
            cls = ONT.ActivityTrait
            if (h, RDF.type, ONT.Relationship) not in g or (h, ONT.kind, SELF_EMPLOYMENT) not in g:
                errors.append(f"{hname}: activity trait {local(str(t))} only on a relationship of kind "
                              "rk:self-employment (E36)")
        elif (t, RDF.type, ONT.EntrepreneurTrait) in g:
            cls = ONT.EntrepreneurTrait
            if (h, RDF.type, ONT.LegalEntity) not in g:
                errors.append(f"{hname}: entrepreneur trait {local(str(t))} only on a legal entity (E36)")
        else:
            continue
        start = next(g.objects(a, ONT.validFrom), None)
        end = next(g.objects(a, ONT.validUntil), None)
        bad = [v for v in (start, end) if v is not None
               and not (isinstance(v, Literal) and v.datatype == XSD.date and isinstance(v.toPython(), date))]
        if bad:
            errors.append(f"{hname}: trait {local(str(t))} needs ont:validFrom and ont:validUntil as valid "
                          "xsd:date values (E36)")
            continue
        if start is None:
            continue
        s_ = start.toPython()
        e_ = end.toPython() if end is not None else None
        if e_ is not None and e_ < s_:
            errors.append(f"{hname}: trait {local(str(t))} ends before it starts")
        periods.setdefault((h, cls), []).append((s_, e_, t))
    for (h, cls), items in periods.items():
        items.sort(key=lambda x: x[0])
        for (s1, e1, t1), (s2, e2, t2) in zip(items, items[1:]):
            if e1 is None or e1 >= s2:
                errors.append(f"{local(str(h))}: {local(str(t1))} and {local(str(t2))} overlap in time "
                              f"(ont:{term_name(cls)}, E36)")
    # The activity of a business usage: a self-employment relationship, only for ont:usage business.
    for u in sorted(set(g.subjects(ONT.forActivity, None)), key=str):
        if len(set(g.objects(u, ONT.forActivity))) > 1:
            errors.append(f"{'usage assignment' if isinstance(u, BNode) else local(str(u))}: "
                          "at most one ont:forActivity (E36)")
    for u, o in g.subject_objects(ONT.forActivity):
        if (u, ONT.usage, BUSINESS) not in g:
            errors.append(f"{'usage assignment' if isinstance(u, BNode) else local(str(u))}: "
                          "ont:forActivity only with usage use:business (E19, E36)")
        if (o, ONT.kind, SELF_EMPLOYMENT) not in g:
            errors.append(f"{local(str(o))}: ont:forActivity must point to a relationship of kind "
                          "rk:self-employment (E36)")
    return errors


def validate(g):
    errors = []
    concepts = set(g.subjects(RDF.type, SKOS.Concept))
    schemes = set(g.subjects(RDF.type, SKOS.ConceptScheme))
    for s in sorted(schemes):
        pl = labels(g, s, SKOS.prefLabel)
        for lang in LANGS:
            if len(pl.get(lang, [])) != 1:
                errors.append(f"{local(s)}: scheme needs exactly one prefLabel@{lang}")
        if (s, DCTERMS.license, None) not in g:
            errors.append(f"{local(s)}: scheme needs dcterms:license")
        errors += version_errors(g, s, local(s), "scheme")
    versions = {str(v) for n in schemes | set(g.subjects(RDF.type, OWL.Ontology)) for v in g.objects(n, OWL.versionInfo)}
    if len(versions) > 1:
        errors.append(f"schemes and ontologies carry different versions: {', '.join(sorted(versions))} (one release, one version)")
    for c in sorted(concepts):
        name = local(str(c))
        sch = set(g.objects(c, SKOS.inScheme))
        if len(sch) != 1 or not sch <= schemes:
            errors.append(f"{name}: must be in exactly one known scheme, has {len(sch)}")
        pl = labels(g, c, SKOS.prefLabel)
        for lang in LANGS:
            if len(pl.get(lang, [])) != 1:
                errors.append(f"{name}: needs exactly one prefLabel@{lang}")
        required = [SKOS.definition] + ([SKOS.scopeNote] if str(c).startswith(BASE) else [])
        for p in required:
            have = labels(g, c, p)
            for lang in LANGS:
                if not have.get(lang):
                    errors.append(f"{name}: needs {p.split('#')[-1]}@{lang}")
        for p in (SKOS.broader, SKOS.narrower, SKOS.related):
            for o in g.objects(c, p):
                if o not in concepts:
                    errors.append(f"{name}: {p.split('#')[-1]} points to unknown {o}")
        top = set(g.objects(c, SKOS.topConceptOf)) | {
            s for s in g.subjects(SKOS.hasTopConcept, c)
        }
        broader = set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c))
        if top and broader:
            errors.append(f"{name}: top concept must not have a broader concept")
        if not top and not broader:
            errors.append(f"{name}: neither top concept nor has a broader concept")
        for t in top:
            if (t, SKOS.hasTopConcept, c) not in g or (c, SKOS.topConceptOf, t) not in g:
                errors.append(f"{name}: hasTopConcept and topConceptOf must both be stated")
    # cycles
    parents = {c: set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c)) for c in concepts}
    for c in concepts:
        seen, stack = set(), list(parents[c])
        while stack:
            p = stack.pop()
            if p == c:
                errors.append(f"{local(str(c))}: cycle in broader hierarchy")
                break
            if p not in seen:
                seen.add(p)
                stack.extend(parents.get(p, ()))
    # notations
    seen = {}
    for c in concepts:
        for n in g.objects(c, SKOS.notation):
            key = (next(iter(g.objects(c, SKOS.inScheme)), None), str(n))
            if key in seen:
                errors.append(f"{local(str(c))}: notation {n} also used by {local(str(seen[key]))}")
            seen[key] = c
    return errors + validate_ontology(g)


def term_name(iri):
    return str(iri)[len(str(ONT)):]


def prop_value(o):
    if isinstance(o, Literal):
        return {"lit": str(o), "lang": o.language, "type": str(o.datatype) if o.datatype else None}
    return {"iri": str(o)}


def concept_props(g, c):
    """Values of the ontology properties on a concept, for the viewer, grouped by property."""
    out = {}
    for p, o in g.predicate_objects(c):
        if str(p).startswith(str(ONT)):
            out.setdefault(term_name(p), []).append(prop_value(o))
    for k in out:
        out[k].sort(key=lambda v: (v.get("lang") or "", v.get("lit") or v.get("iri")))
    return out


def concept_kinds(g, c):
    return sorted(term_name(t) for t in g.objects(c, RDF.type) if str(t).startswith(str(ONT)))


def ontology_terms(g):
    """Labels and comments of the ontology classes and properties, keyed by local name."""
    terms = {}
    for t in set(g.subjects(RDF.type, OWL.Class)) | set(g.subjects(RDF.type, OWL.ObjectProperty)) | set(
            g.subjects(RDF.type, OWL.DatatypeProperty)):
        if not str(t).startswith(str(ONT)):
            continue
        terms[term_name(t)] = {
            "label": first(labels(g, t, RDFS.label)),
            "comment": first(labels(g, t, RDFS.comment)),
        }
    return terms


def no_instances(g):
    """The public vocabularies hold only kinds and terms, never concrete things (E10)."""
    return [f"{local(str(s))}: instance of ont:{term_name(c)} not allowed in vocab/ (E10)"
            for c in INSTANCE_CLASSES for s in g.subjects(RDF.type, c)]


def to_data(g, scheme_files, ontology_files):
    concepts = {}
    for c in g.subjects(RDF.type, SKOS.Concept):
        broader = set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c))
        narrower = set(g.objects(c, SKOS.narrower)) | set(g.subjects(SKOS.broader, c))
        related = set(g.objects(c, SKOS.related)) | set(g.subjects(SKOS.related, c))
        concepts[str(c)] = {
            "scheme": str(next(iter(g.objects(c, SKOS.inScheme)))),
            "notation": next((str(n) for n in g.objects(c, SKOS.notation)), None),
            "pref": first(labels(g, c, SKOS.prefLabel)),
            "alt": labels(g, c, SKOS.altLabel),
            "definition": first(labels(g, c, SKOS.definition)),
            "scope": first(labels(g, c, SKOS.scopeNote)),
            "broader": sorted(map(str, broader)),
            "narrower": sorted(map(str, narrower)),
            "related": sorted(map(str, related)),
            "kinds": concept_kinds(g, c),
            "props": concept_props(g, c),
            "mappings": {
                p.split("#")[-1]: sorted(map(str, g.objects(c, p)))
                for p in (SKOS.exactMatch, SKOS.closeMatch, SKOS.broadMatch, SKOS.narrowMatch, SKOS.relatedMatch)
                if any(True for _ in g.objects(c, p))
            },
        }
    order = lambda iri: (concepts[iri]["notation"] or "~", concepts[iri]["pref"].get("de", iri))  # noqa: E731
    for c in concepts.values():
        c["narrower"].sort(key=order)
    schemes = []
    for s in g.subjects(RDF.type, SKOS.ConceptScheme):
        schemes.append({
            "iri": str(s),
            "pref": first(labels(g, s, SKOS.prefLabel)),
            "definition": first(labels(g, s, SKOS.definition)),
            "top": sorted((str(t) for t in g.objects(s, SKOS.hasTopConcept)), key=order),
            "file": scheme_files.get(str(s)),
            "version": str(next(iter(g.objects(s, OWL.versionInfo)), "")),
        })
    schemes.sort(key=lambda s: (s["iri"] != BASE + "private", s["iri"]))
    ontologies = [{"iri": iri, "file": f, "version": str(next(iter(g.objects(URIRef(iri), OWL.versionInfo)), ""))} for iri, f in sorted(ontology_files.items())]
    return {"base": BASE, "langs": list(LANGS), "schemes": schemes, "concepts": concepts,
            "ontologies": ontologies, "terms": ontology_terms(g)}


CONCEPT_PAGE = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}style.css">
<link rel="alternate" type="text/turtle" href="{root}vocab/{file}">
</head><body class="concept-page"><main>
<p class="iri">{iri}</p>
<h1>{title_de} <span class="en">/ {title_en}</span></h1>
<p>{def_de}</p><p class="en">{def_en}</p>
<p><a href="{root}#{iri}">Im Viewer öffnen / open in viewer</a></p>
</main></body></html>
"""


ONTOLOGY_PAGE = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ontologie der Ablage / Records Ontology</title>
<link rel="stylesheet" href="../style.css">
<link rel="alternate" type="text/turtle" href="../vocab/ontology.ttl">
</head><body class="concept-page ontology-page"><main>
<p class="iri">{iri}</p>
<h1>{title_de} <span class="en">/ {title_en}</span></h1>
<p>{comment_de}</p><p class="en">{comment_en}</p>
<p><a href="../">Viewer</a> · <a href="../vocab/ontology.ttl">ontology.ttl</a> ·
<a href="../vocab/alignment.ttl">alignment.ttl</a></p>
<h2 id="classes">Klassen / Classes</h2>
{classes}
<h2 id="properties">Eigenschaften / Properties</h2>
{properties}
</main></body></html>
"""


def ref(g, node, e):
    """Link to a class of this ontology, plain text for everything else."""
    if isinstance(node, BNode):
        return " | ".join(ref(g, m, e) for m in class_members(g, node))
    n = str(node)
    if n.startswith(str(ONT)):
        return f'<a href="#{e(term_name(node))}">{e(term_name(node))}</a>'
    return e(n.replace(str(XSD), "xsd:").replace(str(SKOS), "skos:").replace(str(RDFS), "rdfs:")
             .replace(str(RDF), "rdf:"))


def term_section(g, t, e, kind):
    name = term_name(t)
    lab, com = first(labels(g, t, RDFS.label)), first(labels(g, t, RDFS.comment))
    rows = []
    if kind == "class":
        for sup in sorted(g.objects(t, RDFS.subClassOf)):
            rows.append(("Oberklasse / superclass", ref(g, sup, e)))
        subs = sorted(term_name(x) for x in g.subjects(RDFS.subClassOf, t) if str(x).startswith(str(ONT)))
        if subs:
            rows.append(("Unterklassen / subclasses", ", ".join(f'<a href="#{e(x)}">{e(x)}</a>' for x in subs)))
        used = sorted(term_name(x) for x in g.subjects(RDFS.domain, None)
                      if any(t in class_members(g, d) for d in g.objects(x, RDFS.domain)))
        if used:
            rows.append(("Eigenschaften / properties", ", ".join(f'<a href="#{e(x)}">{e(x)}</a>' for x in used)))
    else:
        rows.append(("Domäne / domain", " | ".join(ref(g, d, e) for d in g.objects(t, RDFS.domain))))
        rows.append(("Wertebereich / range", " | ".join(ref(g, r, e) for r in g.objects(t, RDFS.range))))
        if (t, RDF.type, OWL.FunctionalProperty) in g:
            rows.append(("Hinweis / note", "höchstens ein Wert / at most one value"))
    ext = [(p, o) for p, o in g.predicate_objects(t)
           if p in (RDFS.subClassOf, RDFS.subPropertyOf) and not str(o).startswith(str(ONT))
           and not isinstance(o, BNode) and o != SKOS.Concept and o not in (RDFS.Resource,)]
    for p, o in ext:
        if p == RDFS.subClassOf and kind == "class" and (t, p, o) in g and (o == SKOS.Concept):
            continue
        rows.append((f"Alignment ({p.split('#')[-1]})", f'<a href="{e(str(o))}">{e(str(o))}</a>'))
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
    return (f'<section id="{e(name)}"><h3><a href="#{e(name)}">{e(name)}</a> '
            f'<span class="en">{e(lab.get("de", ""))} / {e(lab.get("en", ""))}</span></h3>'
            f'<p>{e(com.get("de", ""))}</p><p class="en">{e(com.get("en", ""))}</p><dl>{dl}</dl></section>')


def build_ontology_page(g):
    e = html.escape
    o = URIRef(BASE + "ontology")
    names = lambda types: sorted(  # noqa: E731
        {t for ty in types for t in g.subjects(RDF.type, ty) if str(t).startswith(str(ONT))}, key=term_name)
    classes = "\n".join(term_section(g, t, e, "class") for t in names([OWL.Class]))
    props = "\n".join(term_section(g, t, e, "property") for t in names([OWL.ObjectProperty, OWL.DatatypeProperty]))
    lab, com = first(labels(g, o, RDFS.label)), first(labels(g, o, RDFS.comment))
    target = OUT / "ontology"
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(ONTOLOGY_PAGE.format(
        iri=e(str(o)) + "#", title_de=e(lab.get("de", "")), title_en=e(lab.get("en", "")),
        comment_de=e(com.get("de", "")), comment_en=e(com.get("en", "")), classes=classes, properties=props),
        encoding="utf-8")


def build(g, scheme_files, ontology_files):
    data = to_data(g, scheme_files, ontology_files)
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SITE_SRC, OUT)
    (OUT / "vocab").mkdir()
    for f in sorted(VOCAB.glob("*.ttl")):
        shutil.copy(f, OUT / "vocab" / f.name)
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    build_ontology_page(g)
    by_scheme_file = {s["iri"]: s["file"] for s in data["schemes"]}
    # One page per concept at its IRI path, as target for w3id redirects.
    for iri, c in data["concepts"].items():
        if not iri.startswith(BASE):
            continue
        rel = iri[len(BASE):]
        target = OUT / rel / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        root = "../" * (rel.count("/") + 1)
        e = html.escape
        target.write_text(CONCEPT_PAGE.format(
            title=e(c["pref"].get("de", rel)), title_de=e(c["pref"].get("de", "")),
            title_en=e(c["pref"].get("en", "")), def_de=e(c["definition"].get("de", "")),
            def_en=e(c["definition"].get("en", "")), iri=e(iri), root=root,
            file=e(by_scheme_file.get(c["scheme"]) or ""),
        ), encoding="utf-8")
    return data


def check_examples(g):
    """Validate each example file together with the vocabularies; the vocabularies alone are clean."""
    errors = []
    for f in sorted(EXAMPLES.glob("*.ttl")) if EXAMPLES.exists() else []:
        try:
            part = Graph().parse(f, format="turtle")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{f.name}: parse error: {e}")
            continue
        errors += [f"{f.name}: {m}" for m in validate(g + part)]
    return errors


def main():
    g, scheme_files, ontology_files, errors = load()
    if not errors:
        errors = validate(g) + no_instances(g) or check_examples(g)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)
    n_c = len(set(g.subjects(RDF.type, SKOS.Concept)))
    n_s = len(set(g.subjects(RDF.type, SKOS.ConceptScheme)))
    n_o = len(set(g.subjects(RDF.type, OWL.Ontology)))
    print(f"OK: {n_s} schemes, {n_o} ontologies, {n_c} concepts")
    if "--check-only" not in sys.argv:
        build(g, scheme_files, ontology_files)
        print(f"Site written to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
