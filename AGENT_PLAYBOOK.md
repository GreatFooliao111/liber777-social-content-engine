# AI Agent Content Strategy & Publishing Playbook

## 1. Objective
Use this repository as a grounded, zero-hallucination knowledge base to design weekly/monthly social media calendars (Instagram Carousels, Reels, X Threads, LinkedIn) and generate ready-to-publish post packages (copy + visual asset path + citation).

## 2. Retrieval Workflow (Always Run Before Drafting)
1. **Select a Content Pillar** from `strategy/content_pillars.yaml` (e.g., `State_Shift`, `Balance_Tikkun`, `Cross_Cultural_Myth`).
2. **Query a Key Scale** (`--key 5`) to get its exact Hebrew name, Tree position, opposing/balancing Key Scale, 4-World colors, sensory anchors (stone, perfume, plant), and deities.
3. **Query Myth & Religion Context** (`--query "<Deity or Concept>" --with-images`) via `scripts/agent_search.py` to pull exact DK Mythology / DK Religions passages and matching image paths.
4. **Verify Image Suitability**: Inspect `assets/dk_mythology_manifest.json` for `width`, `height`, and `caption_context` before selecting an image. Note: DK images are visual placeholders/references—replace with custom brand art before commercial campaigns if required by your licensing policy.

## 3. Graph Rule for Every Post
Never present a Sephirah/Key Scale in isolation if it sits on the Left or Right Pillar:
- Always pair **Strength/Severity (Key 5 Geburah)** with **Mercy/Expansion (Key 4 Chesed)** and their synthesis **Harmony (Key 6 Tiphareth)** — following the Tree's `OPPOSES` and `BALANCED_BY` edges.
