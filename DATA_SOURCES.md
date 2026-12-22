# Data sources and scope of use

This package accompanies *Risk-Calibrated Retention for Persistent Evidence Services*. It contains analysis programs, test fixtures, numerical decisions, scores and measurement records. The original corpora and their annotations are obtained from the providers separately. A software license for project code does not license the data. The following notices apply to the relevant source material wherever it occurs, including nested archives and mixed result tables.

## Source attribution and changes

### SQuAD 2.0

Pranav Rajpurkar, Robin Jia and Percy Liang (2018). [Know What You Don't Know](https://aclanthology.org/P18-2124/). Stanford Question Answering Dataset, [official release](https://rajpurkar.github.io/SQuAD-explorer/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The study groups supplied excerpts by title. Answer spans and record locations are used to evaluate retention. Distributed results include counts, numerical record positions, mask decisions, prices, derived risk values and a reduced example of a missing witness. The text of the excerpts, questions and answers is omitted. Any distributed adaptation of protected SQuAD material is subject to the attribution and share-alike requirements of CC BY-SA 4.0.

### QASPER

Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A. Smith and Matt Gardner (2021). [A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers](https://aclanthology.org/2021.naacl-main.365/). Allen Institute for AI, [dataset card](https://huggingface.co/datasets/allenai/qasper), [v0.3 release references](https://huggingface.co/datasets/allenai/qasper/blob/main/qasper.py), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The verified-text processing matches annotated evidence to records in the source version. The retained numerical products include per-case comparisons, proposal ordinals, scores, counts and measured byte costs. No underlying article bodies or verbatim evidence snippets are redistributed. The original papers may have separate terms. The dataset license cannot grant rights in third-party works beyond those held by the licensor.

### Natural Questions (NQ)

Tom Kwiatkowski and coauthors (2019). [Natural Questions, a Benchmark for Question Answering Research](https://aclanthology.org/Q19-1026/). Google Research, [dataset download and terms](https://ai.google.com/research/NaturalQuestions/download), Creative Commons Share-Alike 3.0 as stated by the provider ([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)).

The study groups benchmark snapshots into article families, evaluates long-answer evidence and reports derived statistics. The NQ800 records include numerical mask identifiers, affected family indices, ordered audit results and price summaries. The package omits Wikipedia article text, queries, long answers and annotation packets. The license for Google's software repository is separate from the dataset terms. Attribution and share-alike conditions continue to apply to covered adaptations of the source material.

## Interpreting files

- The folders named WP_B_CONTRACT and WP_C_PHYSICAL include numerical comparisons on SQuAD and QASPER. The nested PRESUBMISSION, HISTORICAL and WP_C_OPERATIONS folders also include NQ results. Use the catalog, case, method and run labels to distinguish sources in mixed files.
- The historical SQuAD example retains the numerical witness position reported in the paper and the evidence needed by the verifier. Unused row locators were removed in version 1.0.1. The source receipt is identified by digest in RELEASE.json.
- WP_A_CONTRACT_PROOF and the controlled synthetic risk scenarios use constructed finite inputs. The synthetic scenarios are separate from the corpus-based measurements.
- Role numbers, ordinal sets and digests are research identifiers. A person who already possesses the source data may be able to match entries. They do not establish anonymity.

The licenses and attribution requirements of upstream sources remain in force for covered material. Any protected adaptation of SQuAD or NQ in this distribution is provided under its corresponding share-alike license above. This notice does not claim exclusive rights in facts, imply endorsement or confer rights in undistributed material. Original numerical outputs do not acquire a software license merely because they accompany code.

Python, NumPy and SciPy are installed separately. Optional figure rendering uses Matplotlib. These packages retain their own licenses. Their distributions are not included here.
