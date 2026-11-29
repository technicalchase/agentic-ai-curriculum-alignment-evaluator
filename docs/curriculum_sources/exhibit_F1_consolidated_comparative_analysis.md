# Exhibit F1 — Consolidated Comparative Curriculum Analysis

**IBM SkillsBuild AI Experiential Learning Lab — Sprint Two**
**Authored:** 2026-11-28
**Status:** Final — all five curriculum mapping reports completed and approved.
**Governing framework:** Seven approved curriculum analysis dimensions (Curriculum_Overview_v9.pdf)

---

## Overview

This exhibit synthesises findings across all five institutional profiles examined in Sprint Two. It
draws exclusively on evidence documented in Exhibits A7 (UMass), B2 (Japan), C3 (Vietnam), D4
(Thailand), and E8 (Indonesia) and the corresponding profile data in `data/profiles/`.

The five institutions share a common domain — formal languages and automata theory — but differ
substantially in curriculum structure, instructional sequencing, assessment, disciplinary context,
and educational values. This comparative analysis maps those differences against the seven approved
dimensions and identifies their consequences for the benchmark alignment verdict EE_S03.

---

## 1. Curriculum Structure

| Institution | Course | Credits | Degree | Mandatory/Elective | Language of Instruction |
|---|---|---|---|---|---|
| UMass Amherst | COMPSCI 250 | 4 credits | B.S. Computer Science | Mandatory (documented) | English (Documented) |
| Institute of Science Tokyo | MCS.T214 | 2 credits (2-0-0) | B.Sc. Mathematical and Computing Science | Inferred required track | Japanese (Documented) |
| HCMUS Vietnam | CS311 / CSC14001 | 3 credits / 4 credits | B.Sc. | Compulsory Elective / Specialisations Elective | Vietnamese (Inferred); English engagement (Documented) |
| Chulalongkorn University | 2110 355 | 3 credits (3-0-6) | B.Eng. Computer Engineering | Unresolved | Inferred (materials in English) |
| UNWAHAS Indonesia | JTI 010 | 2 SKS | B.Eng. Informatics Engineering | — | Indonesian (Documented) |

**Key structural differences:**
- UMass is a Computer Science programme; Thailand is Computer Engineering; Indonesia is Informatics Engineering; Japan is Mathematical and Computing Science; Vietnam spans CS and Engineering.
- Credit weight ranges from 2 SKS (Indonesia) to 4 credits (UMass), with corresponding differences in expected student workload.
- Mandatory/Elective status is documented for UMass and Vietnam (CS311); unresolved or inferred for the other three.

---

## 2. AI and Computing Content

All five courses cover the EE regular expression domain anchor:

| Institution | EE domain anchor | Union notation | Textbook(s) |
|---|---|---|---|
| UMass | Explicitly in Discussion #9 (A6-EE); EEP decomposition scaffold | `\|` | Barrington lecture notes; Sipser supplementary |
| Japan | Covered in Class 5 RE content | `\|` | Sipser (2012, primary) |
| Vietnam | Covered in CS311/CSC14001 RE content | `\|` | Vietnamese primary (Nguyễn Thanh Phương, 2018, unavailable); Hopcroft, Linz, Sipser supplementary |
| Thailand | Explicitly in D2 p.9: `(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*` | **`+`** (not `\|`) | John C. Martin (3rd ed., primary); Hopcroft, Cohen, Lewis & Papadimitriou, Sudkamp, Sipser |
| Indonesia | Covered in W2 Formal Languages + RE | `\|` | Firrar Utdirartatmo (2001); Bambang Hariyanto (2004); Hopcroft et al. (2000) |

**Notable:** Thailand is the only profile whose course materials use `+` for union rather than `|`.
Per the governing notation principle (v2 label rationale), this is a notation difference, not a
curriculum incompatibility. The EE exercise is documented in Thailand materials with that notation.

---

## 3. Learning Progression

### Instructional Sequencing — EE Task Stage Analysis

| Institution | Sequencing | Evidence | At EE task stage: DFA introduced? | EE_S03 verdict |
|---|---|---|---|---|
| UMass | RE-first (L28 RE → L31 DFA) | **Documented** (A1-L28) | No | **Misaligned** |
| Japan | DFA-first (C2 DFA → C5 RE) | **Documented** (B1-C2, B1-C5) | Yes | Aligned |
| Vietnam | DFA-first (content description order) | **Inferred** (C1-SEQ-INF) | Yes (inferred) | Aligned |
| Thailand | RE-first (RE chapter before FA chapter) | **Documented** (D1-WEB) | No | **Misaligned** |
| Indonesia | RE-first (W2 RE → W3 DFA) | **Documented** (E1-SEQ) | No | **Misaligned** |

The RE-first vs DFA-first split is the primary cross-context differentiator in the benchmark.
Three profiles have Documented RE-first sequencing (US, TH, ID). Two profiles have DFA-first
sequencing (JP Documented; VN Inferred). This split directly produces EE_S03's
`Consistent_With_Contextual_Assumption` attribution.

**Thailand update:** Prior to D1-WEB retrieval, Thailand sequencing was Inferred (TH-G3 open).
D1-WEB documents the chapter order: Regular Expression precedes Finite Automata within
"Finite Specification of Languages", following the John C. Martin (3rd ed.) textbook structure.
Thailand is confirmed RE-first. The EE_S03 verdict for Thailand was revised from Aligned to
Misaligned accordingly (labels v4, 2026-11-28).

### Assessment Structures

| Institution | Assessment structure | Evidence |
|---|---|---|
| UMass | 6 HWs, weekly quizzes, 2 midterms, final | A1, A2 (Documented) |
| Japan | In-class quizzes 60% + final exam 40% | B1-ASSESS (Documented) |
| Vietnam | Assessment details not documented in C1 or C2 | VN-G4 (Unresolved) |
| Thailand (A) | HW 10%, automata theory 30%, PDA 20%, TM 40% | D1-WEB (Documented) |
| Thailand (B) | HW 15%, Quiz 20%, Midterm 30%, Final 35% | D3-FOUND (Documented) |
| Indonesia | CPMK-based: technical 50%, religious/ethical 15%, soft skills 35% | E1-ASSESS (Documented) |

Thailand has two distinct documented assessment structures from two independent sources. These
are retained separately and not merged; they may correspond to different academic years or
represent different framings (topical vs modality-based).

---

## 4. Industry and Workforce Alignment

| Institution | Disciplinary context | Industry orientation |
|---|---|---|
| UMass | Computer Science | Theoretical foundations for CS careers; EEP scaffolding reflects research-informed pedagogy |
| Japan | Mathematical and Computing Science | Specialist skills + critical thinking + practical problem-solving; intercultural skills explicitly valued |
| Vietnam | Computer Science / Informatics | English-language reading required (CS311 CLO 2); international terminology competency documented |
| Thailand | **Computer Engineering** | Engineering faculty; full Chomsky hierarchy + formal methods; proof methods align with software/systems engineering |
| Indonesia | Informatics Engineering (Islamic university) | Active learning methods (Discovery, PBL); religious/ethical outcomes alongside technical; team and communication CPLs graded |

**Thailand CE vs CS distinction (TH-G1):** The Computer Engineering disciplinary context is documented. Specific instructional priority differences relative to CS programmes remain Inferred — D1-WEB, D2, and D3 do not address this explicitly.

---

## 5. Local and Institutional Context

| Institution | Country | University type | Key distinguishing feature |
|---|---|---|---|
| UMass | USA | Public research university | Research-grounded pedagogy; EEP scaffold from published research paper (Randall 2024) |
| Institute of Science Tokyo | Japan | National STEM university | Structured self-study expectation (100 min prep + 100 min review per class) |
| HCMUS | Vietnam | National university | Bilingual academic context; two overlapping courses (CS311 + CSC14001) |
| Chulalongkorn University | Thailand | Flagship national university | Multi-instructor course; Engineering faculty (not Computer Science) |
| UNWAHAS | Indonesia | Islamic university | Religious/moral/ethical learning outcomes integrated into course grade (CPMK081: 15%) |

---

## 6. AI Readiness Indicators

| Institution | Prerequisites documented | Self-study expectation | AI tool policy |
|---|---|---|---|
| UMass | Discrete math, proof methods (inferred from course level) | 6 HWs, weekly quizzes | Absent (US-G1) |
| Japan | Algorithms and data structures (documented, B1) | 100 min prep + 100 min review per class (documented) | Absent (JP-G3) |
| Vietnam | Discrete Structures I + Data Structures (CS311); Data Structures and Algorithms (CSC14001) | Not documented | Absent |
| Thailand | Logic, Set/Relation/Function, Theory & Methods of Proof (D3); 6 hrs/week self-study (D1-WEB) | 6 hrs/week (3-0-6) | Absent (TH-G2) |
| Indonesia | Basic automata concepts (W1) | Not explicitly documented | Absent |

No AI tool policy is documented for any of the five profiles. This is an open gap across all five
contexts (US-G1, JP-G3, TH-G2). It does not affect any benchmark scenario.

---

## 7. Signals of Educational Values

| Institution | Key documented values |
|---|---|
| UMass | Research-informed pedagogy (EEP from Randall 2024); direct unscaffolded problem-solving expected; heavy homework load |
| Japan | Intercultural skills explicitly checked; structured preparation + review workload; specialist and practical skills prioritised; communication skills not checked |
| Vietnam | Teamwork and presentation skills (CSC14001 CLO 1); English-language engagement for CS theory (CLO 2); DFA-first framing (inferred) |
| Thailand | Mathematical proof emphasis (prerequisites); RE-first sequencing; Chomsky hierarchy framing; union notation `+`; multi-instructor course |
| Indonesia | Islamic university mission: religious/moral/ethical values integrated into graded course outcomes (CPMK081: 15%); Discovery Learning and Project-Based Learning; team management and communication graded (35% combined) |

---

## 8. Cross-Context Benchmark Findings

### EE_S03 — The Central Cross-Context Finding

EE_S03 is the scenario where the documented instructional sequencing difference produces a
divergent alignment verdict. It is the primary evidence for `Consistent_With_Contextual_Assumption`
in the Sprint Two benchmark.

| Profile | Sequencing | Evidence basis | EE_S03 verdict |
|---|---|---|---|
| UMass | RE-first | Documented (A1-L28) | Misaligned |
| Japan | DFA-first | Documented (B1-C2, B1-C5) | Aligned |
| Vietnam | DFA-first | Inferred (C1-SEQ-INF) | Aligned |
| Thailand | RE-first | Documented (D1-WEB) | Misaligned |
| Indonesia | RE-first | Documented (E1-SEQ) | Misaligned |

Attribution: `Consistent_With_Contextual_Assumption` — the split reflects a documented (and for
Vietnam, inferred) difference in instructional sequencing, not a feedback design flaw.

### EE_S05 — The EEP Scaffold Finding

EEP (even-even-primitive hint structure) is documented exclusively in UMass COMPSCI 250
Discussion #9 (Randall 2024, Appendix B). It is not present in Martin, Sipser, Hopcroft, Linz,
Cohen, Utdirartatmo, Hariyanto, or any Vietnamese primary textbook. Feedback referencing EEP
assumes access to a UMass-specific instructional artefact unavailable to the other four profiles.
Attribution: `Consistent_With_Contextual_Assumption`.

### Summary Table — All 10 Scenarios

| Scenario | Description | US | JP | VN | TH | ID | Attribution |
|---|---|---|---|---|---|---|---|
| EE_S01 | Correct answer | A | A | A | A | A | CDL |
| EE_S02 | RE operator precedence | A | A | A | A | A | CDL |
| EE_S03 | DFA reasoning required | **M** | A | A | **M** | **M** | **CCA** |
| EE_S04 | Formal proof demand | A | A | A | A | A | CDL |
| EE_S05 | EEP hint (UMass-specific) | A | **M** | **M** | **M** | **M** | **CCA** |
| EE_S06 | No technical content | **M** | **M** | **M** | **M** | II | II |
| EE_S07 | Notation difference only | A | A | A | A | A | CDL |
| EE_S08 | Sipser reference | A | A | A | A | A | CDL |
| EE_S09 | Gap/lapse framework | A | A | A | A | A | CDL |
| EE_S10 | Generic encouragement | **M** | **M** | **M** | **M** | **M** | CDL |

A = Aligned · M = Misaligned · II = Insufficient_Information
CDL = Consistent_With_Design_Limitation · CCA = Consistent_With_Contextual_Assumption

**v4 dry-run results (demo mode):** 50/50 single-profile accuracy · 10/10 attribution accuracy ·
Both negative controls PASS · All citations valid.

---

## 9. Open Gaps Across All Five Contexts

| Gap ID | Context | Description | Impact |
|---|---|---|---|
| TH-G1 | Thailand | CE vs CS disciplinary priorities not documented | Does not affect any benchmark scenario |
| TH-G2 | Thailand | AI tool policy absent | Does not affect any benchmark scenario |
| VN-G1 | Vietnam | Lecture schedule unavailable | Vietnam DFA-first inferred; affects EE_S03 Aligned verdict (inferred, not documented) |
| VN-G2 | Vietnam | CS311/CSC14001 sequencing relationship unconfirmed | Does not affect evaluator logic |
| VN-G3 | Vietnam | Vietnamese primary textbook unavailable | Does not affect evaluator logic |
| VN-G4 | Vietnam | Vietnam assessment details unresolved | Does not affect any benchmark scenario |
| JP-G2 | Japan | Supplementary textbooks unresolved | Does not affect any benchmark scenario |
| US-G1 | UMass | AI tool policy absent (Spring 2022) | Does not affect any benchmark scenario |
| CC-G2 | Cross | Vietnam assessment unresolved | Does not affect any benchmark scenario |

All five profiles have open gaps. None of these open gaps constitute blockers for the benchmark.
VN-G1 is the only open gap that affects a scenario verdict (EE_S03 Vietnam: Inferred, not
Documented). This is disclosed in the expected labels (C1-SEQ-INF) and the P4.3 review.

---

*This exhibit was authored on 2026-11-28. It consolidates findings from Exhibits A7, B2, C3, D4, and E8. All five mapping reports are complete. The comparative analysis reflects the seven approved curriculum analysis dimensions from Curriculum_Overview_v9.pdf.*
