# agent-skills

Personal custom skills for Google Antigravity (and compatible AI coding agents), synced via GitHub and installed via symlinks.

## Setup on a New Machine

```bash
git clone git@github.com:gabriel-t-ribeiro/agent-skills.git ~/Documents/GitHub/agent-skills
cd ~/Documents/GitHub/agent-skills
./install.sh
```

By default, `./install.sh` symlinks every skill in `skills/` into `~/.gemini/config/skills/` so Antigravity discovers them globally.

Optional targets:
- `./install.sh --claude` — also link into `~/.claude/skills/`
- `./install.sh --agents` — also link into `~/.agents/skills/`
- `./install.sh --all` — link into all three locations
- `./install.sh --replace` — replace existing non-symlink directories at the target
