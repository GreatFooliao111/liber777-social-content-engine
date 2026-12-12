#!/usr/bin/env python3
import argparse, json, os, sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "index/knowledge.db")
IMG_MANIFEST_PATH = os.path.join(ROOT, "assets/dk_mythology_manifest.json")

def main():
    p = argparse.ArgumentParser(description="Search Liber 777 + DK Knowledge Base for AI Social Agents")
    p.add_argument("--query", "-q", help="Full-text search query (e.g. Horus, Kabbalah, Mars)")
    p.add_argument("--key", "-k", help="Filter by Key Scale ID (e.g. 5, 4, 6, 27)")
    p.add_argument("--with-images", action="store_true", help="Include matching DK image metadata")
    p.add_argument("--limit", type=int, default=5, help="Max results")
    args = p.parse_args()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    results = []

    if args.query:
        rows = cur.execute(
            "SELECT source_type, doc_id, title, substr(body, 1, 500), key_scales, image_paths "
            "FROM docs WHERE docs MATCH ? LIMIT ?",
            (args.query, args.limit),
        ).fetchall()
        for r in rows:
            results.append({
                "source_type": r[0], "doc_id": r[1], "title": r[2],
                "excerpt": r[3], "key_scales": r[4].split(",") if r[4] else [],
                "image_paths": r[5].split(",") if r[5] else [],
            })
    elif args.key:
        rows = cur.execute(
            "SELECT source_type, doc_id, title, substr(body, 1, 600), key_scales, image_paths "
            "FROM docs WHERE doc_id = ? OR key_scales LIKE ? LIMIT ?",
            (args.key, f"%{args.key}%", args.limit),
        ).fetchall()
        for r in rows:
            results.append({
                "source_type": r[0], "doc_id": r[1], "title": r[2],
                "excerpt": r[3], "key_scales": r[4].split(",") if r[4] else [],
                "image_paths": r[5].split(",") if r[5] else [],
            })

    out = {"query": args.query, "key": args.key, "count": len(results), "results": results}

    if args.with_images and os.path.exists(IMG_MANIFEST_PATH):
        with open(IMG_MANIFEST_PATH, encoding="utf-8") as mf:
            manifest = json.load(mf)
        matched_imgs = []
        for fn, meta in manifest.items():
            if args.key and args.key in meta.get("linked_key_scales", []):
                matched_imgs.append(meta)
            elif args.query and args.query.lower() in (meta.get("caption_context", "") + " " + " ".join(meta.get("chapter_titles", []))).lower():
                matched_imgs.append(meta)
        out["matched_images"] = matched_imgs[:args.limit * 2]

    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
