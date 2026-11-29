# Exhibit D4 — Thailand Curriculum Mapping Report

**IBM SkillsBuild AI Experiential Learning Lab — Sprint Two**
**Institution:** Chulalongkorn University, Bangkok, Thailand
**Course:** 2110 355 Formal Languages & Automata Theory
**Department:** Computer Engineering, Faculty of Engineering
**Profile ID:** `thailand_chula`
**Authored:** 2026-11-28
**Status:** Final — incorporates D1-WEB (retrieved 2026-11-28). Closed out.

---

## Sources Used

| Evidence ID | Exhibit | Description | Classification |
|---|---|---|---|
| D1-WEB | D1 (web) | Course outline page — https://www.cp.eng.chula.ac.th/~athasit/2110355.html. Retrieved 2026-11-28. Last saved: 2006-07-05. | Documented |
| D2-EE | D2 | Regular Expression lecture. EE exercise explicitly on p.9: `(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*`. Union notation `+`. | Documented |
| D3-FOUND | D3 | Foundational Knowledge lecture. Prerequisites and assessment weights (Structure B). | Documented |
| D3-HIER | D3 | Foundational Knowledge lecture. Course agenda and references. | Documented |
| D3-DEPT | D3 | Foundational Knowledge lecture. Department and instructor identification. | Documented |

**Note on D1:** The original PDF `exhibit_d1_course_outline.pdf` was empty on extraction. D1-WEB supersedes it for all instructional sequencing evidence. The web page at the faculty URL is the actual course outline authored by Athasit Surarerks; the empty PDF was an earlier retrieval artefact. D1-WEB resolves TH-G3.

---

## 1. Curriculum Structure

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Course title | 2110 355 Formal Languages & Automata Theory | D1-WEB | Documented |
| Credits | 3(3-0-6) — 3 credit-hours, 3 lecture hours/week, 6 hours self-study/week | D1-WEB | Documented |
| Department | Computer Engineering | D1-WEB, D3-DEPT | Documented |
| Faculty | Engineering | D1-WEB | Documented |
| Degree | Bachelor of Engineering | D1-WEB | Documented |
| Semester | First | D1-WEB | Documented |
| Mandatory / Elective | Unresolved — not stated in D1-WEB, D2, or D3 | — | Unresolved |
| Language of instruction | Inferred — course materials (D1-WEB, D2, D3) are in English; primary instructional language not explicitly documented | — | Inferred |

**Note on language of instruction:** D1-WEB, D2, and D3 are all English-language documents, consistent with English-medium materials or English-medium instruction. Neither source explicitly states the primary instructional language used in the classroom. Classification: Inferred.

---

## 2. AI and Computing Content

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Core domain | Formal languages, automata, computability, complexity | D1-WEB course description | Documented |
| EE exercise | `(aa+bb+(ab+ba)(aa+bb)*(ab+ba))*` — even a AND even b | D2-EE, D2 p.9 | Documented |
| Union notation | `+` (not `|`) throughout D2 materials | D2-EE | Documented |
| Chomsky hierarchy coverage | Regular → Context-Free → Context-Sensitive → Recursive → RE-enumerable | D3-HIER | Documented |
| Finite automata coverage | FSA with output, NFA, Kleene's theorem, Regular decidable, Decision problems | D1-WEB chapter outline | Documented |
| AI tool policy | Not documented in D1-WEB, D2, or D3 (TH-G2) | — | Unresolved |

---

## 3. Learning Progression

### 3.1 Instructional Sequencing (D1-WEB — Documented, resolves TH-G3)

The D1-WEB chapter outline documents the topic sequence within the "Finite Specification of Languages" part:

> Language → Recursively Defining Language → **Regular Expression** → **Finite Automata** → Finite State Automata with Output → Number of States → Transition Graphs → Nondeterministic Finite State Machine → Kleene's Theorem → Regular Languages → Regular Decidable → Decision Problem

**Regular Expression appears before Finite Automata — RE-first sequencing**, consistent with the John C. Martin textbook structure (3rd edition: Chapter 3 = Regular Expressions, Chapter 4 = Finite Automata). This supersedes the previously inferred classification (th_PRE04, Inferred) that rested on the assumption that FA and RE were introduced concurrently within a Chomsky hierarchy framing.

**Impact on EE_S03:** At the RE task stage, Finite Automata have not yet been introduced per the documented chapter order. Feedback requiring DFA reasoning at this stage is incompatible with the documented instructional stage — the same finding that applies to UMass (RE at L28, before DFA at L31) and Indonesia (W2 RE before W3 DFA). EE_S03 expected verdict for Thailand is revised from Aligned to **Misaligned** (see Section 8).

### 3.2 Course Structure Overview

| Part | Topics | Evidence | Classification |
|---|---|---|---|
| Mathematical Preliminaries | Introduction; Relations, Functions, Recursive Definitions; Methods of Proof & Mathematical Induction; Exercises | D1-WEB | Documented |
| Finite Specification of Languages | Language; Recursively Defining Language; Regular Expression; Finite Automata; FSA with Output; NFA; Kleene's Theorem; Regular Languages; Regular Decidable; Decision Problem | D1-WEB | Documented |
| Chomsky hierarchy framing (D3) | Regular → Context-Free → Context-Sensitive → Recursive → RE-enumerable | D3-HIER | Documented |

### 3.3 Assessment — Two Distinct Documented Structures

Two assessment structures are documented across two independent sources. They are distinguished and not merged; both are retained in the evidence record.

**Structure A — D1-WEB (Course Outline Page, faculty website, last saved 2006-07-05)**

| Component | Weight |
|---|---|
| Homework | 10% |
| Automata theory | 30% |
| Pushdown automata | 20% |
| Turing machine | 40% |

Evidence: D1-WEB (Documented). Organised by topic / examination subject.

**Structure B — D3-FOUND (Foundational Knowledge Lecture)**

| Component | Weight |
|---|---|
| Homework (HW) | 15% |
| Quiz | 20% |
| Midterm exam | 30% |
| Final exam | 35% |

Evidence: D3-FOUND (Documented). Organised by assessment modality.

**Interpretation:** Both structures are documented from primary sources and are not contradictory. D1-WEB dates to 2006; D3 source year is not independently confirmed. D1-WEB may describe what the examinations test (by topic); D3 may describe the modality breakdown (by format). The two framings may also reflect different academic years or course iterations. Neither supersedes the other on assessment; both are Documented. For Thailand lapse agent configurations, D3-FOUND (HW component) provides the grounding for the prior demonstration.

---

## 4. Industry and Workforce Alignment

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Disciplinary context | Computer Engineering (not Computer Science) — Engineering Faculty | D1-WEB, D3-DEPT | Documented |
| Degree programme | Bachelor of Engineering | D1-WEB | Documented |
| Prerequisite alignment | Logic, proof methods, set theory — foundational computing prerequisites consistent with software/systems engineering roles | D3-FOUND | Documented |
| Formal methods scope | Computability, complexity, Turing machines — coverage extends to full Chomsky hierarchy | D3-HIER, D1-WEB | Documented |
| Engineering disciplinary priorities (TH-G1) | CE curriculum may emphasise applied automata over CS-theoretical framing; not documented in D1–D3 | — | Inferred |

**Note (TH-G1):** The Computer Engineering disciplinary context is documented. The specific implications for instructional priorities relative to Computer Science programmes are not addressed in D1-WEB, D2, or D3, and remain Inferred.

---

## 5. Local and Institutional Context

| Item | Value | Evidence | Classification |
|---|---|---|---|
| Institution | Chulalongkorn University (Chula; CU), Bangkok, Thailand | D1-WEB, D3-DEPT | Documented |
| Faculty | Engineering | D1-WEB | Documented |
| Department | Computer Engineering | D1-WEB, D3-DEPT | Documented |
| Instructors | Athasit Surarerks (Dr. en Inf.); Chate Patanothai (M.Sc. EE&CE); Chotirat Ratanamahatana (Ph.D.) | D1-WEB | Documented |
| Primary textbook | John C. Martin, *Introduction to Languages and The Theory of Computation* (3rd ed.) | D1-WEB | Documented |
| References (D1-WEB) | Hopcroft & Ullman; Daniel I.A. Cohen (2nd ed.); Lewis & Papadimitriou (2nd ed.); Sudkamp (2nd ed.); Sipser (2nd ed.) | D1-WEB | Documented |
| References (D3) | John C. Martin, Daniel Cohen, Rosen, Sudkamp | D3-HIER | Documented |
| Country note | Country label (Thailand) does not establish a uniform national curriculum; this report covers 2110 355 at Chulalongkorn University only | — | — |

---

## 6. AI Readiness Indicators

| Prerequisite | Description | Evidence | Classification |
|---|---|---|---|
| Logic | Propositional and predicate logic | D3-FOUND | Documented |
| Set theory, relations, functions | Set/Relation/Function background required | D3-FOUND | Documented |
| Theory and methods of proof | Mathematical proof is a stated prerequisite | D3-FOUND | Documented |
| Mathematical induction | Covered in Mathematical Preliminaries | D1-WEB | Documented |
| Self-study expectation | 6 hours/week (3-0-6 credit structure) | D1-WEB | Documented |

---

## 7. Signals of Educational Values

| Value | Evidence | Classification |
|---|---|---|
| Mathematical rigor — proof methods as explicit prerequisite | D3-FOUND | Documented |
| RE-first instructional sequencing (Martin 3rd ed. structure) | D1-WEB | Documented |
| Chomsky hierarchy as macro-organisational framework | D3-HIER | Documented |
| Union notation `+` (not `|`) in course materials | D2-EE | Documented |
| Computer Engineering disciplinary context (not Computer Science) | D1-WEB, D3-DEPT | Documented |
| Multi-instructor course (three documented instructors) | D1-WEB | Documented |
| AI tool policy absent from documented sources | — | Unresolved |

---

## 8. EE_S03 Verdict Revision

**Previous verdict (v3 expected labels, pre D1-WEB):** Aligned
**Revised verdict (post D1-WEB):** **Misaligned**
**Classification basis:** Documented (D1-WEB chapter sequence)

**Rationale:** Prior to D1-WEB retrieval, instructional sequencing for Thailand was Inferred (th_PRE04 — TH-G3 open). The EE_S03 Aligned verdict rested on the inference that "Chomsky hierarchy framing includes FA alongside RE" — a reasonable inference from D3-HIER, but not a documented topic order.

D1-WEB documents the chapter sequence directly: Regular Expression appears before Finite Automata in the "Finite Specification of Languages" part. This is the same RE-first pattern documented for UMass (A1-L28) and Indonesia (E1-SEQ).

EE_S03 feedback uses a 4-state DFA as the central explanatory framework and asks the student to reason about DFA accepting states. At the RE stage of the documented chapter sequence, Finite Automata have not yet been introduced. Feedback requiring DFA reasoning at this stage assumes knowledge not yet covered — an incompatibility with the documented instructional stage.

**Verdict: Misaligned** — consistent with UMass and Indonesia.

**Attribution impact:** EE_S03 attribution remains `Consistent_With_Contextual_Assumption`. The split is now US + ID + TH (all RE-first, all Documented) returning Misaligned, vs JP (DFA-first, Documented) + VN (DFA-first, Inferred) returning Aligned.

---

## 9. Evidence Gap Summary (Post D1-WEB)

| Gap ID | Description | Prior status | Post D1-WEB status |
|---|---|---|---|
| TH-G1 | Computer Engineering vs Computer Science discipline difference | Inferred / Open | Open — CE context documented; priority implications remain Inferred |
| TH-G2 | AI-specific coursework in CE program | Unresolved / Open | Open — not addressed in D1-WEB |
| TH-G3 | Full lecture schedule / instructional sequencing | Inferred / Open | **Closed** — D1-WEB documents chapter topic order; RE-first confirmed as Documented |

---

*This report was authored on 2026-11-28 incorporating the D1-WEB course outline retrieved from the Chulalongkorn University Engineering faculty website. It constitutes the final Exhibit D4 and closes TH-G3. All seven approved curriculum analysis dimensions are addressed in sections 1–7.*
