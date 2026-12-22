# Risk-Calibrated Retention for Persistent Evidence Services

Numerical reproducibility package · Version 1.0.1

The package includes analysis code, derived numerical inputs, exact test cases and recorded measurements. The full command recomputes the registered numerical checks and two manuscript tables. It needs no GPU, credentials, network access after dependency installation or external dataset downloads.

## Download the numerical artifact

**[Download EvidenceRetention_Artifact_v1.0.1.zip](https://github.com/Zhiyuan-GG/evidence-retention/releases/download/v1.0.1/EvidenceRetention_Artifact_v1.0.1.zip)** (42.2 MiB) · [Versioned release](https://github.com/Zhiyuan-GG/evidence-retention/releases/tag/v1.0.1)

Use the named ZIP under **Assets**. GitHub also generates source archives of this landing page. Only the attached numerical package includes the programs and inputs needed for verification.

SHA-256 for the release attachment

```text
ef76e384394185273aa35ee006c96f01db10375f0f76576d829780e3d1753e25
```

## Run from a clean directory

Use 64-bit Python 3.12 on Linux. Keep the ZIP next to the extracted directory. Create the virtual environment and write all results **outside** that directory. The verifier compares every extracted file with the manifest, including nested archives. Extra files, editor backups, or text conversions can cause a failure.

```sh
unzip EvidenceRetention_Artifact_v1.0.1.zip -d retention
python3.12 -m venv .venv
.venv/bin/python -m pip install -r retention/requirements.txt
.venv/bin/python -I -B -X utf8 retention/run.py --archive EvidenceRetention_Artifact_v1.0.1.zip
```

With the dependencies installed, the last line runs the whole numerical suite. To use a different name for the results, append `--out new-directory`. The path must be unused. To verify an extracted copy without the original ZIP, omit `--archive`. This skips the comparison against the outer ZIP. Inner archive checks still run.

For a short test using only the Python standard library, run the following command after extraction.

```sh
python3.12 -I -B -X utf8 retention/run.py --quick
```

The short test checks the outer manifest, exact contract examples and the threshold table derived from the supplied summary. It writes to `retention-quick/`. Only the full command reruns the underlying numerical workflows.

## Interpret the results

A successful full run exits with status zero and creates `retention-results/CURRENT_PAPER_CHECK.json`. Look for `status` equal to `PASS`, 23 entries in `uplift_claims`, and 10 checks with 213 assertions in `inherited_closure`. The assertions cover selected numerical statements. They do not measure statistical independence or establish all claims of the paper. The machine, versions, elapsed time and command logs are recorded locally. Timing varies by machine. For failures, read the log for the failing step, correct the cause, then retry with a fresh output directory.

| Paper result | File under retention-results/ | What to inspect |
| --- | --- | --- |
| Structural budgets | WP_A_CONTRACT_PROOF/contract-proof.json | Exact cases and the worked example. The severe budget changes from 3/4 to −1/4. |
| Contract sensitivity | WP_B_CONTRACT/report.json and uplift_threshold_rows.tex | The report checks the paired decisions. The generated rows give means in decimal kB for the three severe limits. |
| Matched proposals | closure-check/WP_A_ATTRIBUTION/paired.csv and closure-check/closure_attribution_rows.tex | 96 SQuAD and 72 QASPER pairs. The four columns are separate comparisons. |
| Fixed-mask codec sensitivity | WP_C_PHYSICAL/recipe_recount.json | Six workpoints with held masks and recorded physical prices. |
| Risk calculations and prior measurements | closure-check/CURRENT_PAPER_CHECK.json | The step log links the exact synthetic checks, Monte Carlo trials and historical checks. |

For example, at the default severe limit of 0.05, the Fusion savings in the contract sensitivity table are 557.6 kB for SQuAD and 75.7 kB for QASPER. In the separate matched comparison, the Guide column gives 15.4 and 0.4 kB respectively. The two tables use different comparisons.

## Scope and access

The original physical runs built and read SQLite copies. This package checks recorded sizes, identities and comparisons. The field `native_catalogs_rebuilt` is false by design. The full command does not run a fresh native build, regenerate the original annotations, or repeat historical hardware timings. Rebuilding from sources requires the corresponding versioned text snapshots, annotation packets, witness maps, build recipes and authorized environment. The package omits the underlying text, private witness packets, protected cohorts and SQLite databases. The script entry point above is self-contained for the numerical checks. Some historical scripts describe the original data collection and require those additional inputs.

The paper describes the underlying datasets and evaluation protocols. Dataset references include [SQuAD 2.0](https://rajpurkar.github.io/SQuAD-explorer/) (Rajpurkar et al., 2018), [QASPER](https://aclanthology.org/2021.naacl-main.365/) (Dasigi et al., 2021), and [Natural Questions](https://aclanthology.org/Q19-1026/) (Kwiatkowski et al., 2019). Consult the corresponding providers for source data and terms. No rights in third-party source corpora are granted by this package.

## File integrity and provenance

`SHA256_MANIFEST.json` lists every other file in the extracted artifact. `RELEASE.json` records the source package digests and packaging changes. The internal labels Uplift, Closure and P30 identify successive sets of checks. The verifier opens their archives automatically. All CSV data, recorded resource counters and numerical checks are preserved. The witness example contains only the original numerical fields and snapshot digests used by its checker. The legacy slide checks and pre-rendered diagrams are excluded. An internal ranking function has a descriptive name and three private filenames have stable aliases in the historical inventory. The digests of those external files remain unchanged. Earlier regression reports describe earlier package versions. Use the manifests and registries bundled here to verify this distribution.

## License scope

The MIT license in [LICENSE-CODE](LICENSE-CODE) applies only to original project Python source files in this package, including those in the nested archives. Data, measurement records, manuscript tables, third-party material and other files are outside that code grant. See [DATA_SOURCES.md](DATA_SOURCES.md) for dataset attribution, transformations and applicable source terms.
