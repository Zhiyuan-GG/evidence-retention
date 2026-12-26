"""Boundary checks for the published SQLite pricing formula, separate from timings."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from types import SimpleNamespace

PIN = "2026-05-05 10:34:17 c88b22011a54b4f6fbd149e9f8e4de77658ce58143a1af0e3785e4e6475127e9"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def route(layout, order, payload):
    """Illustrative conservative dispatch on recipe facts known before candidate builds."""
    if layout and order:
        return "Ordered"
    if layout:
        return "Capacity"
    if payload:
        return "Payload"
    return "Build"


def test(ex, ddl, n, target, reverse=False):
    # Ten-byte TEXT key. With a BLOB in this range, the header uses four bytes.
    ids = [str(n-i).zfill(10) for i in range(n)]
    body = target - 14
    require(58 <= body <= 8185, "Expected a two-byte BLOB serial type")
    # Exercise both sides of a rowid width transition in one leaf stream.
    lens = [2 + i % 13 for i in range(n)]
    lens[-3:] = [body] * 3
    s = SimpleNamespace(ids=ids, schema=ddl)
    plan = route(True, not reverse, True)
    if plan == "Ordered":
        *_, lower = ex.bound(s, lens)
    else:
        desc = dict(schema=ddl, page=4096, key=[10]*n)
        lower = ex.ph.estimate(desc, lens)[1]
    # At 8153 the local part is 4061, so exactly one overflow page is needed.
    expected_overflow = 3 * {4060: 0, 4061: 0, 4062: 1, 8153: 1, 8154: 2}[target]
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA page_size=4096")
        db.execute("PRAGMA encoding='UTF-8'")
        for sql in ddl:
            db.execute(sql)
        inputs = list(zip(ids, lens))
        if reverse:
            inputs.reverse()
        db.executemany("INSERT INTO sources VALUES(?,zeroblob(?))", inputs)
        db.execute("INSERT INTO metadata VALUES('version','1')")
        db.commit()
        db.execute("VACUUM")
        require(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "Integrity")
        require(db.execute("PRAGMA encoding").fetchone()[0] == "UTF-8", "Encoding")
        require(db.serialize()[16:21] == bytes([16, 0, 1, 1, 0]), "Page header")
        rows = db.execute("SELECT rowid,* FROM sources ORDER BY rowid")
        require([(i,k,len(b)) for i,k,b in rows] == [(i,k,v) for i,(k,v) in enumerate(inputs,1)],
                "Row layout mismatch")
        actual = db.execute("PRAGMA page_count").fetchone()[0]
        overflow = db.execute("SELECT count(*) FROM dbstat WHERE name='sources' AND pagetype='overflow'").fetchone()[0]
        require(expected_overflow == overflow, ("Overflow", target, overflow))
        require(lower <= actual, ("Invalid lower bound", n, target, lower, actual))
    return dict(rows=n, payload=target, plan=plan, lower=lower, actual=actual, overflow=overflow)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.artifact.resolve() / "src"))
    import execute as ex
    with closing(sqlite3.connect(":memory:")) as db:
        sid = db.execute("SELECT sqlite_source_id()").fetchone()[0]
        require(sid == PIN, "Run with SQLite 3.53.1, as documented in README")
        opts = {x[0] for x in db.execute("PRAGMA compile_options")}
        require("OMIT_XFER_OPT" not in opts and "ENABLE_DBSTAT_VTAB" in opts, "Transfer/dbstat")
    require(route(False, True, True) == "Payload" and route(False, False, False) == "Build", "Fallback")
    rows = []
    for name, ddl in zip(["SQuAD", "QASPER"], ex.ph.schemas, strict=True):
        for n in (127, 128, 129, 16383, 16384, 16385):
            for target in (4060, 4061, 4062, 8153, 8154):
                rows.append(dict(schema=name, **test(ex, ddl, n, target)))
        rows.append(dict(schema=name, **test(ex, ddl, 129, 4062, reverse=True)))
    print(json.dumps(dict(sqlite=sqlite3.sqlite_version, source_id=sid, results=rows), indent=2))


if __name__ == "__main__":
    main()
