# Liber 777 + DK Social Content & Knowledge Graph Engine

A structured, graph-linked, full-text-searchable knowledge repository built for **AI Social Media Agents** to plan content strategies, retrieve verified esoteric/mythological/religious facts, and pair them with visual assets.

## Repository Structure
- `graph/liber_777_graph.json` — Full Liber 777 v3.0 Knowledge Graph (36 Key Scales, Tree connections, correspondences, myth stories, Shem angels).
- `knowledge/liber_777_keys/` — 36 Markdown files (`key_0.md` ... `key_32bis.md`) with YAML frontmatter and linked DK image paths.
- `knowledge/dk_mythology_chapters.jsonl` — 436 structured chapters from *The Mythology Book (DK)* with linked Key Scales & image paths.
- `knowledge/dk_religions_pages.jsonl` — 330 extracted pages from *The Religions Book (DK)*.
- `assets/dk_mythology/` & `assets/dk_mythology_manifest.json` — 431 extracted images with dimensions, captions, and linked Key Scales (intended as initial visual placeholders/references).
- `assets/dk_religions/` & `assets/dk_religions_manifest.json` — 16 extracted page plates from *The Religions Book (DK)*.
- `index/knowledge.db` — Pre-built SQLite FTS5 full-text search index across all sources.
- `scripts/agent_search.py` — Zero-dependency Python CLI for AI agents to query text, Key Scales, and images as JSON.
- `strategy/content_pillars.yaml` — 6-pillar editorial & social content framework.
- `AGENT_PLAYBOOK.md` — Step-by-step instructions for an AI Agent to plan and draft posts from this repo.

## Quick Start for AI Agents
```bash
python3 scripts/agent_search.py --query "Horus" --with-images --limit 5
python3 scripts/agent_search.py --key 5 --with-images
```

## Push to GitHub
```bash
git remote add origin https://github.com/<YOUR_USER>/liber777-social-content-engine.git
git branch -M main
git push -u origin main
```
