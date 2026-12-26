"""Recreate the QASPER audit population and the descriptive exclusion check."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

TRAIN = "9458bfe76074a8fa8d1685af02bcc73537aa6d338ad20591dfaff1946bc88bf4"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def read(path):
    return json.loads(gzip.decompress(path.read_bytes()))


def independent_price(spec, lengths):
    """Layout-only cross-check. Neither source text nor the original writer is used here."""
    from contextlib import closing
    import sqlite3
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA page_size=4096")
        for stmt in spec["schema"]:
            db.execute(stmt)
        db.executemany("INSERT INTO sources VALUES(?,zeroblob(?))",
                       ((str(i).zfill(k), v) for i, (k, v) in enumerate(zip(spec["key"], lengths, strict=True))))
        k, v = spec["meta"]
        db.execute("INSERT INTO metadata VALUES(?,?)", ("k"*k, "x"*v))
        db.commit()
        db.execute("VACUUM")
        return db.execute("PRAGMA page_count").fetchone()[0] * 4096


def guarded_prices(artifact, train, menu, groups):
    """Hold the selected masks fixed, then restore complete projected papers."""
    import contextlib
    import sqlite3
    import tempfile
    import zlib
    import recover

    with contextlib.redirect_stdout(sys.stderr):
        docs, _ = recover.roster("QASPER", train)
    folder = artifact / "02_MATCHED"
    selected = [r for r in read(folder / "QASPER16.sealed.gz") if r["n"] == 100]
    require(sorted(r["i"] for r in selected) == list(range(128)), "Audit coverage")
    selected.sort(key=lambda r: r["i"])
    asks = read(folder / "QASPER16.asks.gz")
    prices = (read(artifact / "numeric/legacy/QASPER16/price.gz")["z"]
              | read(artifact / "numeric/QASPER16/other.gz") | read(folder / "QASPER16.paid.gz"))
    col = ("LTT4", "Path+W")
    ids = {name: {i for i, k in group} for name, group in groups.items()}
    full_key = menu["labels"]["Full"]
    original = {r["win"][a] for a in col for r in selected} | {full_key}
    layout = read(artifact / "numeric/QASPER16/lengths.gz")
    cache, memo, repriced = {}, {}, {}
    compared = set()
    summary = {}
    with tempfile.TemporaryDirectory() as td:
        def rebuild(g):
            key = recover.m.sha(recover.m.encode(sorted(g.items())))
            if key not in repriced:
                repriced[key] = recover.price("QASPER", docs, g, Path(td), menu, key, cache, memo)
            return key, repriced[key]

        def state(key):
            if key in menu["states"]:
                return {int(i): v for i, v in menu["states"][key].items()}
            return {i: list(range(menu["cores"][i])) for i in asks[key]}

        for key in sorted(original):
            j, actual = rebuild(state(key))
            require(j == key and actual == prices[key], "Original mask, database, application or digest")
        for name, protect in {"original": set(), **ids}.items():
            pairs = []
            deletions = []
            for r in selected:
                sizes, counts = [], []
                for a in col:
                    g = {i: v for i, v in state(r["win"][a]).items() if i not in protect}
                    j, price = rebuild(g)
                    if j not in compared:
                        lengths = list(layout["full"])
                        alt = layout["alternate"].get(r["win"][a], {})
                        for i in g:
                            lengths[i] = alt.get(str(i), layout["core"][i])
                        require(independent_price(layout, lengths) == price[0], "Length-only cross-check")
                        compared.add(j)
                    sizes.append(price[0])
                    counts.append(sum(menu["lengths"][i] - len(keep) for i, keep in g.items()))
                pairs.append(sizes)
                deletions.append(counts)
            diff = [a-b for a, b in pairs]
            summary[name] = dict(papers_restored=len(protect), means_bytes=[sum(v)/128 for v in zip(*pairs)],
                                 mean_records_deleted=[sum(v)/128 for v in zip(*deletions)],
                                 mean_gap_bytes=sum(diff)/128, min_gap_bytes=min(diff), max_gap_bytes=max(diff),
                                 cheaper=sum(d>0 for d in diff), tied=diff.count(0), larger=sum(d<0 for d in diff))
    require(summary["original"]["means_bytes"] == [1806432, 1727232], "Table 3")
    return dict(sqlite=sqlite3.sqlite_version, zlib=zlib.ZLIB_RUNTIME_VERSION, builds=len(repriced),
                length_only_checks=len(compared), distinct_originals_including_full=len(original), full_bytes=repriced[full_key][0],
                policy_order=["Path-4", "Path-4+3"], pairs=128, scenarios=summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path, help="Unpacked evidence-retention release with src/ and numeric/")
    parser.add_argument("train", type=Path, help="qasper-train-v0.3.json")
    args = parser.parse_args()
    sys.path.insert(0, str(args.artifact.resolve() / "src"))
    import projection
    raw = args.train.read_bytes()
    require(sha256(raw).hexdigest() == TRAIN, "Expected QASPER v0.3 training file")
    data = json.loads(raw)
    require(len(data) == 888, "Training set")
    keys = sorted(data, key=lambda k: sha256(("qasper_prequery_v1:" + k).encode()).hexdigest())
    roster = sorted(keys[688:])
    folder = args.artifact / "numeric/legacy/QASPER16"
    menu, facts = (read(folder / name) for name in ("menu.gz", "facts.gz"))
    require((menu["k"], menu["M"]) == (16, len(roster)), "Roster")
    out = defaultdict(list)
    family_loss = {}
    core_misses = 0
    for i, key in enumerate(roster):
        paper = data[key]
        records = [paper["abstract"]] + [p for sec in paper["full_text"] for p in sec["paragraphs"]]
        require(len(records) == menu["lengths"][i], "Source lengths")
        core = set(range(menu["cores"][i]))
        index = defaultdict(list)
        for k, text in enumerate(records):
            index[text].append(k)
        matched = {}
        for j, question in enumerate(paper["qas"]):
            replies = [a["answer"] for a in question["answers"]]
            pos = [a for a in replies if not a["unanswerable"]]
            if not pos:
                continue
            require(len(pos) == len(replies) and len({a["yes_no"] for a in pos} - {None}) <= 1,
                    "Unexpected answerability or yes/no conflict")
            alts = [a["evidence"] for a in pos]
            usable = [a for a in alts if a and all(t.strip() and not t.startswith("FLOAT SELECTED") for t in a)]
            if not usable:
                tag = "float" if any(t.startswith("FLOAT SELECTED") for a in alts for t in a) else "empty_or_blank"
                out[tag].append((i, None))
                continue
            # Use the same definition of annotation length on both sides of the exact-match filter.
            shortest = min(map(len, usable))
            verified = {frozenset(index[t][0] for t in a) for a in usable if all(len(index[t]) == 1 for t in a)}
            if verified:
                matched[j] = verified
                out["verified"].append((i, shortest))
            else:
                out["unresolved"].append((i, shortest))
        _, rr = projection.source_for(paper)
        original = projection.inspect_questions(paper, rr, core, Counter(), Counter())
        require(matched == {j: set(a) for j, a in original}, "Witness sets")
        if matched:
            lost = sum(all(not w <= core for w in a) for a in matched.values())
            core_misses += lost
            family_loss[str(i)] = str(Fraction(lost, len(matched)))
    require(facts["x"] == family_loss and len(family_loss) == facts["P"], "Family-level Core losses")
    tail = [n-c for n, c in zip(menu["lengths"], menu["cores"], strict=True)]
    eligible = {int(i) for i in family_loss}
    outside = out["empty_or_blank"] + out["float"]
    projected = out["verified"] + out["unresolved"]
    excluded = outside + out["unresolved"]

    def summarize(rows):
        ids = {i for i, _ in rows}
        ans = dict(requests=len(rows), papers=len(ids), papers_without_verified=len(ids - eligible),
                   beyond_core_in_these_papers=sum(tail[i] for i in ids))
        if all(k is not None for _, k in rows):
            ans["all_projectable_alternatives_multipart"] = sum(k > 1 for _, k in rows)
        return ans

    result = dict(train_sha256=TRAIN, catalog_papers=len(roster), read_limit_KiB=menu["k"],
                  beyond_core=sum(tail), core_misses_verified=core_misses,
                  positive=summarize(projected + outside), projectable=summarize(projected),
                  outside=summarize(outside), excluded=summarize(excluded),
                  beyond_core_if_papers_with_any_exclusion_are_protected=sum(tail) - summarize(excluded)["beyond_core_in_these_papers"],
                  **{k: summarize(rows) for k, rows in out.items()})
    result["repricing"] = guarded_prices(args.artifact, args.train, menu,
        {"outside_only": outside, "unresolved_only": out["unresolved"], "union": excluded})
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
