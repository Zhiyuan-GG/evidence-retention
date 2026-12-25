# Data sources and scope of use

This package accompanies *Risk-Calibrated Retention for Persistent Evidence Services*. It contains analysis programs, test fixtures, numerical decisions, scores and measurement records. The original corpora and their annotations are obtained from the providers separately. A software license for project code does not license the data. The following notices apply to the relevant source material wherever it occurs, including nested archives and mixed result tables.

## Source attribution and changes

### SQuAD 2.0

Pranav Rajpurkar, Robin Jia and Percy Liang (2018). [Know What You Don't Know](https://aclanthology.org/P18-2124/). Stanford Question Answering Dataset, [official release](https://rajpurkar.github.io/SQuAD-explorer/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The study groups supplied excerpts by title. Answer spans and record locations are used to evaluate retention. Distributed results include counts, numerical record positions, mask decisions, prices, derived risk values and a reduced example of a missing witness. The text of the excerpts, questions and answers is omitted. Any distributed adaptation of protected SQuAD material is subject to the attribution and share-alike requirements of CC BY-SA 4.0.

### QASPER

Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A. Smith and Matt Gardner (2021). [A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers](https://aclanthology.org/2021.naacl-main.365/). Allen Institute for AI, [dataset card](https://huggingface.co/datasets/allenai/qasper), [v0.3 release references](https://huggingface.co/datasets/allenai/qasper/blob/main/qasper.py), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The verified-text processing matches annotated evidence to records in the source version. The retained numerical products include per-case comparisons, proposal ordinals, scores, counts and measured byte costs. No underlying article bodies or verbatim evidence snippets are redistributed. The original papers may have separate terms. The dataset license cannot grant rights in third-party works beyond those held by the licensor.


## Catalog identity
SQuAD 2.0 training file, exposed title projection. QASPER training v0.3, exposed 200-source scope. Input SHA-256 and the mapped Full identity are recorded in 04_COST/*.source. These arrays permit linkage to public sources. Access to annotations, retention of underlying text and redistribution of derivatives require separate rights review. Code licensing does not override those terms. The external aggregate receipt concerns the PostgreSQL 17 manual (https://www.postgresql.org/docs/17/). No manual body or link map is included. Historical results linked in HISTORY.md are subject to their own source notices.


### ConditionalQA

Sun et al., [ConditionalQA](https://aclanthology.org/2022.acl-long.253/), ACL 2022. [Project page](https://haitian-sun.github.io/conditionalqa/), [source](https://github.com/haitian-sun/ConditionalQA). CC BY-SA 4.0 as indicated on the project site. Respect NLP research restrictions and underlying source terms. No legal advice. The transformation groups answer entries with nonempty condition IDs by URL and requires all cited records. Only numerical summaries, keys and digests accompany reconstruction code. No grant for original text, submissions or data annotations.

### Natural Questions

Kwiatkowski et al., [Natural Questions](https://github.com/google-research-datasets/natural-questions), TACL 2019. The historical price analysis uses derived numerical masks, vote-based eligibility, binary severities and roster orders. It groups related snapshots and weights families equally. Review the [provider terms](https://ai.google.com/research/NaturalQuestions) and underlying Wikipedia attribution requirements separately. No full text, source queries or complete annotations are distributed. Repository software terms alone do not grant data rights.
