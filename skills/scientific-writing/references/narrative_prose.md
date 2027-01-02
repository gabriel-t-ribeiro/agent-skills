# Narrative Prose: Patterns and Example

Read this when drafting or rewriting body text, in English or PT-PT. It shows what the **narrative thread** looks like: each idea creates the need for the next, with nothing announced. Learn the patterns from the papers and never copy their wording.

## Patterns worth following

**The obstacle leads to the method.** Van Zyl et al. (2004), on pump scheduling, open with the cost of pumping, which makes a better operating strategy worth finding. They then show why that strategy is hard to find. Other methods cope by simplifying the problem, which loses good solutions, so a genetic algorithm looks attractive. Its slow convergence then becomes the next problem, and the hybrid method arrives as the answer. By the time the method is named, the reader already wants it.

**The limitation leads to the next step.** In the same paper, the observation that the algorithm finds the right region quickly but the best point slowly is exactly what a local search fixes. No sentence has to say that a local search will now be described.

**The gap leads to the contribution.** He et al. (2015), on image classification, start from recent progress, name rectifiers as one reason for it, then note that rectifiers themselves have received little attention. The two contributions that follow each answer part of that gap.

The papers are not perfect models. Both list things the reader must hold in mind and both contain section roadmaps. Follow the reasoning, not those habits.

## Pattern to avoid

**Neighbouring facts that share a topic but no reason.** The opening of Charnay et al. (2013) moves from emissions to engine cycles, miniaturization, flow patterns and heat transfer models. Each statement is relevant, yet openers such as "Moreover" stand where the reasoning should be, and the reader has to work out why one follows another. Definitions from earlier work then arrive in a list before the reader knows which one the paper needs.

## How to repair a break

1. Ask what the reader now wants to know, and write that next.
2. If the next idea answers a different question, find the missing reason and write it. If there is none, move or delete the idea.
3. End a paragraph on the result, limitation or open question that the next one takes up.
4. Remove the connector. If the meaning survives, leave it out. Keep it when it marks a real contrast, cause or consequence.

At a new section the reason for it should be clear, but a bridge sentence is not required.

## PT-PT example

This is an original, invented example.

**Antes**

> O sistema apresenta as seguintes vantagens:
> - Baixo custo; instalação simples
> - Medição sem contacto
>
> Além disso, a câmara foi colocada a meio metro da peça. De seguida, analisa-se a iluminação. Os reflexos dificultam a deteção das arestas; foi usada luz difusa.

**Depois**

> A medição com uma câmara dispensa o contacto com a peça e exige apenas equipamento barato e fácil de instalar. Em troca, o resultado depende da qualidade da imagem. A meio metro de distância, a câmara abrange a peça inteira, mas capta também os reflexos da superfície metálica, que se confundem com as arestas a medir. A luz difusa atenua esses reflexos e deixa as arestas visíveis.

The list became one sentence about why the method is attractive. Its weakness then makes image quality matter, the camera position exposes the reflections, and the reflections explain the lighting. Nothing is announced, and the only connectors mark real contrasts. Links like these must come from the source material. Ask for a missing reason rather than inventing a technical claim.

## Sentence-Level Cold-Read Upgrades (Pass 2)

Passing `writecheck` (`FRE`, `FKGL`, `ASL`) only clears a mechanical floor. A sentence can be short and grammatically clean yet still force a first-time reader to pause and unpack it—or say nothing specific to the study at all. During Pass 2, rewrite sentences that exhibit any of these six friction patterns:

1. **Any-paper fluff → study-specific anchor.** Cut or ground any sentence that would still read true if you swapped in a completely different topic.
   - *Any-paper (fails the test):* "Economic crises have profound and multifaceted implications for population health. Not only do they affect physical health, but they also shape mental well-being, social cohesion, and access to care. Understanding these complex dynamics is essential for policymakers, highlighting the importance of integrated, evidence-based responses."
   - *Study-anchored contrast (passes the test):* "After the 2008 financial crisis, there were an estimated 4,884 more suicides in 2009 across 54 countries than earlier trends predicted."
   - *Critic-mode check:* Before rewriting a paragraph, audit each sentence with: *"Could this sentence appear unchanged in a paper on a different topic, and which exact words (numbers, years, units, scopes, methods, or mechanisms) tie it to this study?"*
2. **Cadence clichés → direct mechanism.** Performative contrasts (*"not only X, but also Y"*), trailing `-ing` summary clauses (*"..., highlighting/underscoring/ensuring..."*), and repeated 3–4 item lists are hard to use well and often smuggle unverified claims.
   - *Before:* "The controller not only reduces energy cost, but also stabilizes tank levels, highlighting the importance of real-time feedback."
   - *After:* "Real-time feedback lowers daily pumping energy cost by 8.4% while keeping tank levels above the 1.2 m safety floor."
3. **Noun-stack → action verb.** Abstract noun phrases hide the mechanism; a direct verb lets the reader picture what happened immediately.
   - *Before:* "Model B had a lower prompt-cache hit rate (48.4% versus 85.7%)..."
   - *After:* "Model B hit the prompt cache less often (48.4% versus 85.7%)..."
4. **Weak glue (`and`) → explicit logical link.** Joining a cause and its consequence with `and` forces the reader to infer the link; name the relation (`Because`, `whereas`, `so`).
   - *Before:* "...and matching cache rates would lower Model B's cost to about \$5016."
   - *After:* "Because Model B hit the prompt cache less often (48.4% versus 85.7%), matching Model A's cache rate would lower Model B's cost to about \$5016."
5. **Vague referent → named anchor.** Generic comparatives (*"matching cache rates"*, *"the former"*, *"this value"*) make the reader look back to check which side is meant. Name the exact entity once.
   - *Before:* "Matching cache rates lowers the cost by half."
   - *After:* "Matching Model A's cache rate lowers Model B's cost by half."
6. **Buried actor → actor and action up front.** Do not hide the subject behind an abstract framing clause.
   - *Before:* "An evaluation of the wall thickness across the three cooling regimes shows a reduction in warpage under uniform cooling."
   - *After:* "Uniform cooling reduces warpage across all three wall thicknesses."

### Combined example (why Pass 2 matters)

- **Passes `writecheck`, still stiff:** "Carbon had a lower prompt-cache hit rate (48.4% versus 85.7%), and matching cache rates would lower Carbon's cost to about \$5016."
- **After Pass 2:** "Because Carbon hit the prompt cache less often (48.4% versus 85.7%), matching Hydrogen's cache rate would lower Carbon's cost to about \$5016."

Same facts, same numbers, same formal register, and almost the same word count—yet a cold reader grasps the cause, the comparison, and the target baseline in a single pass.

## Cold-Reader Standard, Any-Paper Test & Two-Pass Workflow

- **Scope of narrative thread:** Body text of reports, papers, and dissertations, in English and PT-PT. It does not cover slides, captions, tables, vault notes, or chat.
- **Link from ideas, not announcements:** A result, limitation, or repeated idea leads on to what follows. Use a connector only for a real contrast, cause, or consequence, and never announce the next step (*"We now analyze the defocus"*). New sections only need their reason to be clear; do not force a bridge sentence.
- **Physical mechanism first:** State the physical mechanism and simulation/boundary assumptions *before* citing raw dimensions, tolerances, or metrics so the reasoning is effortless to follow.
- **Sentence length & readability targets (floor only — never game metrics):** Aim for **FRE ≥ 40** (**45–55** target), **FKGL ≤ 12.0** (**10–11.5** target), and a natural **ASL around 18–22 words** (varied rhythm mixing short topic/transition sentences with connected 20–26 word explanations; break 30+ word overloaded sentences, but never chop connected prose into tiny staccato fragments just to chase ASL). Passing `FRE`/`FKGL` is a *necessary floor*, **never** proof of comprehension: short sentences packed with undefined jargon still fail.
- **The Cold-Reader Standard (universal, every sentence & every section — harsh pass/fail):** By definition, **every reader other than the author is reading cold**—they have never seen your code, your notes, your earlier drafts, or any prior paper.
  - *Single-pass comprehension:* Every sentence across the entire document must make complete sense on a single straight-through first read, with zero backtracking and zero concepts falling out of the sky.
  - *Plain role before technical name (max 1–2 new concepts per sentence):* Ground the real-world idea or role first, then introduce at most 1–2 new technical terms per sentence. Never stack multiple unfamiliar metrics, methods, or acronyms into one sentence.
  - *Zero insider shorthand anywhere:* Never rely on internal project labels, unexplained headings, or assumed prior-paper context; every section, heading, and sentence must stand on its own.
  - *Clean openings for every section and paragraph:* Never open any section or paragraph with a cold prior-work reference, an acronym definition, or stacked framework/metric jargon before orienting the reader in plain words.
- **The Any-Paper Test (Anti-Genericity & Critic-First Audit):** Check every sentence paragraph by paragraph: *could this sentence appear unchanged in a paper on a completely different topic?* If yes, it is fluff—either anchor it with study-specific numbers, units, years, scopes, methods, mechanisms, or citations, or cut it. Audit, never "humanize": keep AI in the critic seat (diagnosing generic sentences and missing evidence before rewriting), preserve draft history (git commits), and follow target journal/institution AI-disclosure rules.
- **Bridging analogies for narrow domain terms:** When a precise technical term (e.g., *array-shape bugs*, *CLI wrapper failures*) may feel opaque to broader readers, pair it **once** with a short, hedged parenthetical analogy to a widely understood concept: *"<canonical term> (informally analogous to <familiar concept>)"*. Keep strict 1:1 nomenclature (state the canonical term first and use only that term afterward), always hedge the mapping (*informally analogous to*, *conceptually similar to*, *acting here as*), keep it to 3–8 words, and use it sparingly (at most one or two per subsection).
- **Zero "dropped-from-the-sky" specifics:** Always introduce the general concept or role *before* naming a specific tool or method. Qualify ambiguous generic nouns (*day-ahead pumping schedule*, not bare *schedule*). Never chain undefined technical variants (*"deterministic, scenario-based, economic, and event-triggered..."*) without briefly distinguishing what each adds. Define every mathematical symbol/index and cite every software tool on first mention. Define non-obvious methods and tests in one plain sentence on first mention.
- **PT-PT terminology (when Portuguese is explicitly required):** Avoid PT-BR/English calques (`rastreio` not `rastreamento`, `resolvendo` not `solucionando`, `desempenho` not `performance`, `previstas` not `preditas`, `maquinagem` not `usinagem`, `arrefecimento` not `resfriamento`, `varrimento` not `varredura`).

### Mandatory Two-Pass Editing Workflow

- **Pass 1 — Mechanical floor (`writecheck`):** Before delivering any report or article draft (works directly on `.tex`, `.typ`, `.md`, and `.pdf`), run `scholar-kit` `writecheck <target> --min-ease 40 --max-grade 12` and fix flagged `HIGH`/`MEDIUM` findings (`PROSE_SEMICOLON`, `PROSE_DASH`, `CADENCE_FAKE_CONTRAST`, `CADENCE_TRAILING_PARTICIPLE`, `REPEATED_ACRONYM_DEF`, `MID_SENTENCE_CAPITAL`, `COLD_OPEN_JARGON`, `PREMATURE_RESULT`, `LONG_SENTENCE`). Treat Pass 1 strictly as a **proxy floor**, never proof that a first-time reader can follow the text easily.
- **Pass 2 — Mandatory Cold-Reader & Any-Paper Rewrite Pass:** Even when Pass 1 is completely green, read every paragraph straight through as a first-time cold reader and tighten sentences that match the six friction patterns above (1. *Any-paper fluff*, 2. *Cadence clichés*, 3. *Noun-stack → action verb*, 4. *Weak glue (`and`) → explicit logical link*, 5. *Vague referent → named anchor*, 6. *Buried actor → actor and action up front*).
- **Review forcing function:** Never stop a review at *"writecheck passed."* Always surface the highest-impact Pass-2 comprehension upgrades as surgical inline diffs (`~~old~~ **new**`) on sentences that already passed `writecheck`, or state explicitly that every paragraph was checked and no friction remains.
