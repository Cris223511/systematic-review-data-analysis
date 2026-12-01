# Systematic Review: Facial Emotion Recognition through Machine Learning in Children with Autism Spectrum Disorder

## A Systematic Scoping Review of Open-Access Computational Evidence and of the Gaps Toward Therapeutic Monitoring

## Overview

This repository contains all data, scripts, supplementary materials, and analysis files for the systematic scoping review on machine learning applications for facial emotion recognition in children with Autism Spectrum Disorder (ASD), with potential relevance to therapeutic monitoring.

The research follows PRISMA-ScR and PRISMA 2020 methodology and analyzes machine learning architectures, performance metrics, datasets, input features, and methodological limitations for ASD emotion recognition in pediatric populations (ages 0 to 18 years). The search was restricted to open-access publications, framing this work as a systematic synthesis of open-access evidence available in the field.

**Target journal:** Disability, CBR & Inclusive Development (DCID).

## Research Questions

| RQ | Question | Analysis base |
|----|----------|---------------|
| RQ1 | What ML architectures and models have been employed for facial emotion recognition in children with ASD in the context of therapeutic monitoring? | 80 eligible studies with identifiable ML architecture |
| RQ2 | What metrics are used to evaluate the performance of emotion recognition algorithms, methods, or models? | 77 eligible studies with extractable supervised metrics |
| RQ3 | What are the accuracy, precision, recall, F1-score, and AUC values of these models? | 77 eligible studies with extractable supervised metrics, all with numeric values |
| RQ4 | What datasets are used for model training and validation, and what are their representativeness limitations? | 88 eligible corpus |
| RQ5 | What input variables or features do emotion recognition systems employ, and to what extent do they correspond to the dimensions required by therapeutic monitoring? | 88 eligible corpus |
| RQ6 | What technical and methodological limitations impede ML system implementation in resource-limited contexts? | 88 eligible corpus |

## Repository Structure

```
systematic-review-data-analysis/
│
├── data/
│   ├── ACM-data.csv                     # Raw export from ACM Digital Library (5 records) with V3.6 decisions
│   ├── ai_prescreening.csv              # AI title and abstract pre-screening of 2,027 records (V4.1; tool and date per row)
│   ├── codebook.csv                     # Definition, observed values and counting rule of every variable in data/
│   ├── corpus_v41.csv                   # The 88 studies of the V4.1 corpus and their origin
│   ├── extraction_update.csv            # Extraction, MMAT and leakage risk of the 58 studies added in V4.1
│   ├── development_coding_update.csv    # Partition, hyperparameter search and imbalance technique of the 58 studies added in V4.1
│   ├── input_feature_update.csv         # Input group, specific feature and design dimensions of the 58 studies added in V4.1
│   ├── verification_coding_authors.csv  # Verification by two authors of the extraction and coding of the 58 studies added in V4.1
│   ├── extraction_master.csv            # Study-level extraction matrix (88 eligible studies)
│   ├── fulltext_audit.csv               # The 99 full-text decisions with source, evidence location, reviewers and V4.1 check
│   ├── fulltext_new_candidates.csv      # Full-text eligibility of the 157 records forwarded by the V4.1 pre-screening
│   ├── fulltext_coding.csv              # Full-text source (section or page) of each risk, longitudinal and input judgement, with concurrent input coding
│   ├── longitudinal_update.csv          # Seven longitudinal dimensions of the 10 studies added in V4.1 with more than one session
│   ├── n10_reassessment.csv             # The four former N < 10 exclusions: decision before and after, reason and subsets
│   ├── records_deduplicated.csv         # All 1,920 records with duplicate flags (generated)
│   ├── scopus-abstracts.csv             # Abstracts of the 582 Scopus records of the re-screening (Scopus export of 2026-11-27)
│   ├── scopus-search-no-oa-2026-11-27.csv    # Scopus string without the open access filter (1,889 records)
│   ├── scopus-search-2018-2026-2026-11-27.csv # Scopus string restricted to 2018 and 2026 (305 records)
│   ├── update_search_candidates.csv     # 323 new open-access records within 2018-2026 to screen (update search)
│   ├── sensitivity_non_oa.csv           # 877 new subscription-only records (sensitivity only)
│   ├── sensitivity_non_oa_sjr.csv       # SJR quartile of the 243 subscription-only records marked include or unsure
│   ├── rescreening_827.csv              # Retrospective re-screening matrix of the 827 exclusions without recorded reason (abstracts and reviewer columns)
│   ├── retractions.csv                  # Status, notice, date and reason of the 11 retracted or removed records
│   ├── screening_log.csv                # Decision, criterion and reason for each of the 1,396 unique records
│   ├── study_validity_coding.csv        # Per study: clinical criterion, therapeutic decision, tuning set and implementation level (V4.1)
│   ├── sjr_contextual_coding.csv        # Coding of the six studies moved to contextual evidence only by CI(3) (sensitivity)
│   ├── sjr_verification.csv             # SJR quartile of each included venue and each record moved or excluded under CI(3)
│   ├── IEEE-data.csv                    # Raw export from IEEE Xplore (38 records)
│   ├── scopus-data.csv                  # Raw export from Scopus (935 records)
│   ├── verification_authors.csv         # Answers of the authors to the verification workbook (169 decisions)
│   └── web-of-science-data.csv          # Raw export from Web of Science (942 records)
│
├── prisma/
│   ├── PRISMA.xlsx                      # V3.5 selection tracking spreadsheet (superseded by data/screening_log.csv)
│   ├── PRISMA_2020.docx                 # PRISMA 2020 flow diagram (editable source)
│   ├── PRISMA_2020.jpg                  # PRISMA flow diagram image
│   └── reverse-engineering.xlsm         # V3.5 extraction and reverse-engineering workbook (kept for traceability)
│
├── results/
│   ├── fig_2_mmat.png                   # MMAT judgement distribution (n = 88 appraised)
│   ├── fig_3_challenges.png             # Methodological challenges (n = 88 eligible)
│   ├── fig_4_architectures.png          # Architectural families by configuration (n = 80)
│   ├── fig_5_metrics.png                # Metric reporting frequency (n = 77)
│   ├── fig_6_datasets.png               # Dataset treemap by provenance (n = 88 eligible)
│   ├── fig_7_input.png                  # Input representation approach (n = 88 eligible)
│   ├── fig_8_temporal.png               # Annual distribution by model family (n = 88 eligible)
│   ├── deduplication_check.txt          # Re-run of the deduplication: SHA-256 of the exports, rules and comparison
│   ├── duplicate_pairs.csv              # The 524 duplicate, kept record and rule triples
│   ├── rescreening_agreement.txt        # Agreement and Cohen's kappa of the re-screening
│   ├── scopus_new_searches.txt          # Counts of the two Scopus searches of 2026-11-27
│   ├── scopus_eid_batches.txt           # Scopus queries (50 EIDs each) to export the abstracts of the re-screening records
│   ├── sensitivity_n10.txt              # Effect of the three re-included former N < 10 studies
│   └── sensitivity_sjr.txt              # Effect of not applying criterion CI(3)
│
├── pipeline/
│   ├── deduplicate_records.py           # Reproducible DOI and title-year deduplication of the four exports
│   ├── compute_frequencies.py           # Computes all figure frequencies and checks denominators
│   ├── verify_deduplication.py          # Re-runs the deduplication and compares every record with records_deduplicated.csv
│   ├── build_rescreening_matrix.py      # Builds rescreening_827.csv and keeps the reviewers' decisions
│   ├── build_new_search_sets.py         # Splits the two Scopus searches of 2026-11-27 into update and sensitivity sets
│   ├── import_screening.py              # Loads the authors' verification workbook into data/verification_authors.csv
│   ├── rescreening_agreement.py         # Agreement and Cohen's kappa between the AI pre-screening and the authors' verification
│   ├── sensitivity_analyses.py          # Sensitivity of the main denominators to the former N < 10 studies and to CI(3)
│   └── figure_data.js                   # Frequencies generated for the HTML figures
│
├── scripts/
│   ├── fig_2_mmat.html                  # Chart.js: MMAT stacked bar chart
│   ├── fig_3_challenges.html            # Chart.js: challenges horizontal bar chart
│   ├── fig_1_prisma.py                  # matplotlib: PRISMA 2020 flow diagram (Figure 1) at print resolution
│   ├── fig_4_architectures.R            # ggplot2: architectural families stacked bar
│   ├── fig_5_metrics.py                 # matplotlib: metric frequency bar chart
│   ├── fig_6_datasets.R                 # treemap: dataset provenance treemap
│   ├── fig_7_input.R                    # ggplot2: input features bar chart
│   └── fig_8_temporal.html              # Chart.js: temporal trends stacked bar chart
│
├── supplementary/
│   ├── S1_search_strings.pdf            # Platform-specific search strings with syntax
│   ├── S2_mmat_appraisal.pdf            # MMAT appraisal by study and domain
│   ├── S3_dataset_sources.pdf           # Documentary sources for dataset evaluation
│   ├── S4_stratified_synthesis.pdf      # Stratified synthesis of the 88 eligible studies (30 of V3.6 and 58 added in V4.1)
│   ├── S5_screening_reconstruction.pdf  # Deduplication, screening log and extraction of the 17 added studies
│   ├── S6_claim_evidence_matrix.pdf     # Claim, citation and evidence matrix of the Discussion and Conclusions
│   ├── S7_longitudinal_matrix.pdf       # Seven dimensions of longitudinal monitoring: 30 studies of V3.6 and the 10 studies added in V4.1 with more than one session
│   ├── S8_sensitivity_analyses.pdf      # Sensitivity to the former N < 10 exclusions, to CI(3), to the open access filter and to the Scopus window
│   └── src/                             # LaTeX sources of S1 to S8 (common.tex holds the shared preamble)
│
├── tests/
│   └── test_consistency.py              # Checks flow, matrices, retractions, re-screening and codebook against the data
│
├── requirements.txt                     # Versions of Python, R and their packages used for V4.1
├── CHANGELOG.md
├── LICENSE                              # MIT license for the code
├── LICENSE-DATA.md                      # CC BY 4.0 license for data and documentation
└── README.md
```

## Data Sources

| Database | Records | Role |
|----------|---------|------|
| Scopus | 935 | Primary academic database (2019-2025) |
| Web of Science Core Collection | 942 | Secondary academic database (2018-2026) |
| IEEE Xplore Digital Library | 38 | Technical publications (2018-2026) |
| ACM Digital Library | 5 | Complementary search (2018-2026); screened by content in V3.6 |
| **Total identified** | **1,920** | |

All three main searches and the complementary ACM search were executed on February 15, 2026. The three main searches were updated on September 12, 2026; no additional eligible studies were identified. The Scopus string covered 2019-2025, and Web of Science and IEEE Xplore covered 2018-2026; their aggregate coverage spans the full 2018-2026 window.

The SHA-256 of the four exports, computed on the repository content (LF line endings), is listed in `CHECKSUMS.sha256` and in `results/deduplication_check.txt`. A Windows checkout that converts line endings to CRLF produces different bytes and therefore different hashes.

Two Scopus searches were run on 2026-11-27 for V4.1: the same string without the open access filter (1,889 records) and the same string restricted to 2018 and 2026 (305 records). `python3 pipeline/build_new_search_sets.py` separates 323 new open-access records within the declared window, which form an update search screened for inclusion, from 877 new subscription-only records, which are screened only as a sensitivity analysis (Supplementary Material S8; `results/scopus_new_searches.txt`).

ACM records were excluded before screening in V3.5 for lack of open access (CI(4)). This was not valid: the ACM Digital Library has been fully open access since January 1, 2026, before the search date. In V3.6 the five records were screened by content: three fail CI(1) and two fail CI(3) (`data/ACM-data.csv`).

## Selection Flow (PRISMA 2020)

| Stage | N |
|-------|---|
| Records identified (1,920 in the original searches and 2,194 in the Scopus update of 2026-11-27) | 4,114 |
| Duplicates or records already identified (524 and 994) | 1,518 |
| Subscription-only records kept for the sensitivity analysis | 877 |
| Records screened (1,396 and 323) | 1,719 |
| Excluded at title/abstract (1,182 and 281) | 1,463 |
| Reports assessed in full text (99, 115 from the retrospective re-screening and 42 from the update search) | 256 |
| Excluded in full text: CI(1) scope 52, CI(3) 36, CI(1) no automated facial or gaze analysis 17, CE(3) 13, retracted 11, CI(4) 10, CI(2) 5, CE(5) 4, CE(2) 2, CE(1) 2, expression of concern 1 | 153 |
| Contextual evidence (no denominators) | 15 |
| **Studies included** | **88** |

The decisions of the 1,150 records of V4.1 (827 re-screened and 323 of the update search) are recorded per record in `data/ai_prescreening.csv` and `data/fulltext_new_candidates.csv` (see Use of AI Tools).

Deduplication is reproducible with `python3 pipeline/deduplicate_records.py` (DOI first, then normalized title and year; precedence Scopus, Web of Science, IEEE Xplore, ACM). `python3 pipeline/verify_deduplication.py` re-runs it from the four exports, compares every record with `data/records_deduplicated.csv` and writes the 524 duplicate pairs to `results/duplicate_pairs.csv`. The V3.5 flow reported 1,002 duplicates and 913 screened records; the reconstruction found 524 duplicates and 1,396 unique records, so 479 unique records had been removed without a documented reason. In V3.6 these 479 records were screened, the 51 full-text exclusions of V3.5 were re-assessed with recorded reasons, and the former criterion of fewer than 10 participants was removed (sample size is charted as a variable; the four affected records are documented in `data/n10_reassessment.csv`). The scope criterion was made explicit (the study must use or evaluate an automated analysis of the face or gaze) and applied to every study, including the V3.5 corpus; it removed eight studies without automated facial or gaze analysis, two of them from the V3.5 corpus (Reed et al. 2021, Almeida et al. 2019). The re-screening yielded 36 studies (19 from V3.5 and 17 added). The audit of CI(3) against the SCImago edition of each publication year (`data/sjr_verification.csv`) then moved five V3.5 studies whose venue had no SJR quartile in that year to contextual evidence, as had been done with Akın-Bülbül et al. (2024): Rudovic et al. (2018), Dapogny et al. (2019), Rudovic et al. (2019), Sholikah et al. (2024) and Sariyanidi et al. (2025). The same audit reassigned IEEE-0006 from CI(3) to CE(3), because the 2025 edition of IEEE Access applies to it as to Cicceri et al. (2026). The full-text check of 2026-11-12 moved Cicceri et al. (2026) to contextual evidence under CE(3), because it analyses only hand keypoints to detect pointing gestures, without facial or gaze analysis. The eligible corpus is 30 studies: 13 from V3.5 and 17 added. Every decision is listed in `data/screening_log.csv`; title/abstract exclusions of the original screening (n = 827) keep their original decision, whose reason was not recorded at the time. In V4.1 these 827 records were re-screened retrospectively with AI assistance: Claude (Anthropic, model claude-opus-5-5) pre-screened the titles and abstracts (`data/ai_prescreening.csv`) and read the full text of the records marked include or unsure (`data/fulltext_new_candidates.csv`); the authors verified the records marked as eligible and a random sample of the exclusions on a workbook kept outside the repository (answers in `data/verification_authors.csv`), and the agreement is written to `results/rescreening_agreement.txt`. The original decisions are kept in `data/screening_log.csv`, no reason is attributed to them after the fact, and the V4.1 decision is recorded in the `_v41` columns as a documented retrospective re-screening.

The V3.6 re-screening and the extraction of the 17 added studies were performed by a first reviewer (C.A.P.S.) and verified by a second reviewer (J.M.C.M.).

Final corpus publication range: 2018 to 2026 (year of first online publication; 15 of the 88 studies are from 2026); the search window is 2018 to 2026.

## Corpus Composition

| Group | N | Role in manuscript |
|-------|---|-------------------|
| Eligible corpus | 88 | Main synthesis, all denominators (30 of V3.6 and 58 added in V4.1; `data/corpus_v41.csv`) |
| Contextual evidence (outside eligible set) | 15 | Supplementary Material S4 only, no denominators |
| Retracted or removed studies | 11 | Ethical documentation only |

The 15 contextual studies infringe CE(3) by employing exclusively non-facial data (EDA, EEG, VBM, speech diarization, tabular screening, text and clinical records, hand keypoints), the age criterion by including exclusively adult participants, or CI(3) because the venue had no SJR quartile in the year of publication (six studies). They do not participate in any denominator of the manuscript.

If CI(3) were not applied, the six studies moved only by that criterion would enter the corpus (88 to 94 studies, primary evidence 36 to 40; another 29 reports excluded at CI(3) in V4.1, before the remaining criteria were assessed, were not coded and are not added); none records an intraindividual series across sessions, so the principal finding does not change (Supplementary Material S8, `results/sensitivity_sjr.txt`).

Eleven retrieved records were retracted (ten) or removed (one), three of them found in V4.1 (Aarthi and Kannimuthu 2025, Altomi et al. 2025 and Salhi et al. 2022), and are listed in `data/screening_log.csv` and `data/retractions.csv`. Among them, three (Güngör et al. 2025, Mahmood et al. 2025, Kumar et al. 2024) were identified in the pre-synthesis integrity check (December 2025, retracted due to use of minor images without documented consent or verified diagnosis). A fourth retraction, Ahmad et al. (2024), was identified after corpus finalisation and confirmed on 17 August 2026 (Healthcare Technology Letters, DOI: 10.1049/htl2.70095), under the same causes as the prior three. The other four were identified in the V3.6 re-screening: a Scientific Reports article retracted on 8 December 2025 for the same undocumented image provenance, a Soft Computing article retracted on 16 November 2025, a Results in Engineering article removed by Elsevier at the request of its Executive Editors because its dataset contained images of patients without ASD diagnosis and without information on consent (removal notice 10.1016/j.rineng.2026.110095, which is distinct from a retraction or a withdrawal), and a 2022 article retracted in September 2023. The eight records identified up to V3.6 are listed with DOI and status in Supplementary Material S5, and all eleven with notice, date and stated reason in `data/retractions.csv`. Six of them share the same cause: facial images of children collected from the internet without verified diagnosis or documented consent.

## Clinical Domain Taxonomy

Each eligible study is assigned to exactly one domain (mutually exclusive, sum = 88):

| Domain | Description | N | Role |
|--------|-------------|---|------|
| D1 | Automated facial expression | 21 | Primary evidence |
| D2 | Affect and therapeutic engagement | 15 | Primary evidence |
| D3 | Emotion recognition by the child (clinical or behavioural reference) | 8 | Clinical reference |
| D4 | Screening or diagnosis of ASD | 44 | Comparative context |

Domains D1 and D2 (36 studies) constitute the primary evidence base closest to the review's objective.

## Search String (Scopus)

```
TITLE-ABS-KEY(("autism" OR "ASD" OR "autism spectrum" OR "autistic")
AND ("emotion" OR "facial expression" OR "affective" OR "social communication")
AND ("machine learning" OR "deep learning" OR "artificial intelligence"
OR "computer vision" OR "neural network" OR "classification" OR "recognition"))
AND PUBYEAR > 2018 AND PUBYEAR < 2026
AND (LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"cp"))
AND (LIMIT-TO(OA,"all"))
AND (LIMIT-TO(LANGUAGE,"English"))
```

Search strings for IEEE Xplore and Web of Science, with platform-specific syntax, temporal ranges, execution dates, and record counts, are provided in Supplementary Material S1.

## Methodology

**Design:** Systematic scoping review following PRISMA-ScR and PRISMA 2020.

**Framework:** Population, Concept and Context (PCC): population (children with ASD, 0-18 years), concept (ML systems for facial emotional expressiveness recognition), context (therapeutic monitoring in clinical and mobile settings with limited resources).

**Inclusion criteria:** (1) Studies on facial emotion recognition via ML in children with ASD, with primary focus on therapeutic monitoring; as secondary comparative context, studies on ASD detection or classification were also included; the study must use or evaluate an automated analysis of the face or gaze (made explicit in V3.6); (2) quantitative evaluation metrics reported (ACC, F1, AUC, effect sizes, or usability metrics); (3) published in peer-reviewed journals or conference proceedings with an SJR quartile (Q1-Q4) in the year of online publication, or in the latest available edition when that year has no edition; (4) open-access full-text available; (5) written in English.

**Exclusion criteria:** (1) Review articles and meta-analyses; (2) studies without any quantitative empirical validation; (3) studies focused exclusively on non-facial modalities; (4) duplicate publications; (5) studies that do not report the dataset used for training or validation.

**Inter-rater reliability:** Cohen's kappa = 0.82 (Phase 1, title/abstract screening), 0.89 (Phase 2, full-text review), computed on the V3.5 screening; they do not apply to decisions made after it. The agreement of the retrospective re-screening of the 827 records is computed with `python3 pipeline/rescreening_agreement.py` and reported in `results/rescreening_agreement.txt`.

**Age criterion:** studies whose sample is predominantly adult (mean age 18 or above) are outside scope.

**Quality assessment:** Mixed Methods Appraisal Tool (MMAT) version 2018, applied to all 88 eligible studies (for the 58 studies added in V4.1, with the explicit rules stated in Supplementary Material S2). No aggregate scores computed. A supplementary dataset quality instrument with 8 domains (provenance, consent, diagnosis, representativeness, license, re-identification, subject-level partitioning, clinical applicability) was constructed and applied independently.

## Key Findings

The tables are computed from `data/extraction_master.csv` (88 studies). The narrative sentences on performance ranges and on the principal finding were written for the 30 studies of V3.6; the synthesis of the 58 studies added in V4.1 is in Supplementary Materials S4 (Section D) and S7 and in the manuscript.

### Model Architectures (n = 80 eligible with identifiable ML architecture)

| Family | Ensemble | Non-ensemble | Total | % |
|--------|----------|-------------|-------|---|
| CNN / Deep Learning | 10 | 46 | 56 | 70.0% |
| Traditional ML | 5 | 17 | 22 | 27.5% |
| Computer Vision pipelines | 1 | 1 | 2 | 2.5% |
| **Total** | **16** | **64** | **80** | **100%** |

The third family was renamed in V3.6 from "Computer Vision / Eye-tracking" to "Computer Vision pipelines", because the former name mixed a model family with a capture modality (advisory observation I-02); its two studies chain facial descriptors or pre-existing expression classifiers.

### Performance Metrics (n = 77 eligible with extractable supervised metrics)

| Metric | Studies | % |
|--------|---------|---|
| Accuracy (ACC) | 71 | 92% |
| Recall | 53 | 69% |
| Precision | 40 | 52% |
| F1-score | 38 | 49% |
| AUC | 35 | 45% |

Values are reported stratified by clinical domain and do not admit comparison across distinct tasks. Studies on clinically sourced datasets report values that vary substantially by domain (68.0% to 90.7% in D1; AUROC 0.86 to 0.92 in D2; 88.0% to 95.6% in D4 screening among studies validated on unseen data, and 81.3% in Pliska et al. 2025 without such validation); the 67.8% of Johnson et al. (2025) corresponds to seven-class classification on the AffectNet validation set, not to the participants of its clinical study. Studies on web-sourced datasets without clinical traceability report 84.0% to 99.01%, and four of the five highest accuracy values in the corpus (99.01%, 97.2%, 96.5% and 96.0%) come from these datasets, while the fifth (97.6%, Fan et al. 2025) is expert-reviewed feedback accuracy rather than held-out test accuracy; these values are not transferable to therapeutic context.

### Datasets (n = 88 eligible corpus)

| Category | Studies | % |
|----------|---------|---|
| Own clinical data | 33 | 37.5% |
| Kaggle ASD collections | 21 | 23.9% |
| Clinical eye-tracking | 17 | 19.3% |
| Public eye-tracking datasets | 5 | 5.7% |
| Robot therapy data | 3 | 3.4% |
| FERAC | 2 | 2.3% |
| CAFE | 1 | 1.1% |
| DREAM | 1 | 1.1% |
| FER-2013 | 1 | 1.1% |
| Multimodal Autism Dataset (public) | 1 | 1.1% |
| Own non-ASD training data | 1 | 1.1% |
| Public FER datasets (CK+, FER-2013, RAF-DB, MMI) | 1 | 1.1% |
| Web videos (SSBD and YouTube) | 1 | 1.1% |

21 studies use Kaggle ASD image collections and 1 uses web videos. In December 2025, Scientific Reports and PLOS One retracted three articles that used such collections because the images of minors lacked verified diagnosis and documented consent. These 22 studies are not retracted and remain in the corpus, with this risk of bias stated in the synthesis.

Critical gap: no validated datasets representing Latin American pediatric populations with ASD have been identified.

### Input Features (n = 88 eligible corpus)

| Group | Studies | % |
|-------|---------|---|
| Facial descriptor extraction | 48 | 54.5% |
| End-to-end learning (CNN) | 36 | 40.9% |
| Physiological signal derivation | 3 | 3.4% |
| Capture format definition | 1 | 1.1% |

### Methodological Challenges Stated by the Authors (n = 88 eligible corpus)

| Challenge | Studies | % |
|-----------|---------|---|
| Poor generalization in small samples | 20 | 22.7% |
| Class imbalance and sampling biases | 9 | 10.2% |
| Limited interpretability of black-box models | 3 | 3.4% |
| Classification uncertainty and low predictive robustness | 3 | 3.4% |
| Multicollinearity in multimodal data | 1 | 1.1% |

29 studies state at least one challenge; a study may state more than one.

### Declared Limitations (n = 88 eligible corpus)

| Limitation | Studies | % |
|------------|---------|---|
| Class imbalance and sampling bias (including small samples) | 37 | 42.0% |
| Inconsistent recording and annotation | 14 | 15.9% |
| Limited ecological representativeness | 10 | 11.4% |
| Limited clinical interpretability | 3 | 3.4% |

Columns `lim_*` of the extraction matrix record, per study, only the limitations the authors declare explicitly about their own study. In V3.6 the 13 studies kept from the original corpus were recoded with the rule applied to the 17 added studies (a small sample declared as a limitation counts as sampling bias), because the V3.5 coding kept only totals; the coding is by the first reviewer and was verified by the second reviewer.

### Implementation and Validation Evidence (n = 88 eligible corpus)

| Category | Studies | % |
|----------|---------|---|
| No implementation (conceptual model) | 4 | 4.5% |
| Offline evaluation on workstation | 65 | 73.9% |
| Prototype without deployment metrics | 6 | 6.8% |
| Measurement on target device | 0 | 0.0% |
| Evaluation with end users | 13 | 14.8% |
| Longitudinal clinical validation | 0 | 0.0% |

The categories are nominal and non-cumulative (advisory observation I-10). Each study is assigned to one category with an explicit rule (longitudinal clinical validation, otherwise evaluation with end users, otherwise measurement on device, otherwise prototype, otherwise offline evaluation, otherwise no implementation) that resolves membership and does not express an order of maturity. The categories of the 17 added studies are listed in Supplementary Material S5 (Section G). In V4.1 the rule was applied study by study to the 13 studies kept from V3.5, whose categories had only been recorded as totals; the category of every study, with its source, is in `data/study_validity_coding.csv`. This reassignment was made with the AI tool, from the full text of each study, and was not verified individually by the authors; the manuscript table reports the same distribution since V4.1.1. The V3.6 distribution was 8, 14, 3, 0, 5 and 0. Of the five studies moved to contextual evidence, Sholikah et al. (2024) had a prototype without deployment metrics and the other four an offline evaluation. Voss et al. (2019), a randomised clinical evaluation of a deployed system with three time points (intake, 6 weeks and a 6-week follow-up), is the study closest to longitudinal clinical validation.

### Principal Finding

No study in the eligible corpus meets the operational definition of session-to-session longitudinal tracking. The closest, Silva et al. (2021), records in an automated way the correct answers and response time of each child across seven robot sessions and presents the evolution of five children descriptively, without quantifying change, test-retest reliability or responsiveness. Shi et al. (2022) record 19 in-home sessions in total (4 children) but predict affect within each session without quantifying change across sessions, and the pre-post designs (Lecciso et al. 2021, Voss et al. 2019, Fan et al. 2025, Wall et al. 2025) compare measurements before and after an intervention at group level, with an additional 6-week follow-up in Voss et al. The available evidence is confined to cross-sectional classification, diagnostic screening, emotion recognition under largely controlled conditions and pre-post comparisons. Longitudinal therapeutic monitoring remains an open gap rather than a consolidated result.

## Use of AI Tools

In V4.1 an AI tool (Claude, Anthropic) was used for the title and abstract screening of the 827 re-screened records, the 323 records of the update search and the 877 subscription-only records of the sensitivity analysis, for the full-text reading of 157 reports, and for the extraction, MMAT appraisal and coding of the 58 studies added to the corpus. Every row produced this way carries the tool, the method and the date in its own columns. The first and second reviewers (C.A.P.S. and J.M.C.M.) verified together the selection decisions on a workbook that showed the decision of the tool: the 59 studies then marked as eligible, a random sample of 10 of the 95 full-text exclusions and a random sample of 100 of the 993 title and abstract exclusions. The answers are stored in `data/verification_authors.csv` (imported with `pipeline/import_screening.py` on 2026-11-30) and agree with the tool in the 169 decisions (`results/rescreening_agreement.txt`); because the reviewers saw the decision of the tool, this is a verification and not an independent double screening. After that verification, one of the 59 studies (Tang et al. 2020) was excluded by a team decision, because its high-risk group is defined by a positive M-CHAT screening without a clinical diagnosis (`data/fulltext_new_candidates.csv`). The extraction, the MMAT appraisal, the input representation, the implementation level and the development coding of the 58 studies were verified by two authors against the full texts on 2026-11-30, with the tool's value in view (`data/verification_coding_authors.csv`); the design dimensions, the declared limitations, the leakage risk, the confidence-interval counts, nine rows of the longitudinal matrix and the reassignment of the implementation category of the 13 studies kept from V3.5 were not verified individually. The 16 studies of the update search are not rows of `data/screening_log.csv`, which holds the 1,396 records of the original searches; their screening is in `data/update_search_candidates.csv` and `data/fulltext_new_candidates.csv`. The screening, extraction and appraisal of the 30 studies of V3.6 were made by the authors.

## Supplementary Materials

In V4.1 the eligible corpus has 88 studies: S2, S3, S4, S5, S7 and S8 add a section for the 58 studies added by the retrospective re-screening and the update search; S6 keeps the audit of the previous version as Section A and adds a Section B with the claims whose numbers or scope change in V4.1. Their LaTeX sources are in `supplementary/src/`. In V4.1, S1, S2, S4 and S5 were corrected (seven retracted and one removed record; N = 30 in S1 and in Section G of S5) and S8 was added; S7 was added with the longitudinal matrix. Rows added in V3.6 are first-reviewer coding verified by the second reviewer.

| File | Content |
|------|---------|
| S1 | Platform-specific search strings with syntax, temporal ranges and record counts; distribution by platform at each stage, deduplication method and ACM decision; filters by platform, scope of the strategy and the sensitivity and update searches of V4.1 |
| S2 | MMAT appraisal by study and domain: Section A (30 eligible of V3.6), Section B (15 contextual), Section C (58 added in V4.1, with leakage risk) |
| S3 | Documentary sources for the 8-domain dataset quality evaluation (SSBD and web videos added, ALSPAC removed) |
| S4 | Stratified synthesis: Section A (30 eligible by D1-D4), Section B (15 contextual), Section C (longitudinal tracking audit and coding matrix), Section D (58 added in V4.1) |
| S5 | Screening reconstruction: deduplication, screening counts, the 99 full-text decisions, extraction and MMAT of the 17 added studies, the explicit scope criterion, data provenance risk, the audit of CI(3) and the implementation and validation evidence of the added studies |
| S6 | Claim, citation and evidence matrix: each claim of the Discussion and the Conclusions with its citations, the supporting evidence and its status |
| S7 | Longitudinal evidence matrix (V4.1): the seven dimensions of the operational definition for each eligible study |
| S8 | Sensitivity analyses (V4.1): former N < 10 exclusions, criterion CI(3) not applied, the open access filter (877 subscription-only records) and the Scopus window (update search of 323 records) |

## Reproducing the Figures

All figure frequencies are computed from `data/extraction_master.csv`, which holds one row per eligible study with its record identifier and DOI (linking it to `data/screening_log.csv`), domain, MMAT judgements, model family, ensemble configuration, reported metrics, dataset category, input representation and methodological challenges. No script contains precomputed frequencies.

```bash
cd pipeline
python3 deduplicate_records.py   # rebuilds data/records_deduplicated.csv (1,920 records, 524 duplicates)
python3 compute_frequencies.py   # checks denominators (88, 88, 80, 77, 80, 36, 51, 29) and writes figure_data.js
python3 verify_deduplication.py  # re-runs the deduplication and compares all 1,920 records (results/deduplication_check.txt)
python3 sensitivity_analyses.py  # former N < 10 studies and CI(3) (results/sensitivity_n10.txt, results/sensitivity_sjr.txt)
python3 build_rescreening_matrix.py  # builds data/rescreening_827.csv without overwriting the reviewers' decisions
python3 build_new_search_sets.py # update search and sensitivity sets from the Scopus searches of 2026-11-27
python3 import_screening.py <verification_workbook.xlsx> "<reviewer names>"  # loads the authors' verification
python3 rescreening_agreement.py # agreement and kappa between the AI decisions and the authors (results/rescreening_agreement.txt)
cd ..
python3 tests/test_consistency.py -v   # consistency tests of flow, matrices, retractions, re-screening and codebook
cd scripts
Rscript fig_4_architectures.R
Rscript fig_6_datasets.R
Rscript fig_7_input.R
python3 fig_1_prisma.py    # redraws prisma/PRISMA_2020.jpg at 3000 px wide from the flow figures
python3 fig_5_metrics.py
```

Figures 2, 3 and 8 are rendered by opening their HTML files in a browser; they read `pipeline/figure_data.js`. The denominator check stops with an error if any total in the extraction matrix departs from the manuscript.

## Technical Requirements

### R Environment

```r
library(dplyr)
library(ggplot2)
library(treemap)
```

### Python Environment

```python
import matplotlib
import matplotlib.pyplot as plt
import openpyxl  # optional, used by deduplicate_records.py to flag records of the original screening
```

The pipeline and the tests use only the Python standard library (Python 3.10 or later); `matplotlib` is needed for Figure 5 and `openpyxl` is optional. The versions used for V4.1 are listed in `requirements.txt`: Python 3.13 with matplotlib 3.11.2 and openpyxl 3.1.5, and R 4.3.3 with ggplot2 3.4.4, dplyr 1.1.4 and treemap 2.4.4.

### HTML Figures

Figures 2 and 3 use Chart.js 4.4.0 with the chartjs-plugin-datalabels 2.2.0. Figure 8 uses Chart.js 4.4.0 without additional plugins. Open the HTML files in any modern browser to render.

## Data Availability

The extraction matrix, scripts, figures and supplementary materials are available in this repository:
https://github.com/Cris223511/systematic-review-data-analysis

The raw exports from Scopus, Web of Science, IEEE Xplore and ACM Digital Library are included only to document the selection process and remain subject to the terms of use of their providers.

## Authors

| Author | Affiliation | Email | ORCID |
|--------|------------|-------|-------|
| Jorge Eduardo Castañeda Alban | USIL / UCM | jorge.castanedaa@usil.pe | 0000-0001-7725-8702 |
| Christopher Antonio Pillihuamán Santiago | USIL | c.pillihuaman@usil.pe | 0009-0003-5637-2487 |
| Jhafet Martín Cánepa Maceda | USIL | jhafet.canepa@usil.pe | 0009-0008-7691-4542 |
| Jomark Pablo Noriega Zapata | UNMSM | jnoriegaz@usil.edu.pe | 0000-0002-8602-2766 |
| Juan Orlando Salazar Campos | UNMSM | jsalazarc@usil.edu.pe | 0000-0003-3081-7081 |
| Kenny Disney Neira Neira | UTP | kneira@usil.edu.pe | 0009-0000-1557-7409 |

## Institution

Universidad San Ignacio de Loyola (USIL), Faculty of Engineering, Lima, Peru. Universidad Complutense de Madrid (UCM), Doctoral Programme in Computer Science, Madrid, Spain (J.E.C.A.).

## Funding

This research was funded by Universidad San Ignacio de Loyola (USIL), Lima, Peru.

## Citation

```
Castañeda Alban, J.E., Pillihuamán Santiago, C.A., Cánepa Maceda, J.M.,
Noriega Zapata, J.P., Salazar Campos, J.O., & Neira Neira, K.D. (2026).
Facial Emotion Recognition through Machine Learning in Children with Autism
Spectrum Disorder: A Systematic Scoping Review of Open-Access Computational
Evidence and of the Gaps Toward Therapeutic Monitoring.
Manuscript in preparation.
```

## License

| Object | License |
|--------|---------|
| Code (`pipeline/` and `scripts/`) | MIT, see [LICENSE](LICENSE) |
| Extraction matrix, figures, supplementary materials, PRISMA diagram and documentation | CC BY 4.0, see [LICENSE-DATA.md](LICENSE-DATA.md) |
| Raw exports from Scopus, Web of Science, IEEE Xplore and ACM Digital Library, and the workbooks that contain them | Not licensed by the authors; subject to the terms of use of Elsevier, Clarivate, IEEE and ACM |
