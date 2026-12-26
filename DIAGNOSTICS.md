# QASPER exclusions and SQLite page bounds

These two checks accompany *Risk-Calibrated Retention for Persistent Evidence Services*. Each uses the [v1.2.0 numerical archive](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.2.0/EvidenceRetention_Artifact.zip). The archive and its inventory stay unchanged. Run the commands from this repository, with the extracted archive and generated files in a separate directory.

| Paper result | Run | Compare with | Additional input |
| --- | --- | --- | --- |
| Ordered page bound, §4.2 | [layout_bound.py](layout_bound.py) | [layout_bound.json](layout_bound.json) | Synthetic rows only |
| QASPER matching and restoration, §§5 and 6.2 | [qasper_scope.py](qasper_scope.py) | [qasper_scope.json](qasper_scope.json) | QASPER v0.3 training file |

## Prepare the inputs

Download the numerical archive above and the [SQLite 3.53.1 amalgamation](https://www.sqlite.org/2026/sqlite-amalgamation-3530100.zip) into one input directory. For the QASPER check, also obtain the [QASPER v0.3 train/dev archive](https://qasper-dataset.s3.us-west-2.amazonaws.com/qasper-train-dev-v0.3.tgz) under the applicable [data terms](DATA_SOURCES.md). The repository contains only aggregate results and synthetic cases for these checks. It does not distribute source articles or individual annotations.

The reference environment is Linux x86-64, CPython 3.13.5 with a dynamically linked SQLite library, and zlib 1.3.1. The commands use Bash, GCC, GNU coreutils and tar. Keep assertions enabled. Set `inputs` to the absolute path of the input directory and run the blocks in the same shell. Use a clean checkout with LF line endings for byte comparisons.

```bash
set -eu
inputs=/absolute/path/to/inputs
work=$(mktemp -d)
sha256sum -c diagnostics.sha256
(
  cd "$inputs"
  sha256sum -c <<'HASHES'
c9635f98987b438a14f47dc04ef8526851dc62af7738d32e7392547929ffc381  EvidenceRetention_Artifact.zip
36ad6e7f38540a3b21a2ac36340833f0a9e426bc1c752751c3ba669466827eae  sqlite-amalgamation-3530100.zip
HASHES
)
python3.13 -m zipfile -e "$inputs/EvidenceRetention_Artifact.zip" "$work/retention"
python3.13 -m zipfile -e "$inputs/sqlite-amalgamation-3530100.zip" "$work"
python3.13 -I -B "$work/retention/replay.py" verify
gcc -DSQLITE_ENABLE_DBSTAT_VTAB -O1 -shared -fPIC \
  "$work/sqlite-amalgamation-3530100/sqlite3.c" -o "$work/libsqlite3.so.0" -ldl -lpthread -lm
```

## Check SQLite without source text

```bash
LD_LIBRARY_PATH="$work" python3.13 -I -B layout_bound.py "$work/retention" > "$work/layout_bound.json"
diff -u layout_bound.json "$work/layout_bound.json"
```

The script checks the SQLite source ID and requires DBSTAT, transfer optimization and serialization. If the source ID check fails, verify that Python loads the library built above. A successful comparison prints no differences.

## Rebuild the QASPER comparisons

```bash
(
  cd "$inputs"
  echo 'a28fdf966db827bcee3d873107d6b6669864fb7ca8fbf73a192f5e39191bdb5a  qasper-train-dev-v0.3.tgz' | sha256sum -c -
  tar -xOzf qasper-train-dev-v0.3.tgz qasper-train-v0.3.json > "$work/qasper-train-v0.3.json"
)
LD_LIBRARY_PATH="$work" python3.13 -I -B qasper_scope.py \
  "$work/retention" "$work/qasper-train-v0.3.json" > "$work/qasper_scope.json"
diff -u qasper_scope.json "$work/qasper_scope.json"
```

The script verifies the training member against SHA-256 `9458bfe76074a8fa8d1685af02bcc73537aa6d338ad20591dfaff1946bc88bf4`. It writes a roster summary to standard error and JSON to standard output. The expected summary ends in `QASPER 200 174 406 119`. Keep the temporary directory private because it contains a copy of the training file. Remove it after comparison. These checks do not rerun the timing experiments.

## Interpreting the QASPER results

Reproduce the source-only selection order over all 888 training keys. For the 200 selected papers, label a question positive if it has an answerable annotation. There are no answerability or yes/no conflicts among these positives. A projectable annotation has a nonempty list of nonblank text snippets with no `FLOAT SELECTED` marker. An exact alternative matches every snippet to a unique whole text record. A request needs one such alternative. Compare the witness sets with the original projection and check the Core loss fractions for all eligible papers against the archived facts.

| Scope | Requests | Distinct papers | Records beyond Core in those papers at 16 KiB |
| --- | ---: | ---: | ---: |
| Any positive | 525 | 192 | 3,568 |
| Projectable | 439 | 178 | 3,399 |
| Verified | 406 | 174 | 3,372 |
| Outside projection | 86 | 62 | 1,085 |
| Projectable but unmatched | 33 | 28 | 560 |
| Either exclusion | 119 | 87 | 1,598 |

The two exclusion classes are disjoint at the request level and overlap in three papers. Among the 87 affected papers, 18 have no verified request. The multipart proxy is the minimum number of annotated snippets across projectable alternatives before the matching test. This minimum exceeds one in 25 of the 33 unmatched requests and 116 of the 406 verified requests. It measures annotation structure. It does not establish how much unavailable evidence a reader would actually need.

QASPER16 has 3,692 records beyond Core across all 200 papers. Retaining all projected text in the 87 affected papers leaves 2,094 such records elsewhere. To check the physical effect, reuse the 128 paired half-catalog decisions in `QASPER16.sealed.gz`, including ties. For each selected mask, undo all deletions in the indicated papers and retain the original choices elsewhere. The key `outside_only` means applying just that restoration rule, including papers in both groups. The same convention applies to `unresolved_only`.

| Restore projected text in | Mean Path-4 bytes | Mean Path-4+3 bytes | Difference in bytes | Positive differences |
| --- | ---: | ---: | ---: | ---: |
| No additional papers | 1,806,432 | 1,727,232 | 79,200 | 128/128 |
| 62 with out-of-scope requests | 1,851,488 | 1,786,848 | 64,640 | 128/128 |
| 28 with unmatched requests | 1,837,824 | 1,765,216 | 72,608 | 128/128 |
| All 87 affected papers | 1,882,880 | 1,822,880 | 60,000 | 128/128 |

The writer builds 535 distinct files. All 136 distinct originals including Full match the stored database size, application size and database digest. A second implementation reconstructs the layouts of 534 distinct paired states from archived encoded lengths with substitute BLOBs. It matches all file sizes. The rows are descriptive sensitivity checks under the original choices. No policy is rerun on a different population. Restoring projected text does not recover missing figures, infer labels for unmatched requests, or certify the 119 exclusions. The 79,200-byte comparison uses Path-4 as its baseline. The 50,432-byte improvement over the safe minimum of the original menu uses complete information for that comparator. See the [selection replay](SELECTION.md) for the decomposition.

## Interpreting the SQLite results

Use the published executor's ordered page bound with both source schemas. The two-dimensional test grid uses payload lengths 4,060, 4,061, 4,062, 8,153, and 8,154 bytes for the last three rows in each table, and row counts 127, 128, 129, 16,383, 16,384, and 16,385. The test checks row correspondence after vacuuming, integrity, header, encoding, overflow-page counts from `dbstat`, and lower bound versus actual page count. In two more cases an intentionally reversed insertion schedule triggers the order-independent bound before construction. The local test dispatcher also checks route selection for missing layout information.

The relevant routines in SQLite 3.53.1 are `sqlite3RunVacuum` and `xferOptimization`. The indexed matching-schema transfer branch copies rowids with `OP_Rowid`. SQLite's [VACUUM documentation](https://www.sqlite.org/lang_vacuum.html) allows rowid changes in general. The tests check examples under explicit preconditions. They cannot certify skipped files, other writers or other engine versions. The fallback dispatch in this diagnostic is separate from the archived executables and timing records.
