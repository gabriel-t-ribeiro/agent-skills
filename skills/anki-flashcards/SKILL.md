---
name: anki-flashcards
description: Generates high-retention engineering flashcards for Anki based on cognitive retrieval theory (Theory, Method, Mental Model), enforces strict formatting (single semicolon delimiter, MathJax, PT-PT terminology), manages vault notes/checklists, and syncs via AnkiConnect after user approval. Use whenever the user requests flashcards, Anki deck creation, review cards, or mentions generating cards for a course, week, or lecture.
---

# Anki Flashcards Skill: Cognitive Engineering Methodology & AnkiConnect Pipeline

This skill automates the creation, formatting, storage, and synchronization of high-yield engineering flashcards into Anki following cognitive retrieval practice guidelines (*Spaced Retrieval Practice*).

---

## 1. Activation & Trigger Scope

Activate this skill when:
- The user asks to generate, update, or inspect flashcards (e.g. *"faz flashcards de MA"*, *"cria cartões da semana 40"*, *"gera flashcards sobre o paper X"*).
- The user asks to inject or sync pending cards into Anki via AnkiConnect.
- Checking missing flashcards across academic course folders.

---

## 2. Cognitive Quotas & Methodological Principles

Every deck/week must be decomposed into the **Mechanical Engineering Triad** with balanced quotas (total: **6 to 10 cards per lecture/week**; up to 12–15 only if purely theoretical):

```
                   ┌────────────────────────┐
                   │  ENGINEERING FLASHCARD │
                   └───────────┬────────────┘
     ┌─────────────────────────┼─────────────────────────┐
     ▼                         ▼                         ▼
┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│    1. THEORY     │      │    2. METHOD     │      │ 3. MENTAL MODEL  │
│ Validity limits, │      │ Canonical steps, │      │ Causal predict,  │
│ physical bounds  │      │ if-then rules    │      │ parameter shifts │
│ (3–5 cards)      │      │ (2–3 cards)      │      │ (1–2 cards)      │
└──────────────────┘      └──────────────────┘      └──────────────────┘
```

1. **Theory & Boundary Conditions (3–5 cards, or up to ~10 for purely theoretical modules):**
   - Valid application limits, simplifying assumptions, fundamental laws.
   - Example Front: *Sob que condições de escoamento é válida a equação de Bernoulli ao longo de uma linha de corrente?*
   - Example Back: *1. Fluido incompressível; 2. Não viscoso (sem atrito); 3. Regime estacionário; 4. Sem trabalho mecânico ou transferência de calor.*

2. **Method of Resolution (2–3 cards):**
   - Focus on problem schemas, sequence of operations, "what is step 1?", when to apply method X vs. Y.
   - Example Front: *Qual é a sequência canónica de 4 passos para determinar reações num sistema hiperestático pelo Método da Sobreposição?*
   - Example Back: *1. Escolher a reação redundante e libertar o vínculo (isostático base)<br>2. Calcular deslocamentos no ponto libertado pelas cargas externas (\(w\))<br>3. Calcular deslocamento pela força unitária redundante (\(f\))<br>4. Impor compatibilidade geométrica (\(w + R \cdot f = 0\)) e isolar \(R\).*

3. **Mental Model & Causal Prediction (1–2 cards):**
   - Qualitative simulation of physical behavior upon parametric change.
   - Example Front: *Num veio circular sujeito a torção pura em regime elástico, se duplicarmos o diâmetro exterior (\(d \to 2d\)) mantendo o binário constante, o que acontece à tensão máxima (\(\tau_{\max}\))? Justifique fisicamente.*
   - Example Back: *Diminui por um fator de 8 (\(\tau_{\max} \propto 1/d^3\)). O módulo de resistência à torção aumenta 8 vezes (\(2^3 = 8\)), distribuindo o binário por uma secção muito mais rígida nos pontos periféricos.*

### Disciplinary Exceptions
- **MA (Maquinagem Avançada):** Artistic and aesthetic project concepts (e.g. sculptures, organic vs. faceted duality, cellular aluminum foam prototypes) belong exclusively to group shop work and **MUST NEVER HAVE FLASHCARDS**. Cards in MA are strictly reserved for scientific theory, cutting mechanics, tool wear models, Taylor equations, and exam calculations.
- **SAVI, ADPE, DPE:** Conceptual project milestones, computer vision pipelines, and dissertation design trade-offs are examinable and may have flashcards upon request.

---

## 3. Strict Formatting & Invariants

Anki CSV import files (`.txt`) have strict syntax requirements:

1. **Strictly ONE Semicolon (`;`) per line:**
   - Format: `Question;Answer`
   - **CRITICAL:** Never use `;` inside the question or answer text. If a second semicolon appears, Anki treats it as a 3rd field and silently truncates the answer. Use commas, dashes (`—`), or colons (`:`) instead.
2. **Linebreaks for Steps and Lists:**
   - Use HTML `<br>` tags to force line breaks in multi-step answers (e.g., `1. Passo A<br>2. Passo B<br>3. Passo C`).
3. **Math Formatting (MathJax):**
   - Use `\( ... \)` for inline math.
   - Use `\[ ... \]` for block math.
   - Do NOT use plain `$` delimiters in text files intended for Anki.
4. **Linguistic Standard:**
   - Flashcards can be drafted in either **Portuguese of Portugal (PT-PT)** or **US English**.
   - **Portuguese Course Terminology Rule (Bilingual Parenthetical):** When flashcards are drafted in English for a Portuguese university course/exam (e.g., PPFM, MA, SAVI, ADPE), **always include the exact PT-PT technical term in parentheses** next to key concepts, phenomena, and parameters (e.g., *flank wear (desgaste de flanco)*, *glass transition temperature (temperatura de transição vítrea)*, *chip formation (formação de apara)*) so the user immediately recognizes the terminology on Portuguese tests.
   - When drafting in Portuguese (or in PT-PT parentheticals): maintain strict technical and academic PT-PT (*maquinagem*, *arrefecimento*, *varrimento*, *empeno*, *cedência*, *escoamento*). Zero PT-BR syntax or terminology (*usinagem*, *resfriamento*, *varredura*).

---

## 4. Chat Presentation & Two-Phase Ingestion Protocol

To ensure full readability and prevent accidental file creation before user validation, always follow this strict two-phase workflow:

### Phase 1: Clean Chat Review (Markdown Only)
When generating flashcards, **DO NOT create or edit any `.txt` files yet, and DO NOT call AnkiConnect**.
First, output the candidate cards directly in the chat formatted as clean, easily readable Markdown:

```markdown
### [Card Category / Topic Name]
**Front:** [The focused retrieval question]  
**Back:** [The concise answer, physical mechanism, or step sequence]
```

- **Render Math Live:** All equations must use standard KaTeX math (`\( ... \)` inline, `\[ ... \]` display) so they render visually in the chat.
- **Explain Context:** Include a brief 1-line note explaining why each card matters for the exam, paper defense, or mental model.
- **Ask for User Approval:** Conclude by asking the user to review/approve the cards before persisting.

---

### Phase 2: File Persistence, AnkiConnect Sync & Content Coverage Logging (Post-Approval Only)
**ONLY after the user reviews and confirms the cards in chat** (e.g., *"looks good"*, *"add them"*, *"push to anki"*):

1. **Format into Anki CSV Syntax:**
   - Convert the approved cards into strictly `Question;Answer` lines (exactly one semicolon `;` per line).
   - Convert linebreaks in answers to `<br>`.
   - Ensure KaTeX formulas remain in `\( ... \)` or `\[ ... \]`.
2. **Save Deck File (`.txt`):**
   - Save at: `<disciplina>_flashcards/w<semana>_<disc>_fc/w<semana>_<disc>_fc.txt` (or custom deck path requested for independent projects).
3. **Target Deck (resist creating decks):**
   - Anki ALREADY has one deck per course: `PPFM`, `MA`, `ADPE`, `DPE`, `ctf2`, `Learning`, each with topical subdecks (e.g. `PPFM::4. Simulação CFD (Polyflow), Malha, Evolution & Otimização`). The deck is the course sigla, NOT the vault folder name: never use names like `2m1s_PPFM` or `<folder>::<report>`.
   - **Resist creating new top-level decks.** Create one only if the user explicitly asks for it.
   - **New subdecks are fine** when no existing subdeck fits the topic (e.g. a `DPE::SotA Papers` subdeck for paper cards). Keep the name short and topical, and prefer an existing subdeck when one fits.
   - Before syncing, list decks (`deckNames` via AnkiConnect) and choose the best-fitting existing deck/subdeck. If unsure, ask in chat.
   - `scripts/ankiconnect_sync.py` creates a missing deck only if it is a subdeck of an existing deck; any new top-level deck needs `--create-deck`.
4. **Dispatch to AnkiConnect (Seamless Background Launch):**
   - Execute `scripts/ankiconnect_sync.py` to push notes to `http://127.0.0.1:8765`.
   - **Auto-Launch Without Stealing Focus:** If Anki is closed, the script automatically launches it silently in the background (`open -g -a Anki`), waits a few seconds for AnkiConnect to respond, and syncs seamlessly without interrupting your workflow.
5. **Log Content Coverage in the Project's Tracking Checklist (Mandatory):**
   - **For University Vault (`0_uni_obsidian`):**
     - Update the central checklist in `uni_todo.md` under `# Flashcards Anki (Importados com Sucesso)`:
       - If the entry already exists, ensure it is marked `- [x]`.
       - If it is a new topic/deck or new lecture content, add an explicit bullet detailing **exactly which parts of the course content/topics now have FCs**, the file path, and card count:
         ```markdown
         - [x] **<DISCIPLINA> W<semana> — <Tópicos Cobertos / Conteúdos Especificados>:** `<disciplina>_flashcards/w<semana>_<disc>_fc/w<semana>_<disc>_fc.txt` (<N> cartões)
         ```
   - **For Other Projects / External Workspaces (e.g. `Estagio`, Dissertation, Independent Repos):**
     - Each active project with Anki cards must maintain its own dedicated flashcard tracking log (e.g. `flashcards_todo.md`, `README.md` under `flashcards/`, or the project's central task log).
     - Log the newly covered modules/topics with a checked box (`- [x]`), date, file location, and exact topics included so there is a continuous audit trail of what material is memorized in Anki.
6. **Update Global Index:**
   - Register the new deck and file in `locator.md`.

---

## 5. End-to-End Vault Workflow (Autonomous Sequence)

When invoked inside the academic vault (`0_uni_obsidian`):

1. **Check Pre-requisite Consolidated AI Note (`<disciplina>_ai_notes/`):**
   - Verify if `w<semana>_<disc>_ai_note.md` exists.
   - If missing, synthesize it first from classroom notes (`w<semana> ... .md`), slides (`<disciplina>_pdfs/`), and transcriptions (`<disciplina>_transcriptions/`).
2. **Synthesize Flashcard Candidates:**
   - Cross-reference the consolidated `ai_note`, transcripts, and PDF slides.
   - Select 6–10 high-yield concepts adhering to the 3-part quota.
3. **Execute Phase 1 (Chat Presentation):**
   - Present the cards using the clean **Front:** / **Back:** Markdown layout in chat.
   - Stop and wait for user confirmation.
4. **Execute Phase 2 (File, Anki Ingestion & Content Logging):**
   - Once approved, write the `.txt` file, run the sync script, record exactly which topics were covered in `uni_todo.md` (or the project's tracking file), and register in `locator.md`.
