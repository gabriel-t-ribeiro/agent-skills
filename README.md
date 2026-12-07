# agent-skills

Custom skills for Google Antigravity (and compatible AI coding agents), synced via GitHub and installed via per-skill symlinks.

## Setup on a New Machine

```bash
git clone git@github.com:gabriel-t-ribeiro/agent-skills.git ~/Documents/GitHub/agent-skills
cd ~/Documents/GitHub/agent-skills
./install.sh
```

By default, `./install.sh` symlinks every skill in `skills/` into `~/.gemini/config/skills/` so Antigravity discovers them globally.

## Working with Colleagues' Skills

Because `~/.gemini/config/skills/` uses individual per-skill symlinks, you can mix your own skills with colleagues' repositories without conflicts:

```bash
# 1. Clone a colleague's skill repo anywhere (e.g. ~/Documents/GitHub/)
git clone <colleague-repo-url> ~/Documents/GitHub/colleague-skills

# 2. Link a whole repo of skills (or a single skill folder) into Antigravity
./install.sh --link ~/Documents/GitHub/colleague-skills
```

To update a colleague's skills later, just `git pull` inside their repo — the symlinks stay live.

## Script Options

- `./install.sh --status` — list all installed skills and their symlink sources
- `./install.sh --prune` — remove broken symlinks after deleting or renaming a skill
- `./install.sh --link <path>` — symlink an external skill or skill repo into your targets
- `./install.sh --claude` — also link into `~/.claude/skills/`
- `./install.sh --agents` — also link into `~/.agents/skills/`
- `./install.sh --all` — link into Antigravity, Claude, and `~/.agents/skills/`
- `./install.sh --replace` — replace existing non-symlink directories at the target
