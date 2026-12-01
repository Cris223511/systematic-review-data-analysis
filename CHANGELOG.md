# CHANGELOG

All notable changes to this project are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Versions before V3.3 lack formal git tags; boundaries are estimated from commit messages.

---

## [V4.1.2] - 2026-11-30

File properties only. No data, script, figure, supplementary material or manuscript changes; tags `v4.1`
and `v4.1.1` are kept.

### Fixed
- `prisma/PRISMA_2020.docx`, `prisma/PRISMA.xlsx` and `prisma/reverse-engineering.xlsm`: the document
  properties carried the user name of the last editor and the two workbooks stored the local folder path.
  Both were removed so that the anonymised copy of the repository, which serves these files unchanged, does
  not identify the authors. The sheets, cells and macros are unchanged; `pipeline/verify_deduplication.py`
  still returns an identical result.

### Commits
- `v4.1.2` 2026-11-30 chore: remove user name and local path from the properties of the three Office files in prisma (closing commit of V4.1.2; its hash is the target of tag `v4.1.2`)

---

## [V4.1.1] - 2026-11-30

Consistency release after a file-by-file review of the repository and the manuscript. No study enters or
leaves the corpus and no value of `data/extraction_master.csv` changes. Tag `v4.1` (commit `d787af5`) is kept.

### Fixed
- Implementation and validation evidence: the manuscript table (Wiley, ElsArticle and the DCID manuscript)
  reported 8, 62, 6, 0, 12 and 0, the totals carried from V3.6 plus the 58 added studies, while
  `data/study_validity_coding.csv` and the README reported 4, 65, 6, 0, 13 and 0 since the rule was applied
  study by study to the 13 studies kept from V3.5. The manuscript now reports 4, 65, 6, 0, 13 and 0 (69 of 88
  studies, 78.4%, without a deployed prototype; 13 with end users, with Johnson et al. 2025 added to the
  list). The reassignment was made with the AI tool and was not verified individually by the authors; the
  manuscript, the README and S5 state it. S6 (Section B) reports the same distribution.
- `data/study_validity_coding.csv`: Johnson et al. (2025) and Han et al. (2022) were coded from the abstract
  as provisional; both were read in full text with the AI tool on 2026-11-30 (clinical criterion: diagnostic
  label only; Johnson et al.: evaluation with end users, Secs. 4.2, 4.3 and 4.7). S7 updated.
- Status notes brought in line with the manuscript: `data/extraction_master.csv` (challenge and limitation
  flags of the 58 added studies: not verified individually, instead of pending),
  `data/longitudinal_update.csv` (nine rows not verified individually),
  `data/development_coding_update.csv` (Farhah 2024: variables not coded) and
  `results/scopus_new_searches.txt` with `pipeline/build_new_search_sets.py` (the 323 records were screened).
- S5 (Section F): the extraction of the 17 studies added in V3.6 is stated as verified by the second
  reviewer; Section G records the V4.1 distribution of the 30 studies.
- Notes in five data files and in S5 named the first reviewer by first name; they now say the first reviewer.
  The example command of `pipeline/import_screening.py` uses a neutral workbook name.
- `README.md`: the publication range of the corpus is 2018 to 2026 (15 of the 88 studies are from 2026),
  not 2018 to 2025; `data/study_validity_coding.csv` is no longer described as in progress; the
  verification of the re-screening is described as done, with its file (`data/verification_authors.csv`);
  the eight retracted or removed records listed in S5 are distinguished from the eleven of
  `data/retractions.csv`; the note on the narrative sentences of Key Findings states that they were written
  for the 30 studies of V3.6 and where the synthesis of the 58 added studies is.
- `data/codebook.csv`: descriptions of nine variables brought in line with the files (88 rows in
  `corpus_v41.csv`, no pending or provisional status).
- `supplementary/S5_screening_reconstruction.pdf`, `S6_claim_evidence_matrix.pdf` and
  `S7_longitudinal_matrix.pdf` recompiled.
- `CHECKSUMS.sha256`: SHA-256 of the two final PDFs recompiled with the corrected table.

### Not changed
- The 15 contextual studies keep the note that the article section or page of their full-text decision is
  not recorded (`data/fulltext_audit.csv`); this is declared with observation V4-03.

### Commits
- `v4.1.1` 2026-11-30 fix: align the implementation table of the manuscript with the study-level coding and bring status notes in line with the verification (closing commit of V4.1.1; its hash is the target of tag `v4.1.1`)

---

## [V4.1] - 2026-11-30

Responds to the advisory review of 2026-11-21 (Lista de Observaciones 12, observations V4-01 to
V4-11 and the inherited I-01 to I-12). The advisory review calls V4 the state closed in V3.6 at
commit `25e0a3e` (tag `v3.6`); that tag is kept unchanged.

### Added (repository, 2026-11-27)
- `pipeline/verify_deduplication.py`: re-runs the deduplication from the four exports, compares
  all 1,920 records with `data/records_deduplicated.csv` (fields database, source_id, doi, title,
  year, document_type, duplicate_of and match_rule; result identical) and writes
  `results/duplicate_pairs.csv` (524 pairs, all by DOI) and `results/deduplication_check.txt`
  (SHA-256 of the exports, rules and comparison). Addresses V4-02.
- SHA-256 of the four exports in `CHECKSUMS.sha256`, computed on the repository content with LF
  line endings. Addresses V4-02.
- `data/retractions.csv`: status, notice, date, stated reason and authors' position of the 8
  records, verified on 2026-11-27 with Crossref and the publishers' notices. Seven are
  retractions; Results in Engineering 10.1016/j.rineng.2025.106989 is an Elsevier removal
  (notice 10.1016/j.rineng.2026.110095), not a retraction or a withdrawal. Six share the same
  cause (facial images of children taken from the internet without verified diagnosis or
  documented consent). Addresses V4-03 and section 5.4.
- `data/n10_reassessment.csv` and `pipeline/sensitivity_analyses.py`: the four former N < 10
  exclusions with decision before and after, and the effect of the three re-included studies
  on the main denominators (`results/sensitivity_n10.txt`: eligible 30 to 27, ML architecture
  and supervised metrics 22 to 19, primary evidence 13 to 10). Addresses I-05.
- `data/codebook.csv`: definition, observed values and counting rule of the 168 variables of the
  nine data files. Addresses I-03.
- `data/rescreening_827.csv`, `pipeline/build_rescreening_matrix.py` and
  `pipeline/rescreening_agreement.py`: matrix for the retrospective re-screening of the 827
  title/abstract exclusions without recorded reason (planned for two reviewers; carried out in V4.1
  as an AI pre-screening verified by the authors, see below), with the
  abstracts available in the exports (244 records) and the Scopus queries to export the other
  582 abstracts (`results/scopus_eid_batches.txt`); agreement and Cohen's kappa are written to
  `results/rescreening_agreement.txt`. No reason is attributed to the original decisions.
  Addresses V4-01.
- `tests/test_consistency.py`: ten consistency tests (flow, deduplication re-run, matrices,
  retractions, N < 10 reassessment, re-screening matrix, full-text audit, CI(3) coding and
  codebook). Addresses V4-09.
- `data/fulltext_audit.csv`: the 99 full-text decisions with full-text source, evidence location,
  reviewers and a V4.1 double-check column. The evidence location is recorded for the 30 included
  studies (sections from `data/fulltext_coding.csv`), the 8 retracted or removed records (notice)
  and the 15 contextual studies (Supplementary Material S4, Section B); for the 46 exclusions it is
  pending. On 2026-11-27 the evidence of 12 exclusions was verified against the articles
  (section and quote), and later 19 more with the articles in PubMed Central or the abstracts and
  venue metadata in Crossref, and further rounds with SCImago, arXiv, Semantic Scholar and the
  publishers' pages; 4 remain pending (SCO-0923, IEEE-0006, IEEE-0023, IEEE-0028). The recorded
  reasons of SCO-0472 and ACM-0001 are wrong (both concern autistic children) and that of
  SCO-0894 is not supported by its abstract; the three are under review.
  SCO-0866 (ASC-Inclusion, IEEE Transactions on Games 2019) has an open copy in the Koc
  University repository, so its CI(4) reason does not hold; assessed with the author manuscript it
  is likely not eligible (no own metric of the facial model and facial training data not
  reported, CE(5)), pending a team decision; SCO-0909 keeps its CI(3)
  exclusion (no SJR quartile in 2019) and WOS-0119 its CI(4) exclusion (no open copy found). Vahabzadeh et al. (2018) has 8 participants
  (`data/n10_reassessment.csv`). Addresses V4-03.
- `data/sjr_contextual_coding.csv` and a CI(3) scenario in `pipeline/sensitivity_analyses.py`
  (`results/sensitivity_sjr.txt`): without CI(3) the corpus would grow from 30 to 36 studies,
  primary evidence from 13 to 17 and supervised metrics from 22 to 27; none of the six studies
  records an intraindividual series across sessions. Five rows come from the extraction matrix at
  commit 67f2a7b and Akın-Bülbül et al. (2024) from S4, Section B. Addresses I-09 and V4-05.
- `data/study_validity_coding.csv` (in progress): per study, relation to a clinical criterion,
  use in therapeutic decisions, tuning set and implementation level, with section and quote.
  Twenty-seven studies are fully coded, one partly and two are pending (Kurian and Tripathi 2024,
  Fan et al. 2025). The implementation level is recorded for all 30; with the rule of the README
  applied to the eleven V3.5 studies that had only totals, the distribution is no implementation
  4, offline evaluation 17, prototype 3, measurement on device 0, evaluation with end users 6 and
  longitudinal clinical validation 0, against 8, 14, 3, 0, 5 and 0 in V3.6; the manuscript table
  is to be corrected after a second check. Washington et al. (2022) chose the architecture by its performance on CAFE, the set used
  for the final evaluation, and Hwang et al. (2024) selected the top 40 features on the full data
  set before cross-validation. Addresses I-07, I-10, I-11 and 7-A.
- `supplementary/S8_sensitivity_analyses.pdf`: sensitivity to the former N < 10 exclusions and to
  CI(3), and description of the two planned Scopus searches (without the open access filter; 2018
  and 2026). Addresses I-05, I-09, V4-05 and V4-06.

### Changed (repository, 2026-11-27)
- `README.md`: repository structure, export checksums, deduplication check, N < 10 reassessment,
  retractions (seven retracted and one removed), re-screening of the 827 records, reproduction
  commands and Python requirements; the inter-rater line no longer announces an agreement
  coefficient that was not reported and states that the V3.5 kappa does not apply to later
  decisions.
- `supplementary/S1_search_strings.pdf`: corpus size corrected from 31 to 30 in Section 8 (Cicceri
  et al. 2026 left the corpus on 2026-11-12); retracted or removed wording; new Section 9 with the
  filters by platform, the scope of the strategy (open access filter in the four searches, Scopus
  2019-2025, databases not searched) and the planned sensitivity searches. Addresses section 6.1.
- `supplementary/S5_screening_reconstruction.pdf`: retracted or removed wording, notice and date of
  each of the 8 records in Section F, the re-screening of the 827 records in Section B, and the
  distribution of Section G corrected to the 30 eligible studies (prototype 4 to 3).
- `supplementary/S2_mmat_appraisal.pdf` and `supplementary/S4_stratified_synthesis.pdf`:
  retracted or removed wording.
- `prisma/PRISMA_2020.docx`: "Retracted or withdrawn" changed to "Retracted or removed";
  `prisma/PRISMA_2020.jpg` is exported again from this file.

### Added (inputs of 2026-11-27)
- `data/scopus-abstracts.csv`: abstracts of the 582 Scopus records of the re-screening, exported from
  Scopus in 12 queries of up to 50 EIDs (`results/scopus_eid_batches.txt`); `data/rescreening_827.csv`
  now has an abstract for 826 of the 827 records.
- `data/scopus-search-no-oa-2026-11-27.csv` (1,889 records) and
  `data/scopus-search-2018-2026-2026-11-27.csv` (305 records): the Scopus string without the open
  access filter and restricted to 2018 and 2026, run on 2026-11-27. `pipeline/build_new_search_sets.py`
  writes `data/update_search_candidates.csv` (323 new open-access records within the declared window:
  241 from 2018 and 2026 and 82 indexed after the original search), `data/sensitivity_non_oa.csv`
  (877 new subscription-only records) and `results/scopus_new_searches.txt`. Addresses V4-05, V4-06
  and I-35.
- `pipeline/import_screening.py`: loads the reviewers' screening workbooks into the three screening
  files and refuses two workbooks signed by the same reviewer.
- `supplementary/S7_longitudinal_matrix.pdf`: the seven dimensions of the operational definition of
  longitudinal monitoring for the 30 eligible studies; no study meets them together. Addresses
  V4-08, I-11 and 7-A.

### Changed (decisions of 2026-11-27)
- `data/retractions.csv`, S5 and README: reason of the Elsevier removal of ERAnet taken from its
  notice (dataset with images of patients without ASD diagnosis and without consent information).
- `data/screening_log.csv`, `data/fulltext_audit.csv` and S5: reasons corrected for SCO-0866 (CI(4)
  to CE(5)), ACM-0001 (CI(1) to CE(2)), SCO-0923 (CE(2) to CI(1)) and SCO-0472 (wording); the
  full-text exclusions are CI(1) 24, CE(3) 10, CI(3) 7, CE(2) 2, CI(4) 1, CE(5) 1 and CE(1) 1.
  The PRISMA box of reason 5 now reads "Review, no metrics/OA/dataset (n = 5)" in `prisma/PRISMA_2020.docx`; the JPG is exported again after the screening.
- `data/fulltext_audit.csv`: the evidence of the 46 full-text exclusions is complete.
- `data/study_validity_coding.csv`: the 30 studies are coded.
- README: implementation table corrected to 4, 17, 3, 0, 6 and 0 (V3.6: 8, 14, 3, 0, 5 and 0).
- S1 (Section 9) and S8 (Sections C and D): results of the two Scopus searches; screening pending.
- `CHECKSUMS.sha256`: SHA-256 of the three Scopus exports of 2026-11-27.
- `tests/test_consistency.py`: sixteen tests.

### Added (AI pre-screening and full-text check, 2026-11-27 and 2026-11-28)
- `data/ai_prescreening.csv`: title and abstract pre-screening of the 2,027 records (827 of the
  retrospective re-screening, 323 of the update search and 877 subscription-only records), with
  decision, criterion, evidence, method (keyword rule or title and abstract read), batch, date and
  tool (Claude, Anthropic, model claude-opus-5-5). Re-screening: 55 include, 60 unsure, 712
  exclude; update: 22 include, 20 unsure, 281 exclude; subscription-only: 143 include, 100 unsure,
  634 exclude. Declared as AI-assisted screening; every eligible record is verified by a reviewer.
- `data/fulltext_new_candidates.csv`: full-text eligibility of the 157 include or unsure records of
  the re-screening and the update search, with SJR quartile from the SCImago annual files, open
  access status from OpenAlex, sample, modality and model, metric, Kaggle flag, source and method.
  Result: 59 eligible, 95 excluded and 3 retracted (closed on 2026-11-28 with the SJR 2023 file,
  the PDFs saved by the first reviewer and the team decisions). New retractions: 10.1038/s41598-025-28819-4 (2 March 2026),
  10.3390/electronics14091822 (14 October 2026) and 10.3389/frobt.2022.713964 (15 May 2026), all
  for facial images of children without verified diagnosis or consent; 10.2196/72115 has an
  expression of concern. `data/retractions.csv` and `data/screening_log.csv` are updated when the
  final flow is closed.
- `data/extraction_update.csv`: AI extraction of the 59 eligible records (first author and year, venue,
  SJR quartile, provisional domain D1 to D4, sample, dataset category and Kaggle flag, modality, model,
  validation, partition unit, main metric, ethics and consent, deployment, sessions and provisional
  implementation level, with the source read). 58 from the full text (7 PDFs saved by the first reviewer on
  2026-11-29) and 1 from the abstract (SCO-0316: the journal server did not respond and no other copy
  was found). Domains: D4 34, D2 12, D1 11, D3 2; implementation:
  offline 49, end users 7, prototype 3; 18 use Kaggle or web-scraped child face images. Pending
  verification by the authors.
- `data/extraction_update.csv`: provisional MMAT 2018 appraisal (category 3, criteria 3.1 to 3.5) and
  leakage risk of the 59 records, with the rules stated in `mmat_basis`. Representativeness Y 22, N 3,
  ND 34; confounding and leakage Y 19, N 25, ND 15; leakage risk low 19, high 25, unclear 12, not
  applicable 3. Pending verification by the authors.
- V4.1 corpus of 89 studies (decision of 2026-11-29 to merge the 59 new eligible records): `data/corpus_v41.csv`
  lists each study with its origin (30 from V3.6, 43 from the retrospective re-screening, 16 from the
  update search); `data/extraction_master.csv` and `data/fulltext_coding.csv` have 89 rows, the 59 new
  ones coded provisionally from `data/extraction_update.csv` (challenge and limitation flags by keyword
  co-occurrence in the full text); `data/screening_log.csv` keeps the V3.6 decision and adds
  `decision_v41`, `criterion_v41`, `stage_v41` and `source_v41` (included 73 of the 1,396, contextual 15,
  retracted 11); `data/retractions.csv` has 11 rows (three new: Scientific Reports, 2 March 2026;
  Electronics, 14 October 2026; Frontiers in Robotics and AI, 15 May 2026). Tests adapted (16 pass).
- Corrections after the repository review of 2026-11-29: README and CHANGELOG no longer describe the
  re-screening of the 827 as done by two independent reviewers (it was an AI pre-screening verified by
  the authors); `pipeline/import_screening.py` now reads the authors' verification workbook into
  `data/verification_authors.csv` and `pipeline/rescreening_agreement.py` reports the agreement and
  kappa between the AI decisions and the authors; `pipeline/compute_frequencies.py` expects the 89
  studies; the challenge and limitation flags of the 59 new studies were checked sentence by sentence
  (30 of the 89 studies state at least one challenge); `data/study_validity_coding.csv` and
  `data/sjr_verification.csv` include the 59 (SJR Q1 30, Q2 14, Q3 12, Q4 3); LaTeX sources of S1 to S8
  added in `supplementary/src/`; local R session files removed.
- `data/sensitivity_non_oa_sjr.csv`: SJR quartile of the 243 subscription-only records marked include
  or unsure; 77 have a quartile in their year (44 include, 33 unsure).
- `data/codebook.csv`: variables of the two new files; `tests/test_consistency.py`: three tests check
  that the pre-screening covers the 2,027 records, that the full-text set equals its include and
  unsure records and that the extraction covers every eligible record.
- Figures 2 to 8 regenerated with the 89 studies (2026-11-29): `results/fig_2_mmat.png` to
  `results/fig_8_temporal.png`; axis ticks every 10 studies in figures 4, 5 and 7;
  `scripts/fig_6_datasets.R` adds the categories "Public eye-tracking datasets", "Public FER datasets
  (CK+, FER-2013, RAF-DB, MMI)" and "Multimodal Autism Dataset (public)" and shortens the labels of
  small cells; README figure denominators updated.
- `prisma/PRISMA_2020.docx` updated to the V4.1 flow (2026-11-29): 4,114 records identified (1,920 and
  2,194 of the Scopus update), 1,518 duplicates or already identified, 877 subscription-only records kept
  for the sensitivity analysis, 1,719 screened, 1,463 excluded by title and abstract, 256 reports in full
  text, 141 excluded, 11 retracted or removed, 15 contextual, 89 eligible. The JPG is exported by the
  authors.
- Supplementary Materials S2, S3, S4, S5, S7 and S8 rebuilt (PDF and `supplementary/src/`): a section for
  the 59 studies added in V4.1 in S2 (MMAT and leakage risk), S3 (data sources), S4 (synthesis by domain)
  and S7 (studies with more than one session); S5 Section H with the re-screening and update search flow,
  the three new retractions and the 157 full-text decisions; S8 Sections C and D with the results of the
  open access and temporal window analyses. S6 is updated with the manuscript.
- `README.md`: selection flow, corpus composition, domains and result tables recomputed for 89 studies.
- `data/longitudinal_update.csv` (2026-11-29): the seven dimensions of longitudinal monitoring coded with
  an AI tool from the full text for the 10 studies added in V4.1 that describe more than one session; none
  reports test-retest reliability or responsiveness to change. S7 reports the matrix; pending verification
  by the authors. `data/extraction_update.csv`: sample of Faria and Ayrosa (2025) corrected to 25 children
  with ADHD and 15 with ASD (S3 and S4 rebuilt). `data/codebook.csv`: variables of the new file.
- `CHECKSUMS.sha256` (2026-12-01): SHA-256 of the two V4.1 PDFs compiled in Overleaf from the Wiley and
  Elsevier templates (88 studies, 129 references); the line of the anonymised PDF of the earlier Elsevier
  submission package was removed because the target journal is now DCID, whose submission file is a Word document.
  In both manuscripts the citations inside each group were sorted by reference number.
- Final review of 2026-11-30: `data/rescreening_827.csv` now carries the final decision and criterion of each of the
  827 records (712 excluded, 115 to full text) taken from `data/ai_prescreening.csv`, and its reviewer columns are
  documented as not used; the seven records with a pending SCImago 2023 quartile were completed from the 2023 file
  (all excluded under other criteria); the second check of the earlier full-text decisions in
  `data/fulltext_audit.csv` is recorded as declared by the authors, without a row-level record; status texts in
  `data/study_validity_coding.csv` and `data/fulltext_coding.csv` updated; `requirements.txt` added; wording of S2,
  S3, S4, S7 and S8 corrected and the PDFs recompiled. `scripts/fig_1_prisma.py` added: it redraws `prisma/PRISMA_2020.jpg` at
  3000 px wide with the same boxes and figures as `prisma/PRISMA_2020.docx` (the earlier JPG was 781 px wide).
- `data/verification_coding_authors.csv` (2026-11-30): two authors (C.A.P.S. and J.M.C.M.) verified against the full
  texts the extraction, the MMAT appraisal, the input representation, the implementation level and the development
  coding of the 58 studies added in V4.1, with the tool's value in view, and agreed with the 58 rows. An additional
  automated check of the 52 studies with a stored full text found the sample and main metric figures of every row in
  the article; one sample description was made exact (Xing and Ding 2026: 2,936 images). `coding_status` updated in
  the three update files; the design dimensions, declared limitations, leakage risk, confidence-interval counts and
  nine rows of the longitudinal matrix remain not verified individually. S2, S3, S4 and S6 recompiled.
- `supplementary/S6_claim_evidence_matrix.pdf` and its source (2026-11-30): the audit of the previous version is kept
  as Section A and a Section B lists the 19 claims whose numbers or scope change with the 88 studies of V4.1
  (updated, scoped to the 30 studies of the previous version, or added).
- `data/input_feature_update.csv` (2026-11-30): input group, specific feature category and design dimensions (acquisition, temporal modelling, fusion and execution platform) of the 58 studies added in
  V4.1, with the evidence used for each assignment (AI coding, pending verification by the authors). While building it,
  `input_group` in `data/extraction_master.csv` was corrected from facial descriptor extraction to end-to-end learning
  for five studies after checking the full text (Talaat 2023, Chong 2020, Li 2019, Zhao 2025 and Sujatha 2026). The
  input groups become 48, 36, 3 and 1; `results/fig_7_input.png` and the README table were regenerated.
- `data/development_coding_update.csv` (2026-11-29): internal partition technique, hyperparameter search and
  class imbalance technique of the 59 studies added in V4.1, coded with an AI tool by keyword search of
  the full text; Farhah (2024), with only the abstract accessible, is marked as not coded for the last two
  variables. Pending verification by the authors.
- Sensitivity analyses recomputed on the 89 studies (2026-11-29): `results/sensitivity_n10.txt` (89 to 86)
  and `results/sensitivity_sjr.txt` (89 to 95); `pipeline/sensitivity_analyses.py` reports the 29 reports
  excluded at CI(3) in V4.1 that were not coded, so the scenario without CI(3) is partial (between 95 and
  124 studies). S8 Sections A and B and the README updated.
- S1 and S5 (2026-11-29): S1 adds the V4.1 rows to the table by platform (eligible corpus: Scopus 80, Web
  of Science 7, IEEE Xplore 2) and the result of the update search; S5 Section B describes the
  re-screening as made with an AI tool and pending verification, in place of two independent reviewers.
- Corrections after the full repository review (2026-11-29): `data/extraction_master.csv`, Al-Nafjan et al.
  (2023) has `supervised_metrics` 0 because it reports engagement percentages against therapist ratings
  and no classification metric (denominator of the metrics figure and table 79 to 78; figure 5,
  `results/sensitivity_*.txt`, S8 and README updated); metric flags corrected for Chong et al. (2020) and Jiang et al. (2020) (no accuracy value) and Kausch et al. (2026) (F1 reported), so accuracy is reported by 72 of 78 studies and F1 by 38; `data/fulltext_coding.csv`, the longitudinal fields
  of the 10 studies with more than one session now equal `data/longitudinal_update.csv`.
- Verification by the authors imported (2026-11-30): `data/verification_authors.csv` with the answers of the
  first reviewer (C.A.P.S.) to 169 decisions of the AI tool (59 eligible studies, 10 of the 95 full-text
  exclusions and 100 of the 993 title and abstract exclusions, the last two drawn at random); agreement in
  the 169 (`results/rescreening_agreement.txt`). README, S1 and S5 state it as a verification with the
  decision of the tool in view, not as an independent double screening. `prisma/PRISMA_2020.jpg` exported
  by the authors with the V4.1 flow.
- Team decision of 2026-11-30: Tang et al. (2020, SCO-0761) excluded under CI(1) on the recommendation of
  the AI tool, accepted by C.A.P.S., because its high-risk group is defined by a positive M-CHAT screening
  without a clinical ASD diagnosis (consistent with SCO-0174). The eligible corpus of V4.1 has 88 studies
  (30 of V3.6 and 58 added): rows removed from `data/extraction_master.csv`, `data/fulltext_coding.csv`,
  `data/study_validity_coding.csv`, `data/extraction_update.csv`, `data/development_coding_update.csv`,
  `data/corpus_v41.csv` and `data/sjr_verification.csv`; decision changed in
  `data/fulltext_new_candidates.csv` (58 eligible, 96 excluded, 3 retracted) and `data/screening_log.csv`.
  Denominators: 88 eligible, 80 with ML architecture, 77 with supervised metrics, domain D4 44,
  translational 53, 29 with a stated challenge. Figures 2 to 8, PRISMA, README, S1 to S5, S7, S8, the
  sensitivity results and the tests updated.
- `data/verification_authors.csv` re-imported with the two reviewers who filled the workbook together
  (C.A.P.S. and J.M.C.M.); `data/longitudinal_update.csv` records that Table 6 of Dantas and Nascimento
  (2022) was checked against the article by C.A.P.S.
- `README.md`: ORCID of the six authors added (2026-11-30); `prisma/PRISMA_2020.jpg` exported again with
  the flow of 88 studies.
- MMAT criterion 3.4 of the 58 added studies recoded (2026-11-30): the provisional rule based on the
  partition unit did not match the criterion applied to the 30 studies of V3.6 (control of confounders).
  The judgement now follows that criterion (Y 11, N 20, ND 27; before Y 18, N 25, ND 15), with the
  evidence in `mmat_basis` of `data/extraction_update.csv`; `data/extraction_master.csv`, figure 2 and S2
  updated. AI coding by keyword search, pending verification by the authors.
- `data/extraction_master.csv` (2026-11-30): `translational` set to 0 for Nag et al. (2020) and Jiang et al.
  (2020), of domain D3, because the subset is defined only for D1, D2 and D4 (translational relevance 53
  to 51: D1 15, D2 13, D4 23); sensitivity results, S8 and README updated.
- `data/extraction_master.csv` (2026-11-30): model family corrected for Du et al. (2026) and Kayış et al.
  (2026), both Traditional ML by the definition of the families (CNN / Deep Learning 56, Traditional ML 22,
  Computer Vision pipelines 2; ensembles 16 of 80); figure 4, README, S8 and sensitivity results updated.

### Commits
- `7ec4c6e` 2026-11-30 feat: V4.1 corpus of 88 studies with re-screening, update search, verification log, new coding files, figures, S1 to S8 and consistency tests
- `v4.1` 2026-11-30 docs: record commit 7ec4c6e and close V4.1 (closing commit of V4.1; its hash is the target of tag `v4.1`)

---

## [V3.6] - 2026-11-07

Responds to the advisory review of 2026-11-04 (observations I-01 to I-12, N35-01 to N35-06,
N36-01 to N36-06 and the closure plan).

### Added
- `data/extraction_master.csv`: study-level extraction matrix for the 21 eligible studies
  (domain, MMAT judgements, ML architecture, model family, ensemble configuration,
  supervised metrics, dataset category, input representation, methodological challenges,
  primary evidence and translational relevance). Addresses advisory I-12, N36-02 and
  closure plan item 05.
- `scripts/compute_frequencies.py`: computes every figure frequency from the extraction
  matrix, checks the manuscript denominators (21 eligible, 20 MMAT-appraised, 17 with ML
  architecture, 14 with supervised metrics, 13 with numeric values, 11 primary evidence,
  11 translational, 11 with at least one stated challenge) and writes
  `scripts/figure_data.js`.
- `LICENSE` (MIT, code) and `LICENSE-DATA.md` (CC BY 4.0, extraction data, figures,
  supplementary materials and documentation), with the raw database exports explicitly
  excluded. Addresses advisory N36-04.

### Changed
- All seven figure scripts now read the extraction matrix instead of embedded counts:
  `fig_2_mmat.html`, `fig_3_challenges.html` and `fig_8_temporal.html` read
  `figure_data.js`; `fig_4_architectures.R`, `fig_6_datasets.R` and `fig_7_input.R` read
  the CSV in R; `fig_5_metrics.py` reads it in Python. Axis denominators are also computed.
  The regenerated figures are pixel-identical to the published ones (verified for
  Figures 2, 3, 4, 5, 7 and 8; Figure 6 verified on its data frame).
- README: repository structure, figure reproduction steps, data availability statement
  and per-object license table added; citation status changed from "[Submitted for
  publication]" to "Manuscript in preparation". Addresses advisory N36-05.

### Added (screening reconstruction, 2026-11-08)
- `scripts/deduplicate_records.py` and `data/records_deduplicated.csv`: reproducible
  deduplication of the four exports (DOI first, then normalized title and year). Result:
  1,920 records, 524 duplicates, 1,396 unique records. The V3.5 flow reported 1,002
  duplicates and 913 screened records; 479 unique records had been removed without a
  documented reason. Addresses advisory 1-B, N35-05 and closure plan item 01.
- `data/ACM-data.csv`: the five ACM records, previously only inside the workbook, with
  their V3.6 decision. CI(4) no longer applies because the ACM Digital Library has been
  fully open access since 2026-01-01. Addresses advisory 2-B and 2-C.
- `data/screening_log.csv`: stage, decision, criterion and reason for each of the 1,396
  unique records, including the 99 full-text decisions. Addresses advisory 1-C.
- `supplementary/S5_screening_reconstruction.pdf`: deduplication method, screening counts,
  full-text decision table, explicit scope criterion, extraction and MMAT of the added
  studies, data provenance risk of Kaggle and web collections and technological readiness
  of the added studies. Addresses advisory I-01, I-11 and 5.3.

### Changed (screening reconstruction, 2026-11-08)
- Eligible corpus updated from 21 to 36 studies after screening the 479 omitted records
  and re-assessing the 51 full-text exclusions of V3.5 with recorded reasons. The former
  criterion of fewer than 10 participants was removed. The scope criterion CI(1) was made
  explicit (the study must use or evaluate an automated analysis of the face or gaze) and
  applied to all studies: it removed Reed et al. (2021) and Almeida et al. (2019) from the
  V3.5 corpus and six re-screened studies without automated facial or gaze analysis.
  Domains: D1 12, D2 6, D3 6, D4 12. Denominators: 36 MMAT-appraised, 28 with ML
  architecture, 25 with supervised metrics, 24 with numeric values, 18 primary evidence,
  21 translational, 21 with at least one stated challenge. The V3.6 coding of the 17
  added studies is first-reviewer coding pending a second reviewer.
- `data/extraction_master.csv`: 17 rows added, 2 rows removed and a `coding_notes` column;
  two dataset categories added (web videos, own non-ASD training data). Row ids are kept
  as stable identifiers and are therefore not consecutive.
- `scripts/compute_frequencies.py`: expected denominators updated; year axis derived from
  the data instead of a fixed range.
- Figure scripts: axis limits computed from the data and empty categories omitted. All
  seven figures regenerated from the 36-study extraction matrix.
- `prisma/PRISMA_2020.jpg` and `prisma/PRISMA_2020.docx`: flow diagram redrawn with the
  reconstructed counts.
- Supplementary Materials S1 to S4 updated to the 36-study corpus. S1: distribution by
  platform at each stage, deduplication method, ACM decision and screening reconstruction.
  S2: MMAT table for the 36 studies, including the randomised trial category. S3: SSBD
  and web videos appraised, ALSPAC removed. S4: domain tables, longitudinal tracking audit
  and coding matrix for the 36 studies.
- README and `LICENSE-DATA.md`: selection flow, corpus, domains, results tables,
  technological readiness, principal finding, new files and license scope updated.

### Changed (coding verification, 2026-11-09)
- Pending coding of the added studies verified against the full texts. Han et al. (2022):
  accuracy of the fused model 95.56% (92.5% is its sensitivity), 10-fold subject-independent
  stratified cross-validation, ROC/AUC reported; recall and AUC flags set. Carpenter et al.
  (2020): LASSO-selected logistic regression with leave-one-out cross-validation; model
  family changed from Computer Vision / Eye-tracking to Traditional ML. Kalantarian et al.
  (2019): 8 boys with ASD, single session, 7 emotion categories, ensemble of commercial
  classifiers; ensemble flag set. Kurian and Tripathi (2024): 4 classes (happy, sad,
  neutral, meltdown), SSBD (75 children) plus YouTube videos, hold-out test set of 80
  samples. Pliska et al. (2025): no cross-validation or hold-out reported. Fan et al.
  (2025): classifier trained on the 7 FER-2013 classes, evaluated on 4 emotions.
- Figures 4, 5 and 8, README tables, `scripts/figure_data.js`, Supplementary Materials S4
  and S5 regenerated. Architecture families: CNN 19, Traditional ML 6, Computer Vision /
  Eye-tracking 3 (7 ensemble). Metrics: Recall 8, AUC 7.

### Changed (final repository audit, 2026-11-09)
- `data/extraction_master.csv`: `record_id` and `doi` columns added, linking each eligible
  study to its row in `data/screening_log.csv`; coding note added to Sariyanidi et al.
  (2025), whose supervised metrics are reported only in graphical form.
- `data/screening_log.csv`: the 19 studies kept from V3.5 now name the study in their
  inclusion reason, and the 9 contextual studies name the study and the criterion that
  places them outside the eligible set (adult sample, CE(3) or CI(3)).
- `scripts/fig_5_metrics.py`: console message translated to English.
- `.gitignore` added so that the PDF copies written by the figure scripts, Python caches
  and R session files are not committed.
- Supplementary Material S5: extraction note updated after the full-text verification.
- README: description of the extraction matrix updated; the two workbooks in `prisma/`
  are identified as V3.5 records kept for traceability.

### Changed (metric flags after manuscript update, 2026-11-10)
- `data/extraction_master.csv`: Voss et al. (2019) now counts as reporting supervised
  metrics (embedded emotion classifier with 72% accuracy; on-phone speed of 15-20 frames
  per second and recognition within 100 ms recorded in the coding note); Wang et al.
  (2025) now counts as reporting precision and recall (per-class values) and its note
  records the 95% bootstrap confidence interval of the accuracy.
- `scripts/compute_frequencies.py`: expected denominators updated to 26 studies with
  supervised metrics and 25 with numeric values; `scripts/figure_data.js` and
  `results/fig_5_metrics.png` regenerated (ACC 23, F1 13, Recall 9, AUC 7, Precision 6;
  n = 26).
- README: RQ2 and RQ3 bases, metric table and denominator check updated.

### Changed (repository layout and formats, 2026-11-10)
- `prisma/PRISMA_2020.docx` and `prisma/PRISMA_2020.jpg`: the official PRISMA 2020
  template used up to V3.5 is restored, with the V3.6 counts (1,920 identified; 524
  duplicates; 1,396 screened; 1,297 excluded; 99 assessed; 46 excluded in full text;
  8 retracted or withdrawn; 9 contextual; 36 eligible).
- `pipeline/`: new folder for the processing code (`deduplicate_records.py`,
  `compute_frequencies.py` and the generated `figure_data.js`), so that `scripts/` holds
  only the figure scripts. The HTML figures read `../pipeline/figure_data.js`.
- Figure scripts no longer write PDF copies; `results/` holds only the PNG figures.
- Supplementary Material S4: column widths of Section A fixed so the table fits the page.
- Supplementary Material S5: rebuilt in LaTeX with the same format as S1 to S4; adds the
  table of retracted or withdrawn records and the readiness table.
- README and LICENSE-DATA: paths updated; `.gitignore` excludes Office lock files.


### Fixed (repository audit, 2026-11-10)
- Supplementary Material S4: Shi et al. (2022) recorded 19 in-home sessions in total
  (4 children), not per child; setting of Wang et al. (2025) and Silva et al. (2021)
  harmonised with the manuscript (rehabilitation classroom, robot therapy); SSBD size
  stated as 75 videos; empty footnote of the former Reed et al. entry removed and the
  following footnotes relabelled.
- Supplementary Material S5: wording of the opening sentence.
- README: RQ3 base set to 26 studies (25 with numeric values), clinical performance
  values by domain updated, Fan et al. 97.6% described as feedback accuracy, the four
  retractions found in V3.6 described, and the Shi et al. session count corrected.
- CHANGELOG: the six earlier entries without a commit hash were manuscript-only changes
  made in Overleaf and are now labelled as such.

### Changed (audit of criterion CI(3), 2026-11-10)
- Criterion CI(3) audited against the SCImago edition of the year of first online
  publication of every included study, every contextual study and the records excluded
  for CI(3) (advisory I-09). New file `data/sjr_verification.csv` records source type,
  best quartile and SJR for each of them. The 31 remaining eligible studies have a
  quartile from Q1 to Q3; the 2026 study uses the 2025 edition.
- Five V3.5 studies whose venue had no SJR quartile in the year of publication moved to
  contextual evidence, as Akın-Bülbül et al. (2024) had in V3.5: Rudovic et al. (2018),
  Science Robotics (first quartile in 2019); Dapogny et al. (2019), Frontiers in Computer
  Science (first quartile in 2022); Rudovic et al. (2019), ICMI 2019 proceedings;
  Sholikah et al. (2024), Procedia Computer Science (proceedings); Sariyanidi et al.
  (2025), IEEE FG 2025 (not indexed). Eligible corpus 36 to 31 (D1 10, D2 4, D3 6, D4 11);
  contextual evidence 9 to 14; ML architecture 28 to 23; supervised metrics 26 to 22
  (numeric 25 to 22); primary evidence 18 to 14; translational relevance 21 to 18; studies
  with at least one stated challenge 21 to 18.
- IEEE-0006 reassigned from CI(3) to CE(3): the 2025 edition of IEEE Access applies to it as
  to Cicceri et al. (2026), and the study uses only health-insurance administrative
  records. Full-text exclusions: CE(3) 9 to 10, CI(3) 8 to 7; total unchanged (46).
- Model family "Computer Vision / Eye-tracking" renamed "Computer Vision pipelines" in the
  extraction matrix, `pipeline/compute_frequencies.py`, `scripts/fig_4_architectures.R`
  and `scripts/fig_8_temporal.html` (advisory I-02).
- Figures 2, 3, 4, 5, 7 and 8 regenerated from the matrix; Figure 6 is regenerated with
  `scripts/fig_6_datasets.R`.
- Supplementary Materials S1 to S5 and `prisma/PRISMA_2020.docx` updated to 31 eligible and
  14 contextual studies. S5 Section G and the README use nominal, non-cumulative categories
  of implementation and validation evidence instead of readiness levels (advisory I-10).

### Added (declared limitations, 2026-11-11)
- Columns `lim_ecological`, `lim_imbalance_sampling`, `lim_annotation` and
  `lim_interpretability` added to the extraction matrix. The 14 studies kept from V3.5
  were recoded from their full texts with the rule used for the 17 added studies, because
  the V3.5 coding kept only totals. Result for 31 studies: 27, 11, 10 and 1.
- `data/sjr_verification.csv` extended to the four remaining records excluded for CI(3)
  (ACII Workshops 2023, CSEDU 2023, IEEE SMC Magazine 2021 and AICCONF 2024, none with an
  SJR quartile) and to IEEE-0006, which meets CI(3) and is excluded for CE(3). The
  verification now covers all 45 records named in the manuscript.

### Added (claim-evidence audit, 2026-11-11)
- `supplementary/S6_claim_evidence_matrix.pdf`: every claim of the Discussion and the
  Conclusions that states a number, cites a study or uses evaluative, causal or
  transferability wording, with its citations, the evidence in the extraction matrix, the
  manuscript tables or S3 and S4, and its status (advisory I-08). 52 claims: 32 supported,
  15 corrected in the manuscript and 5 with a citation fit check pending against the full
  texts.
- Manuscript table numbers corrected in S2 (dataset quality evaluation, Table 5) and S4
  (stratified synthesis, Table 22); both had cited the LaTeX label instead of the printed
  number.

### Changed (full-text audit, 2026-11-12)
- The 31 eligible studies were checked against their full texts (Europe PMC, PMC, publisher
  pages and open PDFs read in the browser; the arXiv version for Shi et al. 2022). New file
  `data/fulltext_coding.csv` records, per study, the partition unit, leakage risk, external
  validation, test size, longitudinal variables and a concurrent coding of acquisition,
  representation and model components, each with the section or page of the article that
  supports it (advisory I-01, I-03, I-11 and closure plan item 03). Johnson et al. (2025)
  and Fan et al. (2025) were read from the publisher PDFs supplied by the authors of this
  review, because the publisher page requires a human verification step.
- Cicceri et al. (2026) moved to contextual evidence under CE(3): it analyses only hand
  keypoints to detect pointing gestures, without facial or gaze analysis. Eligible corpus
  31 to 30 (D2 4 to 3); contextual evidence 14 to 15; ML architecture 23 to 22; primary
  evidence 14 to 13; translational relevance 18 to 17. `data/screening_log.csv`,
  `data/sjr_verification.csv`, the extraction matrix, `pipeline/compute_frequencies.py`
  (denominators and a 2026 column kept at zero), S1 to S6, the PRISMA diagram text and
  the README were updated.
- Metric flags added from the full texts: precision and recall of Radocaj et al. (2025)
  and Hassan et al. (2025), recall of Hwang et al. (2024) and Silva et al. (2021), AUC of
  Hassan et al. (2025) and Silva et al. (2021). Supervised metric counts after these
  flags: ACC 20, recall 13, F1 11, AUC 9, precision 8 (final counts in the Johnson et al.
  item below).
- Hassan et al. (2025): the 95.6% accuracy coded before is the training cross-validation
  score; the held-out test on 8 participants reports 84.0%. Partition coded as subject
  (46 training, 8 test participants).
- Silva et al. (2021) report seven robot sessions with per-session results for each child
  (S4 had one session); Voss et al. (2019) measure at intake, 6 and 12 weeks (S4 had two
  time points). Hwang et al. (2024) and Carpenter et al. (2020) select variables on the
  full sample before cross-validation (leakage risk potential).
- S6 updated: 52 claims, 17 supported, 33 corrected, 2 with a fit check pending; the
  ecological momentary assessment sentence and the interpretability sentence of Section 7
  are resolved with the full texts of Johnson et al. and Shi et al.
- Johnson et al. (2025), full text: the classifier reports F1 67.79%, precision 67.93% and
  recall 67.83% besides accuracy on the 4,000 AffectNet validation images (table 3 of the
  article); flags added, so the supervised metric counts become ACC 20, recall 14, F1 12,
  AUC 9, precision 9. The article does not discuss model interpretability (it refers to
  how people read expressions), so `ch_interpretability` changes from 1 to 0: one study
  (Alam et al.) states that challenge. Its partition is the AffectNet training and
  validation split (hold-out 13, not specified 1), and its 48 participants (15 with ASD,
  school and university students) rate original and enhanced images; they are not the
  test set of the classifier.
- Fan et al. (2025), full text: three to seven 30-minute sessions per child over three
  weeks with pretest and posttest (sections 4.2 and 4.3 of the article; S4 had two time
  points); the CNN is trained on CAFE and FER-2013 combined and augmented to improve the
  balance of expressions (section 3.2.1 of the article), so Fan et al. is counted under
  augmentation with a declared balancing purpose (balancing not specified 15 of 22). The
  97.6% is the accuracy of the AI feedback on 330 clips reviewed by specialists (section
  5.4 of the article); the test accuracy of the CNN is not reported.
- Figures 2, 3, 4, 5, 7 and 8 regenerated from the 30-study matrix (denominators n = 30
  and n = 22, Figure 8 with the 2026 column at zero). Figures 3 and 5 include the Johnson
  et al. changes. Figure 6 is regenerated with `scripts/fig_6_datasets.R`.
- `scripts/fig_4_architectures.R` and `scripts/fig_7_input.R` save with `bg = "white"`, so
  the PNG has a white background on every platform; on Linux, `ggsave` had written a
  transparent background that some viewers show as black.
- Second-reviewer verification (J.M.C.M.) of the re-screening, the extraction of the 17
  added studies and the recoded limitations recorded in the manuscript, S2, S4 and S5.
### Changed (citation style of the manuscript, 2026-11-13)
- Following the advisor's style rule, every citation group of the manuscript is sorted by
  reference number. In the running text and notes, groups that support a statement have
  at most two references (two groups were shortened: transfer learning in the
  Introduction and black-box models in Section 3); groups that enumerate every study of a
  stated set keep the complete list. All 71 references remain cited. S6 records the rule
  in its notes.

### Fixed (DOI check, 2026-11-13)
- The DOIs of the 45 eligible and contextual records in `data/screening_log.csv` were
  checked against the bibliography of the manuscript. One differs: the Web of Science
  export gives Akın-Bülbül et al. (2024, WOS-0236) the DOI
  10.31828/turkpsikoloji.1515430, which resolves to another article of the same special
  issue (Kaynar Yaman and Jurist); DergiPark gives 10.31828/turkpsikoloji.1537964, the
  DOI already used in the manuscript. Corrected in `data/screening_log.csv` and S5; the
  raw export `data/web-of-science-data.csv` and `data/records_deduplicated.csv` keep the
  exported value so that deduplication stays reproducible.
### Release (closure of V3.6, 2026-11-14)
- `CHECKSUMS.sha256`: SHA-256 of the three final PDFs compiled in Overleaf from the
  closed sources: the internal Wiley version (`willey.pdf`), the ElsArticle version
  (`elsarticle.pdf`) and the anonymised submission to Cognitive Systems Research
  (`manuscript_anonymised.pdf`). Addresses advisory I-04, N35-04 and closure plan item 06.
- Manuscript-only correction before compiling: RQ2 text and the note of the table of
  reported values said that seven studies report AUC; the extraction matrix gives nine
  (Shaik, Hassan, Alam, Aljbori, Vedantham, Shi, Silva, Carpenter and Han). Shaik et al.
  (2025) added to the list of AUC values obtained on images without clinical traceability.
- Figure 8 now ends at 2025: no eligible study has 2026 as year of first online
  publication, so the empty 2026 column and its asterisk were removed.
  `pipeline/compute_frequencies.py` no longer pads the series to the current partial
  year; `pipeline/figure_data.js` and `results/fig_8_temporal.png` regenerated. The
  manuscript caption of Figure 8 was updated, and the empty 2026 column of the
  manuscript table of model families by year was removed as well (totals unchanged).
- The first build of the anonymised manuscript (checksum recorded in `488ef63`) cut the
  bottom of Table 1 (eligible studies by domain) because the review option of elsarticle
  double-spaces tables. Tables 1 and 2 of that manuscript are now single-spaced; text,
  values and citations are unchanged. `CHECKSUMS.sha256` updated with the new PDF; the
  Wiley and ElsArticle PDFs are unchanged.
- The rebuild recorded in `57cbbff` still cut Table 1 of the anonymised manuscript. Built
  with the elsarticle class itself, single spacing was not enough (the table was 64 pt
  taller than the page), so Table 1 is now split over two consecutive pages (D1 and D2;
  D3 and D4, headed "Table 1 (continued)"). Text, values and citations are unchanged.
- Final proofreading of the manuscript sources (Wiley and ElsArticle): the author
  contribution statement no longer prints an em dash ("redacción (revisión y edición)",
  "redacción (borrador original)"); the reference of Peters et al. (2020) uses initials and
  the abbreviated journal name like the other 70; the em dash in the title of Shaw et al.
  (2025) is replaced by a colon, as in the APA list of the submission. No citation added,
  removed or moved. The bibliography style of the Wiley template (`wileyNJD-Chicago.bst`)
  printed a double comma before the last author ("Barman,, and Politis"), a comma between
  two authors ("Nagae, and Lee") and no space between journal and volume when the issue
  number is missing ("Front Psychiatry10"); the copy in the Overleaf project is patched in
  the name-list and journal-volume functions only. `CHECKSUMS.sha256` updated with the
  three rebuilt PDFs.
- Supplementary Material S6, rows 29 and 34, checked against the full texts (advisory
  I-08). Row 29: Voss et al. (2019) report a moderation effect of sex on the primary
  outcome and Manelis-Baram et al. (2025) test their outcome by sex and against ADOS-2
  severity, so the claim that no study disaggregates by sex or severity was false; the
  Discussion now says that subgroup analysis is exceptional (those two studies) and that
  no study was found with results by skin tone, ethnic origin or comorbidity. Row 34:
  among the 11 non-ensembled CNN studies, ImageNet weights are documented in Washington et
  al. (2022) and Johnson et al. (2025) and training on facial expression databases in Fan
  et al. (2025) and Chen et al. (2024), so ImageNet transfer learning is frequent but not
  predominant; the sentences of Sections 4 and 7.1 were changed accordingly and the
  Section 4 sentence now also cites Johnson et al. (2025) and Fan et al. (2025). S6 now has
  52 rows, 17 supported and 35 corrected, none pending. The anonymised submission does not
  contain these sentences and is unchanged; the Wiley and ElsArticle PDFs are rebuilt and
  `CHECKSUMS.sha256` updated.
- Tag `v3.6` moved from `c7cd7df` to the closing commit; no entry of V3.6 remains without
  a commit hash.
### Commits
- `d1fb7e6` 2026-11-07 feat: add extraction master and compute all figures from it, add licenses, update README
- `3791adb` 2026-11-08 feat: reconstruct screening flow with reproducible deduplication and explicit scope criterion
- `9c57aba` 2026-11-09 fix: verify coding of added studies against full texts
- `9e90c18` 2026-11-09 chore: link extraction matrix to screening log and finalize repository audit
- `67f2a7b` 2026-11-10 fix: count Voss and Wang metric flags and update metric denominators
- `32c5913` 2026-11-10 refactor: restore PRISMA template, move pipeline code and rebuild S4 and S5
- `4521e23` 2026-11-10 fix: correct Shi session count, harmonise S4 settings and update README values
- `a5a9b6c` 2026-11-10 fix: apply CI(3) to every venue, move five studies to contextual evidence and rename the CV family
- `1e1b9bf` 2026-11-11 feat: add declared-limitation columns to the extraction matrix
- `cd3db2e` 2026-11-11 data: record SJR verification of every CI(3)-excluded record
- `ecf7ed1` 2026-11-12 docs: add claim-citation-evidence matrix S6 and fix manuscript table numbers in S2 and S4
- `f9e0989` 2026-11-13 fix: check the eligible corpus against full texts and move Cicceri et al. to contextual evidence
- `ab38f69` 2026-11-13 docs: record commit f9e0989 and correct the DOI of Akın-Bülbül et al. in the screening log
- `c7cd7df` 2026-11-13 docs: record commit ab38f69 and note the citation style of the manuscript in S6
- `488ef63` 2026-11-14 docs: record commit c7cd7df, end Figure 8 at 2025 and add the SHA-256 checksums of the final PDFs
- `57cbbff` 2026-11-14 docs: record commit 488ef63 and update the checksum of the anonymised manuscript PDF
- `1b0457c` 2026-11-14 docs: record commit 57cbbff and the checksums of the corrected final PDFs
- `v3.6` 2026-11-15 docs: close the last two rows of S6, record commit 1b0457c and the checksums of the final PDFs (closing commit of V3.6; its hash is the target of tag `v3.6`)

---

## [V3.5] - 2026-10-20

V3.5 groups the advisory corrections of 2026-10-20 and two later minor revisions of the
same version (2026-10-29 and 2026-11-06). The advisory review of 2026-11-04 (manuscript
file labelled v3.6, repository up to commit `7d3c607`) corresponds to V3.5 including the
2026-10-29 minor revision and precedes the 2026-11-06 minor revision.

### Changed (minor revision, 2026-11-06)
- Eligible corpus reclassified from N=23 to N=21. Alsubai (2025) moved to contextual
  evidence for CE(3): its model consumes tweets, adult dementia records and toddler
  screening questionnaires, with no facial, video or gaze input. Akın-Bülbül et al.
  (2024) moved to contextual evidence for CI(3): Türk Psikoloji Dergisi is not indexed
  in SJR after 2019. Contextual evidence rises from 7 to 9; domain D4 falls from 7 to 5;
  the architecture base falls from 18 to 17 (Traditional ML from 3 to 2). The subsets of
  12 (supervised metrics), 13 (primary evidence) and 11 (translational relevance) are
  unchanged.
- Vedantham et al. (2025) reassigned from D1 to D4 according to its verified main task
  (autistic versus non-autistic facial images): D1 falls from 8 to 7, D4 rises from 5 to 6,
  and the primary evidence base (D1 + D2) falls from 13 to 12.
- Hassan et al. (2025) reassigned from D2 to D4: its verified outcome is the ASD level
  (classification) and the ADOS score (regression) of each child, that is, severity of the
  condition, which the manuscript defines as detection and not as therapeutic monitoring.
  D2 falls from 5 to 4, D4 rises from 6 to 7, and the primary evidence base (D1 + D2)
  falls from 12 to 11. Updated in S4 (Sections A, C.1 and C.2, note g and Section C text)
  and README.
- Supervised-metrics subset extended from 12 to 14 studies: Dapogny et al. (2019)
  (accuracy) and Alam et al. (2025) (accuracy, precision, recall, F1-score and AUC)
  report extractable metrics and meet the subset definition. Figure 5 and the README
  metrics table updated (ACC 13, F1 11, precision 5, recall 5, AUC 4), also counting the
  numeric accuracy and F1-score of Rudovic et al. (2019) (Tables 2 and 3 of the article). README no longer
  presents the 67.8% of Johnson et al. (2025) as a clinical-data value.
- Scopus temporal range documented as 2019-2025 (`PUBYEAR > 2018 AND PUBYEAR < 2026`),
  consistent with the year distribution of `data/scopus-data.csv`; Web of Science and
  IEEE Xplore remain 2018-2026. Updated in S1 and README.
- S1: three main searches plus the complementary ACM search; N=21 and 9; limitations
  cross-reference corrected to Section 2.9.
- S2: Section A reduced to 21 studies (16 Cat. 3, 3 Cat. 4, 1 Cat. 5, 1 outside MMAT);
  Section B extended to 9 studies; numbering aligned with S4; Vedantham et al. (2025)
  added to note 4; Levy et al. (2024) reason limited to adult participants; limitations
  cross-reference corrected to Section 2.9; MMAT domain for criteria 3.5/4.1 renamed
  "Intervention as intended and sampling strategy" (column Int.) to match the MMAT 2018
  wording.
- S3: "CT" replaced by "ND" throughout to match Table 18; ABIDE attributed to a
  contextual study (Xu & Ju, 2023); Kaggle withdrawal attributed to a comment by the
  dataset creator (10 May 2022); JEMImE corrected after verification against Grossard
  et al. (2018) and Dapogny et al. (2019): typically developing children only, with no ASD
  subgroup (D3 N/A, D7 157 children, D8 P), and both reported video counts stated
  (3,875 and 3,768); DREAM licence and DOI corrected to CC BY-NC-SA 4.0 and
  10.5878/17p8-6k13 (Swedish National Data Service); CK+ age range in D4 corrected from
  18-30 to 18-50 years (Lucey et al., 2010).
- S4: Sections A, B and C updated to N=21 and 9; shared numbering with S2 and removal of
  the contradictory #18 statement; internal planning language removed; verified values
  corrected: Shaik F1 84.2%; Aljbori accuracy 99.01% (table value, abstract reports
  99.82%) and 6 classes; Alam datasets (Kaggle + YTUIA, UIFID test), CNN ensemble and
  subject-independent split; Dapogny accuracy 81.9% and 4 classes; Hwang binary task
  (33 DD, 56 TD) with stratified validation; Leo without child-level partition;
  Vedantham et al. (2025) moved from D1 to D4 because its main task is autistic versus
  non-autistic classification (auxiliary emotion data relabelled into three classes);
  "CK++" typo corrected; Rudovic et al. (2019) reported with its numeric accuracy (82.3%)
  and F1-score (52.6%) for three engagement levels instead of graphical-only metrics;
  note added on Hassan et al. (2025) (95.6% corresponds to the 3D biomarker approach;
  97.36% and F1 95.56% with saliency maps); notes added on Johnson et al. (2025) (67.8% measured on
  AffectNet, seven classes) and Radočaj and Martinović (2025) (four FERAC classes;
  stated 80/20 stratified split versus inconsistent reported image counts).
- S4 Section C.2 validation column checked against the full texts: Shaik et al. (2025)
  No to Yes (stratified 5-fold cross-validation), Sariyanidi et al. (2025) N/A to Yes
  (leave-one-out by participant with nested cross-validation), Rudovic et al. (2018) N/A
  to No (per-child 40/20/40 split); Hassan et al. (2025) validation set to ND because
  the full text could not be accessed (note g); new note p. Hassan et al. (2025) later
  set to Yes after verifying the statement "a stratified cross-validation technique was
  used" in the article; folds and grouping by child remain unreported (note g).
- Figure 7 and README input features checked against the full texts: Leo et al. (2018)
  derives action unit intensities from facial landmarks and HOG (facial descriptor
  extraction, not algorithmic selection); Reed et al. (2021) uses emotion recognition test
  scores without any computational facial input and joins Almeida et al. (2019) in the
  renamed category "No computational facial input (system design or test scores)".
  Groups now 8, 7, 2, 2, 1, 1 (algorithmic descriptor selection 2 to 1).
- Figure 6: the five web-sourced studies (Shaik, Alam, Aljbori, Vedantham and Hosney)
  all train their main model on Kaggle autism collections, so "Kaggle ASD collections"
  rises from 4 to 5 and the "Kaggle FER" tile is removed; Vedantham et al. (2025) uses a
  generic Kaggle facial expression dataset only as auxiliary data. Totals unchanged
  (9 public, 12 private).
- PRISMA flow diagram (`prisma/PRISMA_2020.docx` and `.jpg`): eligible corpus 21,
  contextual evidence 9 with the CI(3) reason.
- Figures 2, 3, 4, 6, 7 and 8 regenerated for N=21 (Figure 2: n=20 appraised, domain
  label aligned with the MMAT 2018 wording;
  Figure 4: n=17; Figure 8: y-axis maximum set to 10 so the 10 and 11 tick labels no
  longer overlap). Figure 7 reflects the input-representation recoding of the 21
  eligible studies against the manuscript definitions.
- README: target journal corrected to Elsevier; `PRISMA_2020.docx` described as the
  editable flow diagram; exclusion criterion CE(5) added; technological readiness level 3
  renamed "Deployed prototype"; all tables and denominators updated to N=21; accuracy
  range of web-sourced studies corrected to 84.0% to 99.01% (five studies: Shaik, Alam,
  Vedantham, Hosney and Aljbori), four of which hold the four highest values of the corpus.

### Changed (minor revision, 2026-10-29)
- wileyNJD-Chicago.bib: cite key renamed from `Ramachandran2025` to `Vedantham2025`;
  first author of the referenced article is R. Vedantham (not Ramachandran).
  All `\cite{Ramachandran2025}` occurrences in the manuscript replaced globally
  by `\cite{Vedantham2025}`. Addresses naming note identified in the 2026-10-20 advisory (I-12).

### Changed
- abstract/transabstract (both versions): condensed to remove redundant clauses
  while preserving all advisory-required data points: counts 1,920/23/7/4/18/13/12,
  limitation percentages 6/23 26.1% and 5/23 21.7%, operational longitudinal
  finding with intraindividual change / test-retest / responsiveness,
  Section 1 reference, Datasets block and GitHub URL. Addresses advisory R34-01.
- tabrisk (Tabla 6): rows within domains D1 and D4 reordered by ascending citation
  number. D1: [2,7,8,11,18,19,30,45] (Radočaj raised before Sholikah; Aljbori and
  Vedantham raised before Leo). D4: [6,10,16,20,32,46] (Hwang second; Sariyanidi
  third; Hosney fourth; Akın-Bülbül fifth; Alam last). D2 was already in correct
  order [17,27,31,33]. Addresses advisory I-01.
- tabrisk (Tabla 6): Riesgo fuga column vocabulary corrected. Alto/Bajo removed;
  replaced by Potencial (superscript i, inferred from partition unit) and ND
  (undetermined). Demostrado reserved for audited evidence; no case qualifies in
  corpus. Addresses advisory §7.1 + §8 C2/C4.
- tabrisk note: `\cite{Collins2024,Moons2025}` added at two points: after "ND cuando
  no puede determinarse" and after "S o ND" for Calibración. Addresses advisory §8 C4.
- tabdim (Tabla Dimensiones Técnicas Complementarias): converted from `table` to
  `table*` for two-column span; `\parbox` wrappers and `[6pt]` vertical spacers
  removed; all `\cite{}` groups reordered ascending by citation number in each
  category (GPU, CPU, Móvil, Especializada, Inferida, Robot multimodal). Applied to
  both Wiley and ElsArticle versions. Addresses advisory I-01/I-12.
- fig3, fig5: converted from `figure` to `figure*` environment; `width=\columnwidth`
  replaced by `width=\textwidth` for two-column span. Applied to both versions.
  Addresses advisory I-12.
- ElsArticle D1 residual: Akın-Bülbül encoding corrected from `Ak{\i}n-Bülbül` to
  direct UTF-8 `Akın-Bülbül` in tabrisk.
- ElsArticle D3 residual: Scopus search string box header added
  (`\noindent\textbf{Cadena de búsqueda ejecutada en Scopus (rango temporal
  2018--2026)}`) before `\begin{quote}`.
- S4 Section C added: longitudinal tracking audit (N=23) and multi-label coding
  matrix for D1+D2. Addresses advisory §7.4 + I-11 + R34-05.
- tab7 note: single-criterion taxonomy for architectural families ("el origen de la
  representación que el modelo consume") verified present. Addresses advisory §8.1 C1.
- README: Scopus string bounds corrected to `PUBYEAR >= 2018 AND PUBYEAR <= 2026`;
  architectural families corrected ML Trad=2/Multimodal=4; N<10 reframed as
  post-hoc analytical note; search update note for 12 September 2026 added.
  Changelog section moved to this file. Addresses advisory I-04/R34-01.
- DOI/names audit completed from .bib: one critical key mismatch identified
  (Radocaz2025 vs Radocaj2025 in tabrisk); one naming note (Ramachandran2025 key
  with first author Vedantham). Addresses advisory I-12.
- fig_4_architectures.R: reclassified to 3-family taxonomy (CNN/Deep Learning,
  Traditional ML, Computer Vision/Eye-tracking); ggsave output paths corrected for
  fig_6_datasets.R and fig_7_input.R. fig_8 PNG regenerated. Addresses advisory I-02.
- scripts/fig_4, fig_6, fig_7: output directory paths updated; figure filenames
  unified to match results/ structure.
- fig_8_temporal.html: image extension corrected; Chart.js version details updated.
- README: authors and institution details updated; license section formatting corrected.

### Commits
- `b9b5860` 2026-11-07 docs(changelog): merge minor revisions of 2026-10-29 and 2026-11-06 into V3.5
- `083b802` 2026-11-07 fix: verify fig_7 input categories (Leo, Reed) against full texts
- `919ef7d` 2026-11-07 fix: set Hassan stratified validation in S4 after full-text check
- `2cd6ee5` 2026-11-06 fix: verify S4 validation column, merge Kaggle FER into Kaggle ASD in fig_6
- `1e75a8b` 2026-11-06 fix: move Hassan to D4 (ASD level task), correct CK+ age range in S3, web accuracy range in README, fig_8 y-axis
- `e3bd31c` 2026-11-06 fix: reclassify corpus to N=21, update S1-S4, regenerate figures 2-8, update PRISMA, README and CHANGELOG
- `manuscript (Overleaf)` 2026-10-29 fix(bib): rename cite key Ramachandran2025 to Vedantham2025; global replace in .tex
- `manuscript (Overleaf)` 2026-10-20 fix(abstract): condense RESUMEN and ABSTRACT preserving all advisory data points
- `manuscript (Overleaf)` 2026-10-20 fix(tabrisk): reorder D1 and D4 rows by ascending citation number
- `manuscript (Overleaf)` 2026-10-20 fix(tabdim): convert to table*, reorder cite groups, remove parbox spacers (Wiley + ElsArticle)
- `manuscript (Overleaf)` 2026-10-20 fix(figures): convert fig3 and fig5 to figure* with textwidth (both versions)
- `manuscript (Overleaf)` 2026-10-20 fix(elsarticle): correct Akın-Bülbül encoding D1; add Scopus box header D3
- `be918c2` 2026-10-29 Fix formatting in README license section
- `6b1c878` 2026-10-29 Update authors and institution details in README
- `d92e915` 2026-10-29 Fix image extension and update Chart.js details
- `dec9a2b` 2026-10-29 Change output directory and figure filenames
- `1f5ce31` 2026-10-29 fix(I-02): update fig_4 to 3-family arch, fix ggsave paths fig_6/fig_7, regenerate fig_8 PNG
- `486aede` 2026-10-20 Revise CHANGELOG for version 3.5 updates
- `56ea893` 2026-10-20 Revise README for clarity and accuracy
- `eaa6291` 2026-10-20 fix: apply advisory corrections I-01 to I-12, reclassify architectural families
- `8111c9e` 2026-10-19 Add files via upload
- `1398350` 2026-10-19 Remove changelog from README.md
- `8e1a78c` 2026-10-19 Revise changelog for version 3.5
- `56fa11f` 2026-10-19 Revise README for version V3.5 updates and clarifications
- `6a56285` 2026-10-19 Fix formatting issue in README.md
- `fce6fbd` 2026-10-19 Revise S4_stratified_synthesis.pdf description
- `d5c2b6f` 2026-10-19 Revise README for version 3.5 and update details
- `8c4fb8d` 2026-10-18 Correct publication year and update search details
- `f44c006` 2026-10-17 Update statistics in README.md
- `24cf135` 2026-10-16 Fix publication year range in query
- `d0edb4d` 2026-10-16 Revise data sources and methodology in README
- `495b870` 2026-10-16 Refine inclusion criteria and database descriptions

---

## [V3.4] - 2026-09-19

### Changed
- Ahmad et al. (2024) retraction confirmed (Healthc Technol Lett, 17 Aug 2026);
  eligible corpus finalized at N=23.
- Figures 1-8 regenerated; S1, S3 updated to reflect N=23.
- ACM Digital Library (n=5, all excluded CI(4)) and citation chasing (n=5, all
  excluded full-text Sep 2026) added to PRISMA flow and reverse_engineering.xlsx.
- S1 Scopus range corrected to >= / <=; CT replaced by ND throughout S2;
  Ahmad #18 excluded row added.
- Total identified updated to 1,920.

### Commits
- `a7fb297` 2026-09-19 Update ACM Digital Library exclusion details
- `ad06ea7` 2026-09-19 fix(prisma): clarify ACM exclusion label
- `84050fa` 2026-09-19 docs(S1): add ACM search (n=5), update total to 1,920, add search update section (N=23)
- `e2c8543` 2026-09-19 docs: update flow diagram to n=23, add ACM Digital Library (n=5) and citation chasing (n=5)
- `7d9968a` 2026-09-19 Update data sources and funding information in README
- `7b8ed3c` 2026-09-19 docs: add ACM Digital Library to reverse_engineering.xlsx
- `d7c9e18` 2026-09-18 fix: update S1 Scopus range; replace CT with ND; add Ahmad #18 excluded row
- `46be8bf` 2026-09-14 Merge branch main
- `fd79b85` 2026-09-14 fix: update eligible corpus to N=23 (Ahmad retracted Aug 2026), regenerate figs 1-8, S1, S3 and README
- `4602aca` 2026-09-14 Revise study counts and statistics in README
- `3b6c99f` 2026-09-05 docs(S1): update supplementary to document ACM search and citation chasing procedures

---

## [V3.3] - 2026-08-29

### Changed
- PRISMA-ScR + PRISMA 2020 methodology adopted as framework.
- Eligible corpus set at N=24 after separating 7 contextual studies from the former
  31-study corpus; reduced to N=23 in V3.4 after the retraction of Ahmad et al. (2024).
- Denomination "definitive corpus of 31" replaced by eligible corpus N=24 +
  contextual evidence N=7.
- S1-S4 translated to English; section cross-references aligned with manuscript.
- S4 full 31-study synthesis added; S2 ML-base column added; appraisal domains renamed.
- Architecture distribution updated to n=21 base.
- S3 judgements aligned with Table 18; denominators corrected in Tables 6, 15 and 19.

### Commits
- `64e0204` 2026-08-29 Merge branch main
- `dbcaa9d` 2026-08-29 fix: replace definitive corpus of 31 with eligible corpus N=24 and contextual evidence N=7
- `b8dcfc9` 2026-08-24 Revise title and overview for clarity on ASD review
- `0c9b4df` 2026-08-24 fix(v3): update figures 2-8 to N=24, regenerate S2/S4 with eligible/contextual split, recalculate all denominators
- `e7086b8` 2026-08-14 fix: add ML-base column and rename appraisal domains in S2
- `d8415e5` 2026-08-14 fix: update architecture distribution to n=21 base and regenerate outputs
- `d79c0c3` 2026-08-13 fix: align S3 judgements with Table 18 and correct denominators in Tables 6, 15 and 19
- `5761f5d` 2026-08-10 docs: translate S1-S4 to English and align section cross-references with the manuscript
- `31b4059` 2026-08-09 docs: update S1-S3 to new title and add S4 with full 31-study synthesis

---

## [V3.2] - 2026-08-03

### Added
- Supplementary materials S1 (search strings) and S2 (MMAT appraisal) added to repository.
- PRISMA materials restructured.

### Changed
- Performance metrics corrected in README.
- Funding information updated.

### Commits
- `69b7806` 2026-08-03 Add files via upload
- `656867a` 2026-08-03 docs: add supplementary materials S1 and S2
- `18e533c` 2026-07-31 Add files via upload
- `29e068a` 2026-07-31 Delete prisma/PRISMA_2020.jpeg
- `018d3c1` 2026-07-31 Delete prisma/PRISMA_2020.docx
- `3e5b6bf` 2026-06-30 Correct performance metrics in README.md
- `59682bc` 2026-06-30 Add files via upload
- `9c8914f` 2026-06-30 Delete results/sumburst.jpg
- `94392e2` 2026-06-23 Update funding information in README
- `3053869` 2026-06-23 Revise README for clarity and detail enhancement
- `22ef3d9` 2026-06-22 Add files via upload
- `b702968` 2026-06-22 Delete prisma/PRISMA_2020.jpeg
- `e490004` 2026-06-22 Delete prisma/PRISMA_2020.docx

---

## [V3.1] - 2026-04-02

### Added
- PRISMA materials and search period documented in README.
- PRISMA supplementary materials added to prisma/.

### Changed
- Author formatting corrected; email for Jorge Castañeda fixed.
- README revised to focus on facial emotion recognition in children with ASD.

### Commits
- `5c1a574` 2026-04-02 Update README with PRISMA materials and search period
- `9b4ddf4` 2026-04-02 Update data files and add PRISMA supplementary materials
- `fd6299e` 2026-03-31 Correct email address for Jorge Castañeda
- `35bb8ee` 2026-03-31 Update author formatting in README.md
- `a036bc6` 2026-03-31 Revise README with enhanced research and methodology details
- `210ac8f` 2026-03-31 Revise README for facial emotion recognition focus

---

## [V2.0] - 2025-12-30

### Changed
- README refactored for clarity and organization.
- Results and scripts directories restructured.
- Jorge Eduardo Castañeda Alban added to authors list.

### Commits
- `3130a60` 2025-12-30 Refactor README for clarity and organization
- `8a420da` 2025-12-30 Add files via upload
- `efc9ce8` 2025-12-30 Delete results directory
- `f4bb82c` 2025-12-30 Delete scripts directory
- `a3d61d9` 2025-12-26 Add files via upload
- `60a72d5` 2025-12-26 Delete results
- `c45fb42` 2025-12-26 Delete characteristics.png
- `f928f0e` 2025-12-26 Add files via upload
- `a30d52e` 2025-12-26 Add files via upload
- `f002f14` 2025-12-26 Create results
- `5f0ab21` 2025-12-26 Delete scripts directory
- `d245255` 2025-12-26 Delete results directory
- `591443e` 2025-12-26 Delete results/characteristics.jpeg
- `f3248b7` 2025-12-26 Add Jorge Eduardo Castañeda Alban to authors list

---

## [V1.0] - 2025-11-04

### Added
- Initial repository with systematic review data, scripts, and analysis for ASD
  emotion recognition research.
- Datasets.R script; results figures.
- README focused on children with ASD.

### Commits
- `a8737db` 2025-11-04 Translate features and update plot labels in R script
- `7d790df` 2025-11-04 Add files via upload
- `c0941a0` 2025-11-04 Delete results/fig_2_mmat.png
- `dc2d2a5` 2025-11-04 Delete results/characteristics.jpeg
- `3a6b7fb` 2025-11-04 Delete results/sumburst.png
- `2046305` 2025-11-04 Update dataset frequencies and categories
- `6f9dbd8` 2025-11-04 Rename output file and update save function
- `af493a9` 2025-11-04 Revise README to reflect focus on children with ASD
- `b11b1eb` 2025-10-26 Fix formatting issues in datasets.R
- `e18cea4` 2025-10-26 Remove Colab metadata and clean up code
- `1d5e1fe` 2025-10-26 Revise README for clarity on research focus
- `3c0995f` 2025-10-26 Add systematic review data, scripts and analysis for ASD emotion recognition research
- `f3d4a0a` 2025-10-26 Revise README for systematic review project
- `a6efa76` 2025-10-26 Initial commit
