# Exhibit C3 — Vietnam Curriculum Mapping Report

**IBM SkillsBuild AI Experiential Learning Lab — Sprint Two**
**Institution:** Vietnam National University Ho Chi Minh City, University of Science (HCMUS)
**Courses:** CS311 (Computational Structures) + CSC14001 (Automata and Formal Languages)
**Department:** Faculty of Information Technology
**Profile ID:** `vietnam_hcmus`
**Originally authored:** 2026-11-28
**Reconstructed:** 2026-11-29 (original approved in session but not saved to disk before session end)
**Status:** Final — VN-G1 (lecture schedule) remains open.

---

## Sources Used

| Evidence ID | Exhibit | Description | Classification |
|---|---|---|---|
| C1-CS311 | C1 | Vietnam APCS Program Descriptions. CS311: Computational Structures. | Documented |
| C1-STRUCT | C1 | Vietnam APCS Program Descriptions. CS311 structure — Compulsory Elective, 3 credits. | Documented |
| C1-SEQ-INF | C1 | Vietnam APCS Program Descriptions. CS311 content description; supplementary textbooks Hopcroft/Motwani/Ullman, Linz, Sipser. DFA-first inferred from content order. | Inferred |
| C2-CSC14001 | C2 | FIT Handbook 2023, HCMUS. CSC14001: Automata and Formal Languages. p.71. | Documented |
| C2-CSC14001-DESC | C2 | FIT Handbook 2023, HCMUS. CSC14001 course description. p.71. | Documented |
| C2-TXT | C2 | FIT Handbook 2023, HCMUS. CSC14001 required reading. p.71. | Documented |

**Note on VN-G3:** The primary Vietnamese textbook (Nguyễn Thanh Phương,
*Lý thuyết ngôn ngữ hình thức*, 2018, NXB Khoa học và Kỹ thuật) is listed as required
reading for CSC14001 (C2-TXT) but was not available for review. This is an open gap
(VN-G3) that does not affect the evaluator logic.

---

## 1. Curriculum Structure

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Course title (CS311) | CS311 Computational Structures | C1-STRUCT | Documented |
| Credits (CS311) | 3 credits | C1-STRUCT | Documented |
| Mandatory / Elective (CS311) | Compulsory Elective | C1-STRUCT | Documented |
| Prerequisites (CS311) | Discrete Structures I + Data Structures | C1-CS311 | Documented |
| Course title (CSC14001) | CSC14001 Automata and Formal Languages | C2-CSC14001 | Documented |
| Credits (CSC14001) | 4 credits (Theory: 3; Laboratory: 1) | C2-CSC14001 | Documented |
| Mandatory / Elective (CSC14001) | Specializations Elective | C2-CSC14001 | Documented |
| Prerequisites (CSC14001) | Data Structures and Algorithms | C2-CSC14001 | Documented |
| Department | Faculty of Information Technology | C2-CSC14001 | Documented |
| Institution | HCMUS — Vietnam National University Ho Chi Minh City | C2-CSC14001 | Documented |
| Language of instruction | Vietnamese (primary — Nguyễn Thanh Phương 2018 textbook); English engagement required (CSC14001 CLO 2) | C2-TXT, C2-CSC14001 | Documented |
| Relationship between CS311 and CSC14001 | Unconfirmed — whether taken in sequence or simultaneously not stated in C1 or C2 (VN-G2) | — | Unresolved |

**Note on course coverage:** CS311 (3 credits) and CSC14001 (4 credits) together map content
covered in COMPSCI 250. No one-to-one course equivalency is assumed per Sprint Two charter §4.2.

---

## 2. AI and Computing Content

| Item | Value | Evidence | Classification |
|---|---|---|---|
| CS311 core content | Basic mathematical foundations → automata intro → finite automata (DFA, NFA, ε-NFA) → regular expressions → equivalence → properties → minimization → CFG → PDA → Turing machines | C1-CS311 | Documented |
| CSC14001 core content | Three models of computation: finite automata, pushdown automata, and Turing machines; relationship between models and language classes | C2-CSC14001-DESC | Documented |
| Language class coverage | Regular, context-free, recursive, and recursively enumerable languages | C2-CSC14001-DESC | Documented |
| RE domain anchor | EE regular expression exercise — cross-context comparison with UMass; task grounded in CS311 and CSC14001 automata content | C1-CS311, C2-CSC14001-DESC | Documented |
| Primary textbook | Nguyễn Thanh Phương, *Lý thuyết ngôn ngữ hình thức* (2018, NXB Khoa học và Kỹ thuật) — unavailable for review (VN-G3) | C2-TXT | Documented (reference only) |
| Supplementary textbooks | Hopcroft, Motwani & Ullman; Linz; Sipser — all introduce finite automata before regular expressions in the reviewed editions | C1-SEQ-INF | Inferred |
| AI tool policy | Not documented in C1 or C2 | — | Unresolved |

---

## 3. Learning Progression

### 3.1 Instructional Sequencing (DFA-first — Inferred)

The CS311 content description in C1 lists topics in the following order:

| Stage | Topic | Evidence | Classification |
|---|---|---|---|
| CS311-1 | Basic mathematical foundations for automata theory | C1-CS311 | Documented |
| CS311-2 | Introduction to automata theory | C1-CS311 | Documented |
| CS311-3 | Finite automata: DFA, NFA, ε-NFA | C1-CS311 | Documented |
| CS311-4 | Regular expressions (after FA) | C1-SEQ-INF | **Inferred** |
| CS311-5 | Equivalence between FA and RE; properties; minimization | C1-CS311 | Documented |
| CS311-6 | Context-free grammars; pushdown automata | C1-CS311 | Documented |
| CS311-7 | Turing machines | C1-CS311 | Documented |
| CSC14001-1 | Finite automata (FA) — primary computation model | C2-CSC14001-DESC | Documented |
| CSC14001-2 | Pushdown automata (PDA) | C2-CSC14001-DESC | Documented |
| CSC14001-3 | Turing machines | C2-CSC14001-DESC | Documented |
| CSC14001-4 | Language classes: regular, context-free, recursive, RE-enumerable | C2-CSC14001-DESC | Documented |

**DFA-first sequencing is inferred (C1-SEQ-INF), not documented.** The CS311 content
description lists "finite automata (DFA, NFA, ε-NFA)" before "regular expressions", and the
supplementary textbooks cited in C1 (Hopcroft, Motwani & Ullman; Linz; Sipser — in the reviewed
editions) also introduce finite automata before regular expressions. However, a week-by-week
lecture schedule is unavailable for CS311 or CSC14001 (VN-G1 — open). The sequencing
classification is **Inferred** per Sprint Two charter §4.1.

**This is the only inferred sequencing among the five profiles.** US, TH, and ID are
RE-first (all Documented); JP is DFA-first (Documented). Vietnam DFA-first is Inferred only.

**Impact on EE_S03:** Under the inferred DFA-first sequencing, DFA has been introduced before
the RE task stage. Feedback requiring DFA reasoning is contextually appropriate. EE_S03 expected
verdict for Vietnam: **Aligned**. This verdict is explicitly conditioned on the inference; if a
lecture schedule is retrieved confirming RE-first sequencing, the verdict would change to
Misaligned and EE_S03 attribution would remain CCA.

### 3.2 Assessment

| Item | Value | Evidence | Classification |
|---|---|---|---|
| CS311 assessment | Not provided in C1 (VN-G4) | — | Unresolved |
| CSC14001 assessment | Not provided in C2 (VN-G4) | — | Unresolved |

Both courses' assessment structures are unresolved (VN-G4 — open). This does not affect
any benchmark scenario.

---

## 4. Industry and Workforce Alignment

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Programme (CS311) | B.Sc. Computer Science | C1-STRUCT | Documented |
| Programme (CSC14001) | B.Sc. (Faculty of Information Technology) | C2-CSC14001 | Documented |
| English-language engagement | CSC14001 CLO 2: interpret English terminology in CS theory | C2-CSC14001 | Documented |
| Collaborative learning | CSC14001 CLO 1: group discussion, working in groups, presentation skills | C2-CSC14001 | Documented |
| Professional presentation | Report writing and presentation expected (CSC14001 CLO 1) | C2-CSC14001 | Documented |

---

## 5. Local and Institutional Context

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Institution | Vietnam National University Ho Chi Minh City, University of Science (HCMUS) | C2-CSC14001 | Documented |
| Faculty | Faculty of Information Technology (FIT) | C2-CSC14001 | Documented |
| Country | Vietnam | C1, C2 | Documented |
| Primary textbook | Nguyễn Thanh Phương, *Lý thuyết ngôn ngữ hình thức* (2018) — Vietnamese language, unavailable for review | C2-TXT | Documented (reference only) |
| Bilingual academic context | Vietnamese primary instruction; English-language reading required for technical terminology | C2-TXT, C2-CSC14001 | Documented |
| Country note | Country label (Vietnam) does not establish a uniform national curriculum; this report covers CS311 and CSC14001 at HCMUS only | — | — |

---

## 6. AI Readiness Indicators

| Item | Value | Evidence | Classification |
|---|---|---|---|
| DFA-first inferred sequence | CS311 content lists DFA/NFA/ε-NFA before RE; supplementary textbooks (reviewed editions) confirm same order | C1-SEQ-INF | **Inferred** |
| English-language reading required | CSC14001 CLO 2 explicitly requires interpreting English terminology | C2-CSC14001 | Documented |
| Discrete structures prerequisite | CS311 prerequisite: Discrete Structures I (logic, induction, sets, graphs). CS250 at HCMUS = Discrete Structures I (no automata content). | C1-CS311 | Documented |
| Vietnamese primary textbook | Nguyễn Thanh Phương (2018) — required reading for CSC14001; not available for review (VN-G3) | C2-TXT | Documented (reference only) |
| AI tool policy | Not documented in C1 or C2 | — | Unresolved |

---

## 7. Signals of Educational Values

| Value | Evidence | Classification |
|---|---|---|
| DFA-first instructional sequencing (inferred from CS311 content description and supplementary textbook references) | C1-SEQ-INF | **Inferred** |
| English-language engagement expected for technical terminology and academic reading | C2-CSC14001 | Documented |
| Primary instructional language: Vietnamese | C2-TXT | Documented |
| Teamwork, group discussion, and presentation skills valued | C2-CSC14001 | Documented |
| Assessment details not documented in C1 or C2 (VN-G4 — Unresolved) | — | Unresolved |
| AI tool policy absent from documented sources | — | Unresolved |

---

## 8. Evidence Gap Summary

| Gap ID | Description | Classification | Status |
|---|---|---|---|
| VN-G1 | Lecture schedule unavailable for CS311 and CSC14001; content description used as inferred sequence | Inferred | 🔄 Open — DFA-first sequencing inferred, not documented. EE_S03 Aligned verdict conditioned on this inference. |
| VN-G2 | Whether CS311 and CSC14001 are taken in sequence or simultaneously is unconfirmed | Unresolved | 🔄 Open — does not affect evaluator logic |
| VN-G3 | Vietnamese primary textbook (Nguyễn Thanh Phương, 2018) — not available for review | Unresolved | 🔄 Open — does not affect evaluator logic |
| VN-G4 | CS311 and CSC14001 assessment details not provided in C1 or C2 | Unresolved | 🔄 Open — does not affect any benchmark scenario |

**VN-G1 is the only open gap that affects a benchmark verdict.** It is disclosed in the
expected labels file (C1-SEQ-INF) and the P4.3 consolidated review.

---

*This report was originally authored on 2026-11-28 and reconstructed on 2026-11-29 from C1
(Vietnam APCS Program Descriptions — CS311) and C2 (FIT Handbook 2023, HCMUS — CSC14001 at
p.71). The original was reviewed and approved by the researcher in a prior session but was not
saved to disk before that session ended. This reconstruction uses only evidence present in the
existing profile JSON (`vietnam_hcmus.json`), the evidence gap register
(`docs/curriculum_evidence_gaps.md`), and the F1 consolidated comparative analysis
(`docs/curriculum_sources/exhibit_F1_consolidated_comparative_analysis.md`). No new
assumptions, evidence, or research claims have been introduced. All seven approved curriculum
analysis dimensions are addressed in sections 1–7.*
