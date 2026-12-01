#!/usr/bin/env python3
"""backlog_shape_timing v1.0.0 -- the seconds each shape takes on a register, in one process (Lineage 36, story CT-S3).

The full check of a register judges every shape against the whole graph. When it takes long, the time is rarely spread evenly: on 2026-11-29 three
shapes of 836 took more than the other 833 together. This tool names them. It reads the vocabulary, the data file(s) and the shapes exactly as
they are, runs pyshacl once with its rules, and times every top-level shape; a shape that passes the limit is stopped, listed as stopped and
counted at the limit, so one runaway query cannot hide the rest.

  backlog_shape_timing.py --out TIMES.tsv [--limit 90] [--over 30] [--total 300] [--shapes FILE] [--tbox FILE] DATA.ttl [DATA.ttl ...]

The table is written slowest first: shape, seconds, and "stopped" for a shape that reached the limit. It is a measurement, not a verdict on the
data: nothing here says whether the register conforms.
Exit 0; with --over or --total, exit 1 when a shape takes more than --over seconds or all together take more than --total (the check a story or a
gate can run); exit 2 when nothing could be measured.
"""
import argparse, glob, os, re, signal, sys, time

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
sv = lambda p: [int(x) for x in re.findall(r"_v(\d+)_(\d+)_(\d+)\.", p)[0]]
latest = lambda d, stem: sorted(glob.glob(os.path.join(PKG, d, stem + "_v*.ttl")), key=sv)[-1]


class Stopped(Exception): pass


def main(argv):
    ap = argparse.ArgumentParser(description="Seconds per shape on a register, in one process.")
    ap.add_argument("data", nargs="+"); ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=90); ap.add_argument("--over", type=float); ap.add_argument("--total", type=float)
    ap.add_argument("--shapes"); ap.add_argument("--tbox")
    a = ap.parse_args(argv)
    try:
        import rdflib, pyshacl
        from pyshacl.shape import Shape
    except ImportError:
        print("rdflib and pyshacl are required"); return 2
    shapes = a.shapes or latest("02-shacl-safeguards", "backlog_shacl"); tbox = a.tbox or latest("01-ontologies", "backlog_tbox")
    for p in [shapes, tbox] + a.data:
        if not os.path.isfile(p): print("no such file: " + p); return 2
    memo = sorted(glob.glob(os.path.join(HERE, "backlog_sparql_memo_v*.py")), key=sv)      # measured as the validator runs: with its query memo and its order of patterns
    if memo:
        import importlib.util
        sp = importlib.util.spec_from_file_location("backlog_sparql_memo", memo[-1]); mm = importlib.util.module_from_spec(sp); sp.loader.exec_module(mm); mm.install()
    g = rdflib.Graph(); t0 = time.time()
    for p in [tbox] + a.data: g.parse(p)
    load = time.time() - t0
    times, stopped, depth, ov = {}, set(), [0], Shape.validate

    def onalarm(*_): raise Stopped()
    signal.signal(signal.SIGALRM, onalarm)

    def val(self, executor, target_graph, focus=None, _evaluation_path=None):
        top = depth[0] == 0; depth[0] += 1; t = time.time()
        if top: signal.alarm(a.limit)
        try:
            return ov(self, executor, target_graph, focus, _evaluation_path)
        except Stopped:
            if not top: raise
            stopped.add(str(self.node)); return (True, [])
        finally:
            depth[0] -= 1
            if top:
                signal.alarm(0); times[str(self.node)] = times.get(str(self.node), 0) + time.time() - t
    Shape.validate = val
    try:
        pyshacl.validate(g, shacl_graph=shapes, shacl_graph_format="turtle", advanced=True)
    finally:
        Shape.validate = ov
    if not times: print("no shape was judged; nothing was measured"); return 2
    total = sum(times.values()); rows = sorted(times.items(), key=lambda kv: -kv[1])
    with open(a.out, "w") as f:
        f.write("# shapes %s\n# data %s\n# load_seconds\t%.1f\n# shapes_judged\t%d\n# total_seconds\t%.1f\n# stopped_at_%ds\t%d\n" % (os.path.basename(shapes), " ".join(os.path.basename(p) for p in a.data), load, len(rows), total, a.limit, len(stopped)))
        for k, v in rows: f.write("%s\t%.1f%s\n" % (k.rsplit("#", 1)[-1], v, "\tstopped" if k in stopped else ""))
    slow = [(k.rsplit("#", 1)[-1], v) for k, v in rows if a.over is not None and v > a.over]
    print("%d shapes, %.0f s in all, %d stopped at %d s; slowest: %s" % (len(rows), total, len(stopped), a.limit, ", ".join("%s %.0f s" % (k.rsplit("#", 1)[-1], v) for k, v in rows[:3])))
    if slow or (a.total is not None and total > a.total) or (stopped and (a.over is not None or a.total is not None)):
        print("OVER: %d shape(s) above %s s; total %.0f s against %s" % (len(slow), a.over, total, a.total)); return 1
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--deps"]: sys.exit(0)
    sys.exit(main(sys.argv[1:]))
