# Abstract

An abstract is a **quick read**: in under a minute, someone outside the project learns what problem was solved, what was found, and whether to open the paper. It sells the finding. The methodology sells itself later.

## Before drafting

Write the main finding in one plain line, as if answering *"so what did you find?"*. Build the abstract around that line. If two findings compete, keep the one that answers the research question.

## Shape

Aim for **120 to 180 words in 5 to 8 sentences**. A word limit or structured format set by the venue wins.

| Move | Sentences | Reader's question |
| :--- | :---: | :--- |
| Problem | 1 to 2 | Why should I care? |
| Gap or question | 1 | What was not known? |
| Approach | 1, at most 2 | What did you do, in general terms? |
| Main finding | 1 to 2 | What did you learn? |
| Takeaway, with its limit | 1 | What should I now think or do? |

The finding and takeaway together get at least as much space as the approach.

## What earns a place

- **Scope & generality:** Match the abstract strictly to *this deliverable's* scope (e.g., a standalone state-of-the-art report summarizes the review and gap, not the dissertation's full methodology). Avoid single-case-study percentages or internal tool/group names unless the paper *is* that case study.
- **Method:** keep only what the reader needs to understand or trust the finding, usually what was compared and on what. Hardware, software, settings, repetitions, metric definitions, and statistical tests belong in Methodology.
- **Numbers:** zero to two, both carrying the main finding. Prefer a plain ratio (*"a third of the cost"*) to a pair of raw values. Counts of models, tasks, or cases are fine as words.
- **Names:** write the general idea (*"the smaller model"*) unless the name is the contribution. Leave symbols, configuration labels, and equations to the body.
- **Secondary findings:** one at most, and only if it changes the takeaway. The others go to Results.
- **Future work and citations** stay out.

When the contribution *is* a number (a new record, a measured constant), lead with that number and keep the rest of the rule.

## Check

Go sentence by sentence, and finish when all five hold:

1. **Cut test:** delete the sentence. If a reader would still make the same decision about opening the paper, leave it deleted.
2. **Question and answer match:** the finding answers the question the abstract asked, comparing the same things under the same conditions. Check the results table for a comparison that weakens the headline, and say so.
3. **Strength:** every verb fits the evidence. A non-significant difference is *"we found no clear difference"*, and a small sample *"suggests"*.
4. **Stand-alone:** it reads clearly without the paper, with every acronym defined or avoided.
5. **No twin:** a plain-language summary that now says the same thing is redundant. Suggest dropping it unless the venue asks for one.

In chat, give the word and number counts before and after, and list what was cut with the section that already holds it. Flag anything the body does not yet say.

## What published abstracts do

Measured over 60 engineering abstracts. Older ones are the better model, since recent ones have grown.

| Published | Papers | Median words | Median sentences | Median numbers |
| :--- | :---: | :---: | :---: | :---: |
| 2004 to 2022 | 21 | 153 | 6 | 1 |
| 2023 to 2024 | 17 | 189 | 8 | 0 |
| 2025 to 2026 | 22 | 187 | 7.5 | 2 |

**Van Zyl et al. (2004)** is the one to imitate: 123 words, 6 sentences, no numbers. A good method gets slow near the answer, so the authors add a local search, and the pair finds good solutions faster. The reader remembers the idea.

## Example

Original and invented.

**Before**

> Leaks waste water in distribution networks. We installed 14 MEMS microphones (48 kHz, 24 bit) at 25 m spacing along a 350 m ductile iron test pipe and recorded $n = 120$ leak events at three pressures (2, 4 and 6 bar). Spectrograms (1024 point FFT, Hann window) were classified with a four-layer CNN trained for 200 epochs. The CNN reached $F_1 = 0.94$ at 6 bar, 0.91 at 4 bar, and 0.62 at 2 bar, against 0.93, 0.89, and 0.60 for hydrophones at €1,850 each versus €42. These results confirm that microphones can replace hydrophones.

**After**

> Leaks waste much of the water that cities pump, and the underwater sensors that find them are too expensive to install widely. We ask whether cheap microphones on the outside of a pipe can do the same job. On a test pipe with controlled leaks, microphones detected leaks about as well as underwater sensors at a small fraction of their price. Neither sensor was reliable at low pressure, where leaks are quieter. The results suggest that cheap microphones could make leak detection affordable across whole networks, provided the pressure is high enough.

The setup moved to Methodology, the scores moved to Results, and *"confirm"* became *"suggest"*. The low-pressure weakness stayed because it limits the takeaway.
