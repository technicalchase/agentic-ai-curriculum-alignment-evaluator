# Curriculum Evidence Gap Register

**IBM SkillsBuild AI Experiential Learning Lab**
**Team:** Intelligent Tutors R Us | **Team Member:** Andre Kenneth Chase Randall
**Last updated:** November 28, 2026 (Phase 1 complete — all exhibits read via image extraction)

---

## Purpose

This register documents missing, incomplete or unresolved curriculum evidence for all five
instructional contexts. It is maintained throughout Sprint Two Phase 1 and is accessible
through the GUI Curriculum & Evidence Library (Tab 3).

---

## PDF Extraction Diagnosis

The following exhibits were received as image-based scans (PDF 1.7 with JPEG XObject pages,
no text layer). The issue is a **PDF extraction failure**, not missing curriculum evidence.
Content was recovered by rendering each page at 144 DPI using PyMuPDF and reading the
resulting images visually. Rendered images saved to `docs/exhibit_images/`.

| Exhibit | File | Pages | Size | Extraction | Outcome |
|---|---|---|---|---|---|
| B1 | `exhibit_B1_japan_mcs_t214_syllabus.pdf` | 5 | 601 KB | Image render + visual read | ✅ Fully extracted |
| E1 | `exhibit_e1_jti010_original.pdf` | 8 | 2.3 MB | Image render + visual read | ✅ Fully extracted |
| E3 | `exhibit_e3_national_standards_2020.pdf` | 5 | 538 KB | Image render + visual read | ✅ Fully extracted (BPK metadata page) |
| A3 | `exhibit_A3_umass_cs250_summer_2022_reference.pdf` | 1 | 481 KB | Image render | ⚠ Blank white page — image present, no content |
| A4 | `exhibit_A4_umass_cs250_fall_2023_syllabus.pdf` | — | 2.3 MB | Binary analysis | ⚠ No images, no text — file appears damaged |

---

## Evidence Classifications

| Classification | Definition |
|---|---|
| **Documented** | Directly supported by curriculum documentation with identified source |
| **Inferred** | A reasonable interpretation of available evidence; source identified |
| **Hypothetical** | An explicitly defined simulation assumption; submitted for researcher approval before benchmark execution |
| **Unresolved** | Insufficient evidence to establish an expectation; evaluator returns `Insufficient_Information` for affected evaluation |

---

## United States — UMass Amherst, COMPSCI 250

*Sources: A1 (Barrington Spring 2014 lecture schedule), A2 (Spring 2022 syllabus),
A6 (Randall 2024 research paper), A8 (teaching records). A3 blank; A4 damaged; A5 stream error.*

| ID | Dimension | Gap description | Classification | Status |
|---|---|---|---|---|
| US-G1 | 7. Educational Values | AI tool policy not found in A2 (Spring 2022); A4 damaged; A5 unreadable | Unresolved | ✅ Resolved — absent from readable sources; recorded as gap for Spring 2022 grounding |
| US-G2 | 3. Learning Progression | A3 blank; A4 damaged — supplementary offerings not readable | Documented gap | ✅ Resolved — A1 provides complete Spring 2014/2022 lecture sequence; supplementary syllabi not needed |

**Covered dimensions (Documented):** 1 — curriculum structure; 2 — computing content; 3 — learning progression (L28 RE → L31 DFA → L33 NFA); 4 — assessment (6 HWs, weekly quizzes, 2 midterms, final); 5 — institutional context; 6 — AI readiness indicators; 7 — educational values (AI policy absent for Spring 2022).

---

## Japan — Institute of Science Tokyo, MCS.T214

*Source: B1 (image-scanned PDF; fully extracted via PyMuPDF render + visual read, 5 pages)*
*Theory of Automata and Languages, MCS.T214, 2026 2Q, Undergraduate Mathematical and Computing Science*
*Instructor: Keisuke Tanaka. Textbook: Sipser, Introduction to the Theory of Computation, 3rd ed., 2012.*

| ID | Dimension | Gap description | Classification | Status |
|---|---|---|---|---|
| JP-G1 | 1. Curriculum Structure | Mandatory vs elective status not stated in B1 | Inferred | ✅ Resolved — course in undergraduate Mathematical and Computing Science major; treated as required track course. Inferred. |
| JP-G2 | 3. Learning Progression | Additional reference books "announced in first class" — only Sipser confirmed | Inferred | ✅ Resolved — Sipser documented as primary; supplementary references Unresolved |
| JP-G3 | 7. Educational Values | AI tool policy not addressed in B1 | Unresolved | ✅ Resolved — absent; recorded |

**Covered dimensions (Documented from B1):**
- Dim 1: Undergraduate Mathematical and Computing Science; 2 credits (2-0-0); lecture face-to-face; 2026 2Q; language: Japanese; syllabus updated Mar 13, 2026
- Dim 2: 14-class schedule — DFA, NFA/nondeterminism, RE, RE↔FA equivalence, pumping lemma (regular), CFG, Chomsky NF, PDA (↔CFG), pumping lemma (CFL); exercise classes at C4, C9, C14
- Dim 3: **DFA-first** — Class 2 DFA → Class 3 NFA → Class 5 Regular operations + RE; documented class-by-class schedule
- Dim 4: Quizzes in class 60% + final exam 40%; each class includes quizzes on current or prior content; 100 min prep + 100 min review per class
- Dim 5: Related courses — MCS.T213 (Intro to Algorithms and Data Structures), MCS.T323 (Theory of Computation); prerequisite: basics of algorithms and data structures
- Dim 6: Specialist skills ✓, Critical thinking ✓, Practical/problem-solving ✓; communication skills ✗
- Dim 7: Intercultural skills ✓ (explicitly checked in B1 competency grid); 100 min preparation + 100 min review expectation documented

---

## Vietnam — HCMUS, CS311 + CSC14001

*Sources: C1 (Vietnam APCS program descriptions — CS311), C2 (FIT Handbook 2023 — CSC14001 at p.71)*

| ID | Dimension | Gap description | Classification | Status |
|---|---|---|---|---|
| VN-G1 | 3. Learning Progression | Lecture schedule unavailable for CS311 and CSC14001; textbook order used as inferred sequence | Inferred | 🔄 Open |
| VN-G2 | 1. Curriculum Structure | Whether CS311 and CSC14001 are taken in sequence or simultaneously is unconfirmed | Unresolved | 🔄 Open |
| VN-G3 | 3. Learning Progression | Vietnamese primary textbook (Nguyễn Thanh Phương, 2018) — not available for review | Unresolved | 🔄 Open |
| VN-G4 | 4. Assessment | CS311 and CSC14001 assessment details not provided in C1 or C2 | Unresolved | 🔄 Open |

**Covered dimensions:**
- Dim 1 (Doc): CS311 = Compulsory Elective, 3 credits, prerequisites Discrete Structures I + Data Structures; CSC14001 = Specializations elective, 4 credits (Theory 3 + Lab 1), prerequisite Data Structures and Algorithms
- Dim 2 (Doc): CS311 — DFA, NFA, ε-NFA, RE, pumping lemma, CFG, PDA, TM; CSC14001 — FA, PDA, TM, language classes, formal grammars
- Dim 3 (Inferred): Supplementary textbooks (Hopcroft/Motwani/Ullman, Linz, Sipser) introduce FA before RE; primary Vietnamese textbook order unconfirmed. Charter §4.1: treated as inferred instructional sequencing, not documented lecture sequence.
- Dim 5 (Doc): Both at HCMUS, Vietnam National University Ho Chi Minh City; Faculty of Information Technology
- Dim 6 (Doc): English-language reading required; CSC14001 goal 2 — interpret English terminology in CS theory
- Dim 7 (Doc): CSC14001 goal 1 — group discussion, teamwork, presentation skills

---

## Thailand — Chulalongkorn University, 2110 355

*Sources: D1-WEB (course outline page, retrieved 2026-11-28), D2 (RE lecture — EE exercise p.9 documented), D3 (foundational knowledge lecture). Original D1 PDF was empty; D1-WEB supersedes it.*
*Exhibit D4: closed out 2026-11-28.*

| ID | Dimension | Gap description | Classification | Status |
|---|---|---|---|---|
| TH-G1 | 5. Local and Institutional Context | Computer Engineering vs Computer Science discipline difference — implications for instructional priorities | Inferred | 🔄 Open |
| TH-G2 | 2. AI and Computing Content | AI-specific coursework in CE program — not addressed in D1-WEB, D2, or D3 | Unresolved | 🔄 Open |
| TH-G3 | 3. Learning Progression | Full lecture schedule unavailable (original D1 PDF empty) | — | ✅ **Closed (2026-11-28)** — D1-WEB documents chapter sequence: RE before FA. RE-first Documented. |

**Covered dimensions:**
- Dim 1 (Doc): 2110 355 Formal Languages & Automata Theory; Computer Engineering department; 3 credits
- Dim 2 (Doc): Chomsky hierarchy — Regular → Context-Free → Context-Sensitive → Recursive → RE-enumerable; EE exercise in D2 p.9 (`(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*`); union notation uses `+` not `|`
- Dim 3 (Inferred): Proof methods and language concepts (D3) precede regular expressions (D2); course scope follows Chomsky hierarchy top-down
- Dim 4 (Doc): HW 15%, Quiz 20%, Midterm 30%, Final 35% — from D3
- Dim 5 (Doc): Chulalongkorn University; CE department; instructor Athasit Surarerks; references John C. Martin, Daniel Cohen, Rosen, Sudkamp
- Dim 6 (Doc): Prerequisites — Logic, Set/Relation/Function, Theory & Methods of Proof (from D3)
- Dim 7 (Doc): Mathematical proof emphasis; theoretical rigor; Chomsky hierarchy framing

---

## Indonesia — Universitas Wahid Hasyim, JTI 010

*Sources: E1 (image-scanned PDF; fully extracted — RPS/Lesson Plan, 8 pages, compiled 03-Feb-2024),
E3 (image-scanned PDF; fully extracted — BPK database entry for Permendikbud No. 3/2020)*

| ID | Dimension | Gap description | Classification | Status |
|---|---|---|---|---|
| ID-G1 | 5. Local/Institutional Context | E3 (2020 standards) revoked by Permendikbud No. 53/2023 | Inferred | ✅ Resolved — JTI 010 RPS (Feb 2024) explicitly references "SN Dikti Permendikbud No 3/2020" in its footnotes; compiled after revocation but under the 2020 framework. 2020 standard provides documented grounding. Revocation noted for Dimension 5. |
| ID-G2 | 7. Educational Values | Religious/moral/ethical expectations | **Documented** | ✅ Resolved — CPL08, CPMK081, SUB-CPMK0811 all document religious/ethical outcomes in E1 |
| ID-G3 | 3. Learning Progression | Weekly RE-first sequence | **Documented** | ✅ Resolved — W2 (RE) precedes W3 (DFA) and W4 (NFA) confirmed from E1 |
| ID-G4 | 1. Curriculum Structure | Non-technical learning outcomes in assessment | **Documented** | ✅ Resolved — CPMK081 (religious values), CPMK101–103 (teamwork, self-management, communication) are documented legitimate program outcomes; not inconsistent entries |

**Covered dimensions (Documented from E1 and E3):**
- Dim 1: JTI 010 Teori Bahasa dan Otomata; Faculty of Engineering (Teknik); Study Program: Teknik Informatika; 2 SKS; Semester 2; compiled 03-Feb-2024; UNWAHAS (Universitas Wahid Hasyim), Semarang; Document No. FM-C.002/SPMI/UWH/IX/2022
- Dim 2: W1 basics, W2 Formal Languages + RE, W3 DFA, W4 NFA, W5 Regular Grammar + Pumping Lemma, W6 CFG, W7 PDA, W8 UTS (midterm), W9 Turing Machine, W10–11 Chomsky Hierarchy, W12 Computational Complexity, W13–14 Applications of Automata Theory, W15 Case Study (modelling RE and FSA), W16 UAS (final)
- Dim 3: **RE-first** — W2 Formal Languages + Regular Expressions precedes W3 DFA and W4 NFA. Documented.
- Dim 4: CPMK-based assessment — CPMK021: 15% (UTS 5 + UAS 5 + group task 5); CPMK051: 35% (Praktek 10 + UTS 10 + UAS 10 + group 5); CPMK081: 15% (Praktek 5 + Presentasi 5 + group 5); CPMK101: 10% (Praktek 5 + UTS 5); CPMK102: 10% (Praktek 5 + UTS 5); CPMK103: 15% (Praktek 5 + UTS 5 + group 5); Total: 100%
- Dim 5: Islamic university (UNWAHAS); LPMP quality assurance; Engineering faculty; grounded in SN Dikti Permendikbud No 3/2020 (now revoked by No. 53/2023); lecturer: Nugroho Eko Budiyanto, ST., M.Kom.
- Dim 6: Main references — Firrar Utdirartatmo (2001), Bambang Hariyanto (2004), Hopcroft/Motwani/Ullman (2000); methods — Discovery Learning, Small Group Discussion, Project Based Learning, Role-Play & Simulation
- Dim 7 (Explicitly documented): CPL08 (SIKAP) — "Bertakwa kepada Tuhan Yang Maha Esa, taat hukum, dan disiplin dalam kehidupan bermasyarakat dan bernegara" (Devotion to God Almighty, law-abiding, disciplined); CPMK081 — "Mampu menginternalisasi nilai-nilai ketaqwaan kepada Tuhan Yang Maha Esa" (internalize values of devotion to God); SUB-CPMK0811 — "Kemampuan untuk bertingkah laku menghargai nilai-nilai kemanusiaan dalam melakukan kegiatannya berdasarkan agama, moral, dan etika" (act in accordance with religion, morality, and ethics)

---

## Cross-Context Gaps

| ID | Description | Classification | Status |
|---|---|---|---|
| CC-G1 | Instructional language of feedback — English used as controlled language for all synthetic learner interactions | **Hypothetical — Approved** | ✅ Resolved — researcher approved 2026-11-28. English is the controlled language for synthetic interactions; does not imply English is the primary instructional language for any context. |
| CC-G2 | Assessment format details — Documented for US, Japan, Thailand (two structures), Indonesia; Unresolved for Vietnam | Partially documented | 🔄 Open |
| CC-G3 | RE-first vs DFA-first pedagogical sequencing | **Documented** | ✅ **Updated (2026-11-28)** — US: RE-first (L28, Doc); Japan: DFA-first (Class 2, Doc); Vietnam: DFA-first (Inferred, C1-SEQ-INF); **Thailand: RE-first (D1-WEB, Doc — TH-G3 closed)**; Indonesia: RE-first (W2, Doc). Split confirmed: RE-first (US, TH, ID) vs DFA-first (JP, VN). |

---

## Hypothetical Assumptions — Researcher Approval Log

| ID | Assumption | Approval status | Date |
|---|---|---|---|
| H-CC-01 | English as controlled language for all synthetic learner interactions; does not imply English is the primary instructional language across all five contexts | **Approved** | 2026-11-28 |

---

## Documents Requiring Replacement or Conversion

| Exhibit | Issue | Recommendation |
|---|---|---|
| A3 | Renders as blank white page — image present but no content visible | Replace with readable version or confirm not needed (A2 provides sufficient grounding) |
| A4 | No images, no text — file appears structurally damaged | Replace with readable version; Fall 2023 syllabus content not yet recovered (A2 provides sufficient grounding) |

---

## Resolution Log

| ID | Resolution | Date |
|---|---|---|
| H-CC-01 | English as controlled interaction language approved by researcher | 2026-11-28 |
| B1 extraction | Image-scanned PDF; rendered via PyMuPDF; all 5 pages read visually; full syllabus extracted | 2026-11-28 |
| E1 extraction | Image-scanned PDF; rendered via PyMuPDF; all 8 pages read visually; full RPS extracted | 2026-11-28 |
| E3 extraction | Image-scanned PDF; rendered via PyMuPDF; BPK database entry extracted; revocation status confirmed | 2026-11-28 |
| JP-G1 | MCS.T214 is part of undergraduate Mathematical and Computing Science major; treated as required track course. Inferred from course code and charter §4.1. | 2026-11-28 |
| JP-G2 | Sipser (3rd ed.) documented as primary textbook from B1 p.4; supplementary references remain unresolved | 2026-11-28 |
| JP-G3 | AI tool policy absent from B1; recorded | 2026-11-28 |
| ID-G1 | JTI 010 RPS (Feb 2024) cites SN Dikti Permendikbud No 3/2020 in footnote; compiled after revocation but under same framework; noted for Dim 5 | 2026-11-28 |
| ID-G2 | Religious/ethical outcomes documented from E1 CPL08, CPMK081, SUB-CPMK0811 | 2026-11-28 |
| ID-G3 | RE-first sequence (W2 RE before W3 DFA) confirmed from E1 weekly schedule | 2026-11-28 |
| ID-G4 | Non-technical CPLs are documented legitimate outcomes per SN Dikti framework | 2026-11-28 |
| US-G1 | AI tool policy absent from A2 (Spring 2022); A4 damaged; gap recorded for Dim 7 | 2026-11-28 |
| US-G2 | A3 blank image; A1 sufficient for grounding | 2026-11-28 |
| TH-G4 | Assessment weights (Structure B) documented from D3: HW 15%, Quiz 20%, Midterm 30%, Final 35% | 2026-11-27 |
| TH-G3 | D1-WEB retrieved: chapter sequence documented. RE before FA. RE-first confirmed. TH-G3 closed. | 2026-11-28 |
| D1-WEB | Course outline retrieved from Chulalongkorn faculty URL. Assessment Structure A: HW 10%, automata 30%, PDA 20%, TM 40%. Textbook: Martin 3rd ed. Three instructors documented. | 2026-11-28 |
| CC-G3 | Thailand sequencing updated: RE-first (D1-WEB, Documented). Final split: RE-first (US, TH, ID) vs DFA-first (JP, VN). | 2026-11-28 |
| Exhibit D4 | Thailand mapping report authored and closed out. All 7 dimensions covered. TH-G3 closed. | 2026-11-28 |
| Exhibit B2 | Japan mapping report authored. All 7 dimensions covered. JP-G2 (supplementary refs) remains open. | 2026-11-28 |
| Exhibit E8 | Indonesia mapping report authored. All 7 dimensions covered. All Indonesia gaps closed. | 2026-11-28 |
