#!/usr/bin/env python3
"""backlog_sparql_memo v1.1.0 -- parse each SPARQL query text once per process, and order its patterns from the checked record outward.

v1.1.0 (Lineage 36, story CT-S3, measured 2026-11-29): THE ORDER OF THE PATTERNS. rdflib orders the triple patterns of a query when it translates the text, before it
knows that pyshacl will bind $this to the record being checked. It therefore starts with the patterns that have the fewest variables, which in a shape are the ones that
name no record at all (every package, every lineage that adopts a rule set), and multiplies them together for each checked record: one shape (an iteration plans items of
two packages) took 27 seconds per iteration, more than 35 minutes for the register, and three shapes took longer than the other 833 together. install() now replaces that
ordering with one that counts $this as bound and takes the patterns one at a time: at each step the pattern expected to match the fewest triples, from the counts of
the graph being checked (triples, different subjects and different objects per predicate, members per class), measured once per process. The order of the patterns of a basic graph pattern does not change its solutions (it is a set, SPARQL 1.1 section 18.2.2.5); the probe shows
equal results with the order on and off. BACKLOG_SPARQL_ORDER=0 keeps rdflib's own order.
AN EMPTY LEFT SIDE ENDS A JOIN. rdflib evaluates both sides of a join in full before it combines them, so a shape whose first group finds nothing for a record (the
record is not of the kind the rule is about) still pays for the second group, which in the rules of the agent rule set is a scan of every adopter. The join of nothing
with anything is nothing: install() makes the join return at once when its left side is empty. The same switch turns it off.

v1.0.0 (G99, cold-run analysis 2026-10-08): parse each query text once per process, not once per focus node.

MEASURED. pyshacl runs every SPARQL constraint once per focus node, and rdflib parses and translates the query text again on every call (about 20 ms each). On one
validation of the live register (355 shapes, 783 query executions): 21.6 s in total, 16.1 s of it in rdflib's parser and 3.0 s in its translator; evaluating the queries
took about 0.2 s. With the parsed query kept and reused, the same validation takes 3.8 s. The negative fixture went from 333 s to 22 s. The results were compared
result for result (focus node, constraint component, message, severity, value) on three fixtures and are identical.

WHAT THIS DOES. It wraps rdflib.Graph.query: a query given as TEXT is prepared once (rdflib.plugins.sparql.prepareQuery, with the same prefixes) and the prepared query
is run with the same initial bindings every time. A parsed query holds no data and no bindings, so nothing leaks between focus nodes or graphs; the probe shows it.
It changes no verdict and no result. BACKLOG_SPARQL_MEMO=0 turns it off (that is how the probe proves equality).
Importers: call install() once; it is idempotent. The tools that import it name this file in their cache keys (OE rule R9).
"""
import os

_state = {"on": False, "orig": None, "cache": {}, "prepared": 0, "calls": 0, "orig_order": None}


def _measure(graph):
    """How many triples each predicate has, with how many different subjects and objects, and how many members each class has: what the order is chosen from."""
    from rdflib import RDF
    cnt, subj, obj, cls = {}, {}, {}, {}
    for s_, p_, o_ in graph.triples((None, None, None)):
        cnt[p_] = cnt.get(p_, 0) + 1
        subj.setdefault(p_, set()).add(s_); obj.setdefault(p_, set()).add(o_)
        if p_ == RDF.type: cls[o_] = cls.get(o_, 0) + 1
    _state["stats"] = (cnt, dict((k, len(v)) for k, v in subj.items()), dict((k, len(v)) for k, v in obj.items()), cls, len(graph))


def _order_from_this(patterns):
    """The patterns of one basic graph pattern, ordered from the checked record outward: at each step the pattern expected to match the fewest triples, given what
    is bound by then ($this from the start). Same set of patterns, same solutions; only the order is chosen."""
    from rdflib import Variable, BNode, RDF, URIRef
    isvar = lambda c: isinstance(c, (Variable, BNode))
    cnt, ds, do, cls, _n = _state.get("stats") or ({}, {}, {}, {}, 0)
    rest = list(enumerate(patterns)); known = {Variable("this")}; out = []

    def expected(t):
        s_, p_, o_ = t
        sb, ob = (not isvar(s_)) or s_ in known, (not isvar(o_)) or o_ in known
        if not isinstance(p_, URIRef) or not cnt:                      # a variable or a path as predicate, or nothing measured: bound positions decide
            return (1.0 if sb and ob else 50.0 if sb else 500.0 if ob else 100000.0)
        n = cnt.get(p_, 0)
        if n == 0: return 0.0                                           # nothing matches: the whole pattern is empty, so find that out first
        if sb and ob: return 1.0
        if sb: return n / max(ds.get(p_, 1), 1)
        if ob: return float(cls.get(o_, 0)) if (p_ == RDF.type and not isvar(o_)) else n / max(do.get(p_, 1), 1)
        return float(n)
    while rest:
        rest.sort(key=lambda it: (expected(it[1]), it[0]))
        _i, t = rest.pop(0); out.append(t)
        known.update(c for c in t if isvar(c))
    return out


def install():
    if os.environ.get("BACKLOG_SPARQL_MEMO") == "0":
        return False
    if _state["on"]:
        return True
    import rdflib
    from rdflib.plugins.sparql import prepareQuery
    orig = rdflib.Graph.query
    cache = _state["cache"]

    def query(self, query_object, processor="sparql", result="sparql", initNs=None, initBindings=None, use_store_provided=True, **kwargs):
        if isinstance(query_object, str) and processor == "sparql":
            _state["calls"] += 1
            if os.environ.get("BACKLOG_SPARQL_ORDER") != "0" and (_state.get("stats") is None or len(self) > _state["stats"][4] * 1.2):
                _measure(self)                                          # once per graph that is clearly larger than the one measured before
            key = (query_object, tuple(sorted((str(a), str(b)) for a, b in initNs.items())) if initNs else None)
            prepared = cache.get(key)
            if prepared is None:
                prepared = cache[key] = prepareQuery(query_object, initNs=initNs)
                _state["prepared"] += 1
            query_object, initNs = prepared, None
        return orig(self, query_object, processor, result, initNs, initBindings, use_store_provided, **kwargs)

    _state["orig"] = orig
    rdflib.Graph.query = query
    if os.environ.get("BACKLOG_SPARQL_ORDER") != "0":
        from rdflib.plugins.sparql import algebra
        _state["orig_order"] = algebra.reorderTriples
        algebra.reorderTriples = _order_from_this
        from rdflib.plugins.sparql import evaluate
        _state["orig_join"] = evaluate.evalJoin

        def evalJoin(ctx, join):
            if join.lazy:
                return evaluate.evalLazyJoin(ctx, join)
            a = list(evaluate.evalPart(ctx, join.p1))
            if not a:
                return iter(())
            return evaluate._join(a, set(evaluate.evalPart(ctx, join.p2)))
        evaluate.evalJoin = evalJoin
    _state["on"] = True
    return True


def uninstall():
    if _state["on"]:
        import rdflib
        rdflib.Graph.query = _state["orig"]
        if _state["orig_order"] is not None:
            from rdflib.plugins.sparql import algebra
            algebra.reorderTriples = _state["orig_order"]; _state["orig_order"] = None
            from rdflib.plugins.sparql import evaluate
            evaluate.evalJoin = _state.pop("orig_join")
        _state.update(on=False, orig=None)
        _state["cache"].clear()


def stats():
    return {"queries_run": _state["calls"], "texts_prepared": _state["prepared"]}
