# Risk-Calibrated Retention for Persistent Evidence Services

These instructions apply to EvidenceRetention_Artifact.zip from v1.2.0. Paths refer to a clean extraction of the numerical archive. Verify the supplied outer SHA-256 before extraction. Unpack once into a short, empty path. Keep the extracted tree read-only and use a separate writable temp directory. Do not normalize line endings. The four replay studies and the extension use the standard library, without network or an external data source. The supported native configuration is Windows x64, CPython 3.12.15 and SQLite 3.53.1 with the original zlib writer. An incompatible engine may legitimately produce different bytes. Treat it as a replication on another engine, never as an identical snapshot.

## First check and paper tables

Use the complete asset EvidenceRetention_Artifact.zip. A repository checkout alone omits numerical inputs. Disable Python optimization. From the extracted root, choose a new output path outside it.

    python -I -B -X utf8 replay.py verify
    python -I -B -X utf8 example.py --decimal
    python -I -B -X utf8 tables.py ../tables

The first command prints the verified file count. The second checks boundary examples and deliberate failures in scratch space. The third creates 16 CSVs from the underlying records. All three use the standard library. On the reference machine the example took a few seconds and the table calculation about 11 seconds in isolation. Times depend on the host. Start with policies.csv (integer-byte means before display rounding), pairs.csv (left policy minus right for bytes), gaps.csv (fixed and expanded oracle), harm.csv (anonymous ranks), times.csv and original.csv. Read COVERAGE.tsv, PROTOCOL.json, NATIVE.md and docs/Proofs.pdf with these files. Printed fractions are exact. A stale output directory, missing input, changed digest or mismatched trace should stop a run. Extract again from verified bytes rather than rewriting the inventory.

## Extended tests

    python -I -B -X utf8 replay.py quick
    python -I -B -X utf8 replay.py full
    python -I -B -X utf8 replay.py independent
    python -I -B -X utf8 replay.py history
    python -I -B -X utf8 verify_extension.py

Each must exit 0 with PASS or completion of all nested checks. Verify alone uses "replay.py verify". For slower systems set QUAL_WORKERS and REPLAY_JOBS to 1. Allow several GB of RAM, 2 GB scratch and several hours for all checks. No GPU. Use a writable separate area for optional native runs. Check the license of every input first.

## Where to begin

* quick builds a synthetic database and rejects malformed examples, then runs one order per depth and window. full replays 1,536 settings including exact proposals, policy-level qualification and four evaluation plans on each of three static policies. Layout replay with substitute contents checks page counts only. independent uses a second implementation of sample decisions and native receipt summaries. history covers earlier menus, split and targeted designs, transfer and thresholds in the embedded numerical study. See COVERAGE.tsv for the mapping.
* verify_extension runs a second SQL fixture, endpoint and order tests, recomputes treatment arms, per-family transitions, capacity bounds and measured-cost summaries from primitive records. It uses exact integer decisions. Its lattice reduction floors a capital to a multiple of 200/9 only where every queried threshold is 200m/9 for an integer m. Neither a floating result nor MC uncertainty controls admission. Only derived standard errors in the extension may differ by 1e−12 absolute or relative. The underlying files must match their digests exactly.
* results/*.levels.csv contains means and counts. *.paired.csv uses left minus right for bytes saved, and right minus left for added target hits. *.roles.gz has exact identities and fractional mean risk, *.harm.gz and switches.gz retain severe-membership changes by role. *.offers.csv includes rejected proposals. See docs/guide.md. The two retrospective catalogs reuse 128 orders across depths and windows. No pooling across those settings. For SQuAD16 at 214, Path4 costs 5,023,680 mean bytes versus 5,020,032 with additional offers. SalOnly costs 5,002,048. For QASPER16 at 100, Path4 and its expansion cost 1,806,432 and 1,727,232.
* *.bounds.csv checks every archived mask and *.work.csv replays query counts. *.measure.gz is an actual measurement trace. *.perrun.csv joins it with evaluated risks. *.median.csv takes medians within role, *.summary.csv and *.pair.csv compare eight matched roles. Replaying them cannot recreate wall times. Native recomputation with the separate public inputs is described in NATIVE.md.
* The third study in results/conditional.json is a single locally sealed training-frame decision. It requires separate licensed files for a from-source reconstruction. The public input is not a production acquisition channel. Source-level NQ recovery, original log-level timings, operator datasets, controlled data and reviewer materials are outside the offline reconstruction unless explicitly listed in this tree.

The MIT license covers project software only. See LICENSE, NOTICE and DATA_SOURCES.md. Reuse conditions of identifiers, ordinals, linked masks and derived statistics require separate review. Contact the corresponding author listed on the paper for access decisions.
## Optional matched historical study

    python -I -B -X utf8 menu_control.py OUT
    python -I -B -X utf8 src/extra.py OTHER_OUT

Use a new output directory for each command. The first command requires NumPy 2.3.5 and SciPy 1.17.0, installed separately. Allow up to an hour on a desktop. The inputs/history directory contains retrospective numerical inputs, including evaluation vectors and original selections. It uses the exact historical permutation seed domain retained in the code for identity. The driver removes census-sized candidates including aliases by physical hash, recomputes the retained historical references and pricing comparisons on recorded costs, and checks 1,024 paired resamples for each goal. It does not construct new source rosters. For the original NQ half-audit whole-catalog experiment M2.json must give 160533504/125 bytes for the E05-L to Fusion paired saving. The original complement 95% goal has 760 strict bootstrap intervals and the restricted menu has 1,024. Those thresholds are costs per logical mapped request, never actual hiring costs. The second command exercises 24 physical size and order fixtures, competing prefix decisions and 10,752 support perturbations. No real label error rate or operating latency can be inferred.
