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

Passing `writecheck` (`FRE`, `FKGL`, `ASL`) only clears a mechanical floor. A sentence can be short and grammatically clean yet still force a first-time reader to pause and unpack it. During Pass 2, rewrite sentences that exhibit any of these four friction patterns:

1. **Noun-stack → action verb.** Abstract noun phrases hide the mechanism; a direct verb lets the reader picture what happened immediately.
   - *Before:* "Model B had a lower prompt-cache hit rate (48.4% versus 85.7%)..."
   - *After:* "Model B hit the prompt cache less often (48.4% versus 85.7%)..."
2. **Weak glue (`and`) → explicit logical link.** Joining a cause and its consequence with `and` forces the reader to infer the link; name the relation (`Because`, `whereas`, `so`).
   - *Before:* "...and matching cache rates would lower Model B's cost to about \$5016."
   - *After:* "Because Model B hit the prompt cache less often (48.4% versus 85.7%), matching Model A's cache rate would lower Model B's cost to about \$5016."
3. **Vague referent → named anchor.** Generic comparatives (*"matching cache rates"*, *"the former"*, *"this value"*) make the reader look back to check which side is meant. Name the exact entity once.
   - *Before:* "Matching cache rates lowers the cost by half."
   - *After:* "Matching Model A's cache rate lowers Model B's cost by half."
4. **Buried actor → actor and action up front.** Do not hide the subject behind an abstract framing clause.
   - *Before:* "An evaluation of the wall thickness across the three cooling regimes shows a reduction in warpage under uniform cooling."
   - *After:* "Uniform cooling reduces warpage across all three wall thicknesses."

### Combined example (why Pass 2 matters)

- **Passes `writecheck`, still stiff:** "Carbon had a lower prompt-cache hit rate (48.4% versus 85.7%), and matching cache rates would lower Carbon's cost to about \$5016."
- **After Pass 2:** "Because Carbon hit the prompt cache less often (48.4% versus 85.7%), matching Hydrogen's cache rate would lower Carbon's cost to about \$5016."

Same facts, same numbers, same formal register, and almost the same word count—yet a cold reader grasps the cause, the comparison, and the target baseline in a single pass.
