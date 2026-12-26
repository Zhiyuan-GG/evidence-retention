# Risk-Calibrated Retention for Persistent Evidence Services

A replica can reproduce every ordinary read and still omit a passage needed to verify a previous answer. This repository lets you check how a publisher can use one random audit to select a smaller SQLite replica under limits on mean and severe evidence loss.

**[Download the v1.2.0 numerical artifact](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.2.0/EvidenceRetention_Artifact.zip)** (100.2 MiB) · [SHA-256](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.2.0/EvidenceRetention_Artifact.zip.sha256) · [All release files](https://github.com/Zhiyuan-GG/evidence-retention/releases/tag/v1.2.0)

The named ZIP contains the implementation, records, numerical inputs and proofs. GitHub's automatic source archives contain the repository files only. The numerical archive retains its original build wording to preserve its exact bytes. The release tag and detached checksum identify the published version.

## Reproduce the paper tables

Use 64-bit CPython 3.12 with assertions enabled. Download the ZIP and checksum to an empty directory. The commands below use the standard library and run offline. Keep outputs outside the extracted tree.

```sh
sha256sum -c EvidenceRetention_Artifact.zip.sha256
python -m zipfile -e EvidenceRetention_Artifact.zip retention
cd retention
python -I -B -X utf8 replay.py verify
python -I -B -X utf8 example.py --decimal
python -I -B -X utf8 tables.py ../tables
```

Expect 368 verified files and 16 regenerated CSVs. On Windows, use `Get-FileHash .\EvidenceRetention_Artifact.zip -Algorithm SHA256` and compare the result with the checksum file. The expected SHA-256 is `c9635f98987b438a14f47dc04ef8526851dc62af7738d32e7392547929ffc381`.

| Question | Where to look |
| --- | --- |
| What allows reuse of one audit after proposing new masks? | [Derivations](Proofs.pdf), `example.py --decimal` and `PROTOCOL.json` |
| Which policies satisfy both risk limits? | `policies.csv`, `pairs.csv`, `gaps.csv` and `harm.csv` in the regenerated tables |
| How many builds are necessary to certify the selected copy? | `measured.csv`, `pricing.csv` and `times.csv` for the recorded comparisons, plus the [selection replay](SELECTION.md) |
| What can be checked without licensed text? | [Result index](PAPER.tsv), [coverage](COVERAGE.tsv), [commands](RUN.md) and [source reconstruction](NATIVE.md) |

## Check selection independently

[Download SelectionAnalysis.zip](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.2.0/SelectionAnalysis.zip) · [SHA-256](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.2.0/SelectionAnalysis.zip.sha256) · [Script](replay_selection.py) · [Methods and expected outputs](SELECTION.md)

From the directory containing both ZIPs, run the following commands.

```sh
sha256sum -c SelectionAnalysis.zip.sha256
python -m zipfile -e SelectionAnalysis.zip analysis
python -I -B -X utf8 analysis/replay_selection.py EvidenceRetention_Artifact.zip replay-output
```

The companion checks five CSVs against reference digests. It reconstructs structural qualification, safe menu minima and the effects of alternative page bounds from archived inputs. It takes the fixed-path statistical decisions as given. The 128-order replay reuses the same catalogs as the main study. Only eight paired half-catalog orders per setting have measured execution traces for these comparisons.

## Check QASPER exclusions and SQLite page bounds

These checks use the unchanged v1.2.0 numerical artifact. The scripts and reference outputs are in this repository. See the [reproduction guide](DIAGNOSTICS.md) for input hashes, the SQLite build and commands to compare both JSON files.

| Question | Script and reference result | What to expect |
| --- | --- | --- |
| How sensitive are file sizes to excluded QASPER requests? | [Python](qasper_scope.py) · [JSON](qasper_scope.json) | With the original decisions fixed, restoring projected text in all 87 affected papers reduces the mean saving from 79,200 to 60,000 bytes. Path-4+3 still uses less space than Path-4 in all 128 pairs. |
| Does the page bound hold at rowid and overflow boundaries? | [Python](layout_bound.py) · [JSON](layout_bound.json) | All 60 Ordered bounds hold. Two reversed insertion schedules select Capacity before construction. |

The SQLite test uses synthetic rows. Rebuilding QASPER files also requires the v0.3 training data. Only 406 of 525 positive requests enter the risk calculation. The restoration check measures file size and leaves the other 119 requests outside the guarantee.

## Interpreting the comparisons

At a 16 KiB read limit, expanding the four fixed paths reduced mean file size by 79,200 bytes on QASPER. Of this reduction, 50,432 bytes came from improving the best safe price available in the original menu. On SQuAD the expansion saved 3,648 bytes on average, while a single fixed salience order used 17,984 fewer bytes than the expansion. Aggregate risk control allows concentrated loss. The [selection notes](SELECTION.md) report the affected families and the separate ConditionalQA result.

Replaying a trace checks recorded choices and measurements. Rebuilding original files requires separately obtained inputs. Replaying elapsed times cannot establish performance on another host. The MIT [code license](LICENSE-CODE) covers original project software. See [data sources and terms](DATA_SOURCES.md) for attribution and restrictions on numerical derivatives. The archive contains a separate NOTICE describing scope and AI assistance.

## Versions

- The [additional diagnostics](DIAGNOSTICS.md) are distributed separately from the tagged archives. Record the repository commit alongside v1.2.0 when citing these checks.
- [v1.2.0](https://github.com/Zhiyuan-GG/evidence-retention/releases/tag/v1.2.0) covers reader limits, risk certification, design controls, SQLite pricing, the sealed ConditionalQA example and the independent selection replay.
- [v1.0.1](https://github.com/Zhiyuan-GG/evidence-retention/releases/tag/v1.0.1) preserves the earlier portfolio, audit and goal-sweep analyses. Its [original instructions](https://github.com/Zhiyuan-GG/evidence-retention/blob/v1.0.1/README.md) and [numerical ZIP](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.0.1/EvidenceRetention_Artifact_v1.0.1.zip) remain versioned separately.
