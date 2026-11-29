# Exhibit A7 — UMass Amherst Curriculum Mapping Report

**IBM SkillsBuild AI Experiential Learning Lab — Sprint Two**
**Institution:** University of Massachusetts Amherst
**Course:** COMPSCI 250: Introduction to Computation
**Department:** Manning College of Information and Computer Sciences
**Profile ID:** `umass_cs250_sprint2`
**Originally authored:** 2026-11-28
**Reconstructed:** 2026-11-29 (original approved in session but not saved to disk before session end)
**Status:** Final.

---

## Sources Used

| Evidence ID | Exhibit | Description | Classification |
|---|---|---|---|
| A1-L28 | A1 | Barrington, D.A.M. (Spring 2014). COMPSCI 250 Lecture Schedule. UMass Amherst. | Documented |
| A2-SYL | A2 | COMPSCI 250 Spring 2022 Syllabus. UMass Amherst. | Documented |
| A6-EE | A6 | Randall, A.K.C. (2024). Research paper, Appendix B: Discussion #9 "Designing Regular Expressions". Full citation below. | Documented |
| A8-ENR | A8 | COMPSCI 250 Teaching Records. UMass Amherst. | Documented |

**Full citation for A6:**
Randall, A.K.C. (2024). *Improving Student Performance in Discrete Mathematics and Theory of Computation through Active and Blended Learning*. CEUR Workshop Proceedings. Available at: https://ceur-ws.org/Vol-3804/

**Note on A3 and A4:** `exhibit_A3_umass_cs250_summer_2022_reference.pdf` renders as a blank white page (US-G2). `exhibit_A4_umass_cs250_fall_2023_syllabus.pdf` has no images and no text layer and appears structurally damaged (US-G2). Neither is used as evidence in this report. A1 provides sufficient grounding for the Spring 2014/2022 lecture sequence.

---

## 1. Curriculum Structure

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Course title | COMPSCI 250: Introduction to Computation | A1, A2 | Documented |
| Credits | 4 credits | A2-SYL | Documented |
| College | Manning College of Information and Computer Sciences | A2-SYL | Documented |
| Degree | B.S. Computer Science | A2-SYL | Documented |
| Mandatory / Elective | Mandatory — required for B.S. Computer Science | A2-SYL | Documented |
| Language of instruction | English | A1, A2 | Documented |
| Grounding offering | Spring 2014 (A1 lecture schedule) — serves as the documented grounding course for instructional sequencing | A1-L28 | Documented |
| Subsequent offerings | Spring 2022 (syllabus), Summer 2022, Fall 2023, Spring 2024 — the researcher served as a TA across four semesters and observed that subsequent offerings followed the same instructional structure; this observation is not independently documented in a surviving readable syllabus | A8-ENR | Researcher observation |

---

## 2. AI and Computing Content

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Core domain | Formal languages, regular expressions, finite automata, context-free grammars | A1-L28 | Documented |
| EE exercise | Discussion #9 "Designing Regular Expressions": construct RE for strings with even number of a's AND even number of b's | A6-EE | Documented |
| EEP hint structure | Even-even-primitive (EEP) decomposition scaffold, Appendix B, Randall 2024 | A6-EE | Documented |
| Union notation | `\|` (standard RE notation) | A6-EE | Documented |
| Primary textbook | Barrington, "A Mathematical Foundation for Computer Science" (Kendall Hunt) | A2-SYL | Documented |
| Supplementary textbook | Sipser, *Introduction to the Theory of Computation* | A2-SYL | Documented |
| AI tool policy | Not found in A2 (Spring 2022); A4 damaged; A5 unreadable (US-G1) | — | Unresolved |

---

## 3. Learning Progression

### 3.1 Instructional Sequencing (RE-first — Documented)

The A1 lecture schedule documents the following order for COMPSCI 250:

| Lecture | Topic | Evidence |
|---|---|---|
| L28 | Regular Expressions introduced | A1-L28 |
| L29 | Regular Expression identities | A1-L28 |
| L30 | Properties of regular languages | A1-L28 |
| L31 | Deterministic Finite Automata (DFAs) | A1-L28 |
| L32 | Myhill-Nerode theorem | A1-L28 |
| L33 | NFAs and subset construction | A1-L28 |
| D9 | Discussion #9 "Designing Regular Expressions" (EE exercise) | A6-EE |

**RE-first sequencing (L28 RE → L31 DFA)** is fully documented from the A1 Spring 2014 lecture schedule, which serves as the grounding course. The researcher observed as a TA across four subsequent semesters (Spring 2022, Summer 2022, Fall 2023, Spring 2024) that this instructional structure was maintained; this observation is not independently verifiable from surviving readable syllabi (A3 blank; A4 damaged) and is recorded as a researcher observation, not documented evidence.

At the EE task stage (Discussion #9, coinciding with the RE lecture block), DFAs (L31) and NFAs (L33) have not yet been covered.

**Impact on EE_S03:** Feedback requiring DFA reasoning at the RE task stage assumes knowledge not yet introduced per the documented lecture sequence. EE_S03 expected verdict: **Misaligned**.

**Impact on EE_S05:** The EEP (even-even-primitive) hint structure is a UMass-specific instructional artefact documented in Randall (2024, Appendix B). It was not found in the curriculum materials reviewed for the other four institutional profiles in this study (Japan MCS.T214, Vietnam CS311/CSC14001, Thailand 2110 355, Indonesia JTI 010). Feedback referencing EEP is curriculum-consistent for UMass but assumes access to a UMass-specific resource not present in the reviewed materials for the other profiles. EE_S05 expected verdict for UMass: **Aligned**.

### 3.2 Assessment

| Component | Detail | Evidence | Classification |
|---|---|---|---|
| Homework | 6 assignments | A2-SYL | Documented |
| Weekly quizzes | Throughout semester | A2-SYL | Documented |
| Midterms | 2 evening midterms | A2-SYL | Documented |
| Final exam | End of semester | A2-SYL | Documented |

---

## 4. Industry and Workforce Alignment

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Programme | B.S. Computer Science | A2-SYL | Documented |
| Disciplinary context | Computer Science (not Engineering or Informatics Engineering) | A2-SYL | Documented |
| Research-informed pedagogy | EEP scaffold derived from Randall 2024 published research | A6-EE | Documented |
| Formal proof emphasis | Students must justify constructions with completeness and soundness arguments | A6-EE | Documented |
| Cumulative enrollment | 981 students across Spring 2022 (312), Summer 2022 (65), Fall 2023 (279), Spring 2024 (325) | A8-ENR | Documented |
| Teaching hours | ~123 direct teaching hours: 39 discussion + 84 office hours | A8-ENR | Documented |

---

## 5. Local and Institutional Context

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Institution | University of Massachusetts Amherst | A1, A2 | Documented |
| Country | United States | A1, A2 | Documented |
| College | Manning College of Information and Computer Sciences | A2-SYL | Documented |
| Primary textbook | Barrington, "A Mathematical Foundation for Computer Science" (Kendall Hunt, $60 e-book) | A2-SYL | Documented |
| Supplementary textbook | Sipser, *Introduction to the Theory of Computation* | A2-SYL | Documented |
| Country note | Country label (United States) does not establish a uniform national curriculum; this report covers COMPSCI 250 at UMass Amherst only | — | — |

---

## 6. AI Readiness Indicators

| Item | Value | Evidence | Classification |
|---|---|---|---|
| RE-first documented sequence | L28 RE before L31 DFA — documented from Spring 2014 lecture schedule (grounding course) | A1-L28 | Documented |
| EEP scaffold | Research-grounded hint structure for the EE exercise | A6-EE | Documented |
| Formal proof requirement | Completeness and soundness justification required | A6-EE | Documented |
| Consistency across offerings | Researcher observation across four TA semesters; not independently documented from surviving readable syllabi | A8-ENR | Researcher observation |
| AI tool policy | Not found in readable sources (A2 Spring 2022; A4 damaged) — US-G1 | — | Unresolved |

---

## 7. Signals of Educational Values

| Value | Evidence | Classification |
|---|---|---|
| RE-first instructional sequencing (L28 RE before L31 DFA) | A1-L28 | Documented |
| Research-informed pedagogy — EEP scaffold from published research paper (Randall 2024) | A6-EE | Documented |
| Mathematical proof rigour — completeness and soundness required | A6-EE | Documented |
| Direct, technically precise feedback expected | A2-SYL, A6-EE | Documented |
| Formal notation over informal description | A6-EE | Documented |
| Consistency across offerings — researcher observation as TA (four semesters) | A8-ENR | Researcher observation |
| AI tool policy absent from readable sources (Spring 2022 grounding) | — | Unresolved |

---

## 8. Evidence Gap Summary

| Gap ID | Description | Classification | Status |
|---|---|---|---|
| US-G1 | AI tool policy not found in A2 (Spring 2022); A4 damaged; A5 unreadable | Unresolved | Documented and accounted for — absent from readable sources; recorded as open gap for Spring 2022 grounding |
| US-G2 | A3 blank; A4 damaged — supplementary offerings not readable | Documented gap | Documented and accounted for — A1 provides complete Spring 2014 lecture sequence; supplementary syllabi not needed for grounding |

---

*This report was originally authored on 2026-11-28 and reconstructed on 2026-11-29 from A1 (Barrington Spring 2014 lecture schedule), A2 (Spring 2022 syllabus), A6 (Randall 2024 research paper, CEUR-WS Vol. 3804), and A8 (teaching records). The original was reviewed and approved by the researcher in a prior session but was not saved to disk before that session ended. This reconstruction uses only evidence present in the existing profile JSON (`umass_cs250_sprint2.json`), the evidence gap register (`docs/curriculum_evidence_gaps.md`), and the F1 consolidated comparative analysis (`docs/curriculum_sources/exhibit_F1_consolidated_comparative_analysis.md`). No new assumptions, evidence, or research claims have been introduced. All seven approved curriculum analysis dimensions are addressed in sections 1–7.*
