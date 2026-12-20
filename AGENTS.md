# AGENTS.md

Instructions for AI coding agents working in this repository.

## What this repo is

This is the **public Chaos Labs website**, served from GitHub Pages at
https://chaos-labs-se.github.io. It is plain HTML and CSS with a small amount
of vanilla JavaScript — there is no build step, no framework and no
third-party requests. GitHub Pages serves the files on `main` exactly as they
are.

**This repository is public.** Everything committed here is visible to anyone
on the internet.

## Layout

| Path | Purpose |
| --- | --- |
| `index.html` | Main page: content and page structure |
| `404.html` | Not-found page |
| `assets/site.css` | Visual design and responsive layouts |
| `assets/` | Logo, favicon and locally served fonts (SIL OFL 1.1) |
| `scripts/check_site.py` | Static check of HTML, local resources and internal links |
| `.github/workflows/site-check.yml` | Runs `scripts/check_site.py` on pull requests |

## Rules

- **Branch + PR workflow.** Never commit directly to `main`. Create a branch,
  commit there, push and open a pull request. The site check workflow runs
  automatically on pull requests.
- **Run the site check before opening a PR:**

  ```bash
  python scripts/check_site.py
  ```

- **Never publish private material.** Other repositories in the
  `chaos-labs-se` organization (e.g. `chaos-knowledgebase`, `ai-workstation`,
  `chaos-platform`, `chaos-meta`) are private. Do not copy or summarize their
  content into this public repo.
- **No secrets anywhere.** Never commit credentials, tokens, API keys or
  personal data.
- **Keep the copy honest.** Describe work that exists or clearly label it as
  an exploration. Do not invent projects, customers or product claims.
- **Keep it dependency-free.** No build step, no external requests, no
  third-party fonts or scripts. Fonts are served locally from `assets/fonts/`.
- **Preserve accessibility.** Keep the `lang` attribute, skip link, ARIA
  labels, focus styles and the light/dark theme support intact.
- **All content in English.** User-facing text, comments and commit messages
  are written in English.
