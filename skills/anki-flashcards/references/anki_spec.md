# Anki Flashcard Formatting & Synax Contract

## 1. Single Semicolon Rule

Anki Basic notes contain two fields: **Front** and **Back**.
A line in the `.txt` import file MUST be:
```text
Front Question;Back Answer
```

- **Never** include a second semicolon on the same line.
- If an explanation needs separators, use:
  - Commas: `,`
  - Em-dashes: `—`
  - Colons: `:`
  - Hyphens: `-`

## 2. Line Breaks in Answers

Anki supports HTML tags in imported text fields. For step-by-step procedures or lists:
```text
Qual é o procedimento de calibração?;1. Zerar comparador<br>2. Ajustar pré-carga<br>3. Registar desvio
```

## 3. MathJax Delimiters

- Inline equations: `\( ... \)` (e.g. `\( \sigma = \frac{F}{A} \)`)
- Block equations: `\[ ... \]`
- Avoid `$` or `$$` delimiters because Anki's native MathJax parser strictly binds to `\( ... \)` and `\[ ... \]`.

## 4. AnkiConnect API Specs

- Endpoint: `http://127.0.0.1:8765`
- Add-on ID: `2055492159`
- Action used for bulk additions: `addNotes`
