---
disciplina: DPE
tipo: notas
origem: ai_made
semana: W47
assunto: Fast research paper reading playbook for the dissertation (3-pass method + Buzan speed reading, adapted to pump scheduling literature)
ano_letivo: 2026/2027
tags:
  - dpe
  - research_methodology
  - literature_review
  - speed_reading
  - playbook
---

# Fast Paper Reading Playbook (Dissertation Edition)

> [!IMPORTANT] The one idea
> You will not get fast by moving your eyes faster over equations. You get fast by **(1) not reading most papers past the abstract, (2) reading the rest in the right order with a question in your head, and (3) writing what you extract straight into one place.** Raw speed reading only helps on the prose parts (introduction, discussion), and that is where Buzan's drills are worth using.

Sources merged here:
- [[how_to_read_research_papers_dpe]] and [[reusable_paper_note_template]] (3-pass method, Keshav 2007 via the Consensus guide by B. Olivier)
- *The Speed Reading Book*, Tony Buzan (`00_livros_g/The-Speed-Reading-Book-Tony-Buzan.pdf`)
- [[w44_dpe_super_article_and_thesis]] (how your supervisor writes and reads papers)
- [[guide_literature_review_vs_state_of_the_art]] and [[dissertation_research_architecture]] (what you actually need from the literature)
- [[learning_better_with_less_reading]] (your own notes: 80/20, Feynman, skimming)

---

## 1. What to keep from Buzan, and what to drop

Buzan is useful for **habits and process**, not for his speed claims. Reading research (e.g., Rayner et al., 2016, *Psychological Science in the Public Interest*) shows a real speed versus comprehension trade-off: above roughly 400 to 500 wpm you are skimming, not reading. Skimming is fine, as long as you know that is what you are doing and why.

| Buzan idea | Use it for papers? | How |
| :--- | :--- | :--- |
| **Set goals / "mental set" before reading** (Jefferson: know why you read) | ✅ Core | Write the one question this paper must answer for you *before* opening it. |
| **Preview = "know the map before the territory"** | ✅ Core | This *is* Pass 1. Never read a paper top to bottom on first contact. |
| **Skimming vs scanning** | ✅ Core | Skim = get the overview (Pass 1). Scan = hunt one fact (e.g., "what network did they test on?", "what was the baseline?"). |
| **Guide / pacer** (pen or cursor moved under the line) | ✅ On prose | Use it on intro, discussion and literature sections. It cuts regressions and keeps focus. Drop it on equations. |
| **Stop regressions and back-skipping** | ✅ With a rule | Do not re-read a sentence "just in case". Mark it and keep going; the next sentences usually fix it. Only go back if a *definition* blocks you. |
| **Underline unknown words, do a "Dictionary Run" at the end** | ✅ | Unknown term → write it in "Terms to look up" in the template, keep reading, look all of them up at the end. |
| **Paragraph structure** (first and last sentence carry the point; linking paragraphs summarize) | ✅ | In the introduction and discussion, read first + last sentence of each paragraph. Linking paragraphs ("In this paper we...") are gold. |
| **Sessions of 20 to 50 min, breaks, recall peaks at start and end** | ✅ | 45 min block → 5 to 10 min break. End each block with a recall summary (Section 5). |
| **Sub-vocalisation as a memory tool** | ✅ | "Shout internally" the key number and the key limitation of the paper. |
| **Mind Map Organic Study Technique (MMOST)** | ✅ Adapted | Browse → set time and amount → map prior knowledge → goals; then overview → preview → inview → review. That maps cleanly onto the 3 passes (Section 3). |
| **Knowledge File** (one growing store, "read it as a book" every month; it eventually *shrinks*) | ✅ Core | Your **literature matrix** + Zotero. Every paper ends as one row. Review the matrix weekly. |
| **Metronome / acceleration drills** | ⚠️ Training only | 10 min/day on easy English prose for 2 to 3 weeks (Section 6). Never on a paper you need to judge. |
| **Wide peripheral vision, holding the page far away** | ⚠️ Minor | Read on a big screen at a normal distance, two-column PDFs in single-column view if possible. |
| **Vertical wave, zig-zag, loop, 1000+ wpm on everything** | ❌ Drop for papers | Fine for triaging a pile of abstracts or a newspaper, useless for a formulation section. |
| **"Backward reading", "photographic memory", 400 000 wpm stories** | ❌ Ignore | No evidence. Do not build habits on them. |

---

## 2. The funnel: most speed comes from here

Think of the literature as a funnel. Each stage has a **time cap** and an **exit decision**.

| Stage | Time per paper | What you read | Exit decision | Typical share that survives |
| :--- | :--- | :--- | :--- | :--- |
| **0. Triage** | 30 to 90 s | Title, abstract, year, venue, one figure | Keep / Drop / "Cite only" | ~30 to 40 % |
| **1. Pass 1 (gist)** | 5 to 10 min | Abstract, conclusions, figures, intro last paragraph | Fill the 8-field row (Section 4) | ~40 % go deeper |
| **2. Pass 2 (argument)** | 30 to 60 min | Methodology + results, figures with numbers | Understand *how* they got the result | ~30 % go deeper |
| **3. Pass 3 (critical)** | 1 to 3 h | Assumptions, baseline, robustness | Strength + weakness you can defend in front of the jury | Only your **core 5 to 10** papers |

For your thesis, the Pass 3 papers are obvious candidates: Brás et al. (2026, Smart-DLS / Artigo 1), the Brás doctoral thesis (2025), Mala-Jetmarova et al. (2017 review), the strongest online MPC paper, the strongest RL paper, and the strongest heuristic (SAM/PAM style) paper. Everything else stays at Pass 1 or 2.

> [!TIP] Rule of thumb
> If after Pass 1 you cannot say which **silo** the paper belongs to (offline optimizer / online MPC / RL / rule-based heuristic) and what it **did not do**, you do not need Pass 2. You need a different paper.

---

## 3. The reading order for an engineering paper

Do not read in printed order. Read in **information density** order. Your supervisor said it directly: after the introduction he reads the methodology, and the results only confirm it.

**Pass 1 (preview, MMOST "overview + preview")**
1. **Before opening:** write your question (30 s). Example: *"Does this method keep the day-ahead plan, or does it re-optimize online?"*
2. **Title + keywords:** the keywords define the field and are your next search terms.
3. **Abstract, decoded** with the structure your supervisor teaches. Write one line each:
   `context → problem → proposed solution → method → case study/validation → result (with a number) → conclusion`
   If a block is missing (often the number or the validation), that is already a warning.
4. **Conclusions** (the claims the authors stand behind).
5. **Figures and tables, captions only.** In this field the figure of tank level vs time and the cost/switches table *are* the paper.
6. **Last paragraph(s) of the introduction:** the contribution list ("In this paper we..."). This is Buzan's "linking paragraph".
7. **Fill the 8 fields** (Section 4). Then decide: stop, or Pass 2.

**Pass 2 (inview)**
1. **Introduction, state of the art part:** read with the pacer, first + last sentence of each paragraph. Hunt for "*X did ..., but did not ...*" sentences. Copy them: they are free material for your Chapter 2 gap argument.
2. **Methodology:** slow down here; this is where Buzan does not apply. Identify: state $\mathbf{x}(t)$, decisions $\mathbf{u}(t)$, objective, constraints ($h_{\min} \le h(t) \le h_{\max}$, pressures, switches), solver, time step and horizon.
3. **Results:** pick the **one key claim** and find the number behind it in a table or figure. Does the number support the sentence as strongly as the text says?
4. Mark references worth reading next (this is how you find papers faster than through Scopus).

**Pass 3 (review, only core papers)**
Use the domain audit in [[reusable_paper_note_template]]: physical constraints, competitive baseline, uncertainty testing, real-time tractability. Finish with three separate verdicts: **validity**, **importance** (absolute € and kWh, not only %), **applicability** to a real network like yours.

---

## 4. The 8 fields to extract from every WSS control paper (your Knowledge File)

Every paper that passes Pass 1 becomes **one row** in the literature matrix. This is Buzan's Knowledge File: one place, reviewed weekly, which becomes your state of the art table and Chapter 2 almost by itself.

| # | Field | What to write | Why it matters for your thesis |
| :-: | :--- | :--- | :--- |
| 1 | **Silo / family** | Offline optimizer · Online MPC · RL/AI · Rule/heuristic · Hybrid | Places it in the gap matrix |
| 2 | **Network** | Benchmark name (Anytown, Van Zyl, ...) or real utility; size (tanks, pumps) | Toy vs realistic |
| 3 | **Decision variables** | On/off, VSD speed, duty-cycle; time step; horizon | Comparable with Smart-DLS? |
| 4 | **Uncertainty handling** | Deterministic · scenarios · robust · closed-loop feedback | Core of your gap |
| 5 | **Keeps a day-ahead economic plan?** | Yes / No / Re-optimizes every step | Economic-reference preservation |
| 6 | **Safety and switching** | Tank limits enforced? Switch penalties? | Hydraulic safety + anti-chattering |
| 7 | **Baseline and KPIs, with one number** | What it beats, by how much (€, kWh, switches, violations, solve time) | Importance, not just significance |
| 8 | **What it did NOT do** | One sentence | Feeds the gap argument directly |

These map onto your defensible gap from [[w47_dpe_research_sota]]: *economic-reference preservation, uncertainty rejection, hydraulic safety, switching protection and deployment latency, assessed jointly.* If a paper covers all five, it is a threat to your novelty: read it at Pass 3 immediately.

---

## 5. One reading session (45 min block, MMOST in practice)

| Minute | Action |
| :--- | :--- |
| 0 to 2 | **Prior-knowledge map:** 2-min mind map or 3 bullets of what you already know about today's topic. Write the session question. |
| 2 to 3 | **Time and amount:** decide how many papers and at which pass ("12 triages + 3 Pass 1"). Set a timer per paper. |
| 3 to 40 | **Read** with the funnel caps. Pacer on prose. Unknown terms go to a list, no detours. One matrix row per paper, written immediately. |
| 40 to 45 | **Recall review, book closed:** for each paper, write the summary sentence from memory: *"On [network], [authors] used [method] to [question] and found [result with number]; it does not [gap]."* If you cannot, the paper did not go in. |

Then a 5 to 10 min break away from the screen. Two or three blocks per day is a realistic sustained load.

**Weekly (30 min):** read your matrix "as a book" (Buzan's monthly Knowledge File review, made weekly). Merge duplicates, update the gap matrix, and pick next week's Pass 3 papers.

---

## 6. Optional speed drill (10 min per day, 2 to 3 weeks)

Only for raw prose speed, which pays off on introductions, reviews and discussions.

1. **Baseline:** read 3 min of an easy English review introduction normally. wpm = words ÷ minutes. Note it.
2. **Pacer drill (3 min):** pen or cursor under each line, smooth, slightly too fast for comfort (Buzan's "gym weight" idea).
3. **Overspeed (2 min):** go about 2× faster than comfort, accept low comprehension.
4. **Back to normal (3 min):** read for comprehension again; it should feel slower than it is. Measure wpm.
5. **Check comprehension** with a 2-line recall. If it drops, slow down. Comprehension wins.

Realistic target: from ~250 to ~400 wpm on prose. Methods sections stay slow, and that is correct.

---

## 7. Tools and AI, used safely

- **Zotero highlight colours** (consistent, so the `zotero-note-extractor` skill can pull them later):
  🟡 claim/result · 🔴 limitation or "did not do" · 🟢 method/formulation · 🔵 number/baseline/KPI · 🟣 sentence to cite in Chapter 2.
- **Consensus / AI summaries = the map, not the territory.** Use them for triage and for "do other studies agree?". Never cite a paper you have not read yourself, and check every DOI (your supervisor's warning: invented DOIs are a real risk).
- **Text-to-speech at 1.5×** (from your own notes) works for review papers and discussions when you are tired, not for methodology.
- **Feynman check** (your notes): if you cannot explain the paper's method in 3 sentences to a colleague, go back to Pass 2 for that section only.

---

## 8. Cheat sheet (pin this)

```
BEFORE  : question in 1 line · 2-min prior-knowledge map · set paper count + timer
TRIAGE  : title + abstract + 1 figure  → 60 s → keep / drop / cite-only
PASS 1  : abstract (decode 7 blocks) → conclusions → figures → intro last ¶ → 8 fields
PASS 2  : intro ¶ first+last sentences (hunt "did not") → method (x, u, J, constraints) → 1 claim ↔ 1 number
PASS 3  : core 5–10 only · baseline · uncertainty · real-time · validity / importance / applicability
HABITS  : pacer on prose · no regressions · unknown words → list · 45 min + break · recall summary
STORE   : 1 matrix row per paper · weekly review · if a paper covers all 5 gap criteria → read NOW
```
