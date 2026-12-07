---
name: audio-transcription
description: High-fidelity audio transcription pipeline using MLX-Whisper (local Apple Silicon GPU acceleration) or Gemini API. Handles m4a, mp3, and wav files, automatic course vocabulary injection (PT-PT), timestamp generation ([MM:SS]), and automatic Obsidian vault markdown note linking. Use when the user requests audio transcription, processing lecture recordings, or extracting speech from audio/video files.
---

# Audio Transcription Skill: Local MLX-Whisper & Gemini Pipelines

This skill automates the transcription of recorded audio lectures and speech files with high precision, specialized academic terminology injection, and automated bidirectional linking into study notes.

---

## 1. Activation Scenarios

Trigger this skill when:
- The user asks to transcribe one or more audio files (e.g. *"transcreve a aula 40 de PPFM"*, *"processa os áudios pendentes"*, *"extrai o texto do áudio X"*).
- A new audio file (`.m4a`, `.mp3`, `.wav`) has been added to `<disciplina>_mp/` and needs a companion transcription note in `<disciplina>_transcriptions/`.
- The user asks to inspect or run audio transcription across courses.

---

## 2. Directory Layout & Invariants

All recordings and generated transcripts adhere to the vault structure:
```text
<PASTA_DISCIPLINA>/
├── <disciplina>_mp/             # Source audio files (e.g. w39_ppfm_a1.m4a)
└── <disciplina>_transcriptions/ # Transcriptions (e.g. w39_ppfm_a1_transcription.md)
```

### File Naming Convention:
- Audio: `w<semana>_<disc>_a<número>.<ext>`
- Transcript: `w<semana>_<disc>_a<número>_transcription.md`

---

## 3. Execution Pipeline

When invoked to transcribe:

1. **Locate Target Audio:**
   - Check `<disciplina>_mp/` or user-specified path.
2. **Execute Local Runner (`scripts/transcribe.py`):**
   - The skill provides a high-performance local script wrapping `mlx_whisper` with `whisper-large-v3-mlx` on Apple Silicon GPU.
   - Syntax:
     ```bash
     python3 .agents/skills/audio-transcription/scripts/transcribe.py --file "<path_to_audio>" --discipline <ppfm|ma|savi|dpe|adpe|sem>
     ```
   - Automatically injects specialized academic technical terms (PT-PT) to suppress hallucinations.
3. **Format Transcription Output:**
   - Output must contain timestamps `[MM:SS]` (or `[HH:MM:SS]`) at every topic transition.
   - Preserves exact colloquialisms or English phrases used by professors.
   - Marks inaudible segments with `[inaudível]`.
   - Includes standard YAML frontmatter:
     ```yaml
     ---
     disciplina: <DISCIPLINA>
     tipo: transcricao
     origem: ai_made
     semana: W<semana>
     tags:
       - <disciplina_minuscula>
       - transcricao
     ---
     ```
4. **Update Companion Note & Indexes:**
   - Ensure an embed/wikilink `![[<audio_filename>]]` is placed in the corresponding weekly classroom note `w<semana> ... .md`.
   - Register the transcript file in `locator.md`.
