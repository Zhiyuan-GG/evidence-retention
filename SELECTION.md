# Replaying retention choices

This companion to *Risk-Calibrated Retention for Persistent Evidence Services* reconstructs decisions from the [v1.2.0 numerical archive](https://github.com/Zhiyuan-GG/evidence-retention/releases/tag/v1.2.0). It uses the Python standard library and does not import any modules from the archive. Use CPython 3.12 with assertions enabled. Put the numerical ZIP beside this script. Choose an unused output directory.

```sh
python -I -B -X utf8 replay_selection.py EvidenceRetention_Artifact.zip replay-output
```

The script validates the archive hash and the inventory, checks each input it reads, and compares all five regenerated CSV files with the reference hashes encoded in the script. It also accepts the root of an extracted artifact. In that mode it checks the inventory and consumed inputs only. Each run should end with `PASS`. An error or mismatched digest invalidates the run.

## What the replay measures

An audit order identifies a permutation within a catalog. The same orders recur across depths and read limits. These are paired, retrospective comparisons. The script takes fixed-path decisions, proposals, encoded lengths and measured prices as inputs. It recomputes structural eligibility at half depth and replays physical selection over the supplied domains at all three depths. Repeating the replay yields no new source annotations, wall times or deployments.

| CSV | Unit | What to check |
| --- | --- | --- |
| `risks_half16.csv` | One half-catalog audit at 16 KiB | Invert the exact count test, check structural membership, and use full labels for evaluation. D is mean loss and severe counts use the inclusive half-loss threshold. |
| `policies.csv` | One policy per catalog at half depth, 16 KiB | Mean K is the fraction of eligible families with severe loss. Positive policy-minus-expanded bytes favor the expansion. O0 and O1 are full-information safe minima in their respective menus. |
| `choices.csv` | Catalog, read limit, depth, order and policy | Compare each certified pricing rule with exhaustive minimization by (file bytes, key). Counts include Full and all mandatory quotes. The first-challenger heuristic has no certificate. |
| `summary.csv` | One setting and either the first 8 or all 128 orders | The smaller group is nested in the larger one. Only the first eight half-depth orders have matched native traces here. |
| `conditional.csv` | One distinct measured size in the sealed ConditionalQA case | Count distinct masks at each price before applying the risk filter. |

## Reading the results

- At 16 KiB, consider the same half-catalog audits, added quotes and count interval. Restoring the prespecified statistical tests to the structural-only rule (`Splus`) saves 77,024 bytes on average on SQuAD, with 110 strict improvements. All 128 QASPER winners already qualify by structure alone.
- Expanding Path-4 saves 3,648 bytes on average on SQuAD and 79,200 on QASPER. The SQuAD gains occur in 16 audits with 327 newly severe family occurrences across 24 distinct families. Aggregate risk limits leave room for concentrated harm. The QASPER expansion lowers the safe menu minimum by 50,432 bytes on average.
- For the first eight half-catalog orders at 16 KiB, the payload and ordered bounds give 14.5 versus 2 builds on SQuAD and 21.375 versus 2 on QASPER for Path-4. Across all 128, the corresponding figures are 10.359375 versus 2 and 21.640625 versus 2. The payload plan follows the ordered schedule. The capacity diagnostic uses its own order.
- In the ConditionalQA case, 12 of the 123 priced masks tie at the minimum. Even before risk filtering, none reaches the specified 5% saving relative to Full. This statement applies only to the priced menu.

For the primary numerical suite, run the commands in the main archive. Consult its LICENSE, NOTICE and DATA_SOURCES.md for attribution and reuse conditions. The source code here is covered by the project code license. The reference files report derived numerical results.
