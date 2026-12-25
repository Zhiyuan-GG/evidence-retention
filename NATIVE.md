# Reconstruct from separate official inputs

Use unmodified UTF-8 files and absolute paths without shell expansion. OUT is a separate, new directory for each run. Runs are offline. If a check fails, preserve its output and restart only after diagnosing the mismatch. Output can contain restricted source text or records. Do not redistribute.

    python -I -B -X utf8 src/reader_audit.py OUT
    python -I -B -X utf8 src/recover.py SQuAD TRAIN_JSON OUT coverage
    python -I -B -X utf8 src/recover.py QASPER TRAIN_JSON OUT coverage
    python -I -B -X utf8 src/execute.py SQuAD16 TRAIN_JSON OUT 0 Joint
    python -I -B -X utf8 src/execute.py QASPER16 TRAIN_JSON OUT 0 Design
    python -I -B -X utf8 src/new_source.py TRAIN_FILE DOCUMENT_FILE OUT

The first command is self-contained. The same two visible pages can coexist with different coverage of the conjunction {1,2}. Removing the multibyte blocker while retaining a smaller suffix changes the page. The retained reader checks the manifest root and file identity. It exposes ordinary and traversal, not an archive or arbitrary seek.

SQuAD 2.0 train-v2.0.json SHA-256 68dcfbb971bd3e96d5b46c7177b16c1a4e7d4bdef19fb204502738552dede002. Group normalized titles and sort the canonical keys. Use the 14 frozen zero-based exclusions listed in recover.roster. These restore the historical scope, not a prospective sample. Check 428/426 titles and 82,620 positive requests at original paragraph and character coordinates.

QASPER train qasper-train-v0.3.json SHA-256 9458bfe76074a8fa8d1685af02bcc73537aa6d338ad20591dfaff1946bc88bf4. Sort 888 paper IDs by the frozen prefixed digest. Use the last 200 in source-ID order. Retain every qualifying conjunction as specified by the projection. Of 525 positive requests, 86 are outside the text projection and 33 remain unresolved. Only 406 with exact witnesses in 174 papers are scored. The guarantee does not extend to excluded evidence.

Coverage checks the source geometry and losses, selected current decisions, additional all-information offers and matched masks reusing earlier prices. It reuses verified row projections by digest within a call. Use winners for an alternative selection, pilot for the first small subset, or all for every static and requested mask in the two main menus. The latter can take hours. The host stores a scratch database and checks.jsonl records. execute reconstructs one fresh bound-ordered decision from this source at 16 or 32 KiB and role 0..7. Supported policies are Full, E05, W05, Salience, Bitmap, Graph, Path, Design, Short and Joint. It checks every quote against the corresponding trace only after sealing its own result. The local broker parses the entire benchmark for reproducibility. Do not infer acquisition costs from it. It does not use recorded prices to select. Extra availability of labels in the broker is not an access-control system. Each run aborts on an unsupported order.

For ConditionalQA obtain v1_0 train and documents from the official repository at 77bd295952daf415548b3244db10880d3d55cfe0. The expected train and document Git blobs are 7b95c03bb8d0164c38bc345e4c786ab0c3f15b33 and 200464ae6568ee6bf6ce3324485be07d6d678b8a. Both SHA-256 values are in results/conditional.json. Use new_source with those files in that order. It replays one specified order, never searches for a seed and never contacts the provider. Allow at least 1 GB scratch. Expect a 436-document frame, 307 eligible, 745 conditional answers, 1,634,304 bytes for the fixed and expanded choice. Replay of the same records provides no new independent evidence.


## Recover fixed portfolios

    python -I -B -X utf8 src/fixed_menu.py SQuAD TRAIN_JSON
    python -I -B -X utf8 src/fixed_menu.py QASPER TRAIN_JSON

The source adapter takes the original combined file to verify its version and recover the historical projection. Within that projection the ranking and candidate construction use only public record fields. Comparing every alias, order and static mask at both read limits is distinct from verifying the annotations or rebuilding the database. Historical smaller portfolios may include options sized using census information. Never use their results as evidence of a fully source-only path. For the NQ control no raw source reconstruction is supplied.

Original measurement command strings describe the archived run. Use the commands above to reproduce the indicated decisions with local inputs. They do not rerun the original timing schedule. A log of a digest is evidence about the recorded run. A newly checked source database additionally requires the exact reader, correct inputs, codec and engine.
