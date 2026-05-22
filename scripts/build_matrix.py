#!/usr/bin/env python3
"""Generate docs/model-matrix.md — cross-provider model coverage table."""
import json
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "providers.json"
OUT = ROOT / "docs" / "model-matrix.md"


def normalize(model_id: str) -> str:
    """Strip vendor prefixes and version markers to get the model family + size."""
    m = model_id.lower()
    # Drop vendor prefixes like "meta-llama/", "openai/", "google/"
    if "/" in m:
        m = m.split("/", 1)[1]
    # Strip suffixes like ":free", "-instruct", "-it", "-chat"
    m = re.sub(r":(free|nitro|beta)$", "", m)
    return m


def family_key(model: dict, model_id: str) -> str:
    """Group similar models across providers under a single key."""
    fam = (model.get("family") or "").lower()
    norm = normalize(model_id)

    # Heuristic groupings by family + extracted size/version
    if "llama" in fam or "llama" in norm:
        # Try to detect llama variant: 3.1-8b, 3.3-70b, 4-scout, 4-maverick
        size_match = re.search(r"(\d+\.?\d*)[-_]?(\d+b|scout|maverick)", norm)
        if size_match:
            return f"llama-{size_match.group(1)}-{size_match.group(2)}"
        return "llama-other"
    if "qwen" in fam or "qwen" in norm:
        size_match = re.search(r"(qwen[\d.]+)[-_]?(\w+)?", norm)
        if size_match:
            return size_match.group(0).replace("_", "-")[:25]
        return "qwen-other"
    if "deepseek" in fam or "deepseek" in norm:
        if "v3" in norm or "v3.1" in norm or "v3.2" in norm:
            return "deepseek-v3"
        if "r1" in norm:
            return "deepseek-r1"
        return "deepseek-other"
    if "gemini" in fam or "gemini" in norm:
        if "2.5-pro" in norm or "2-5-pro" in norm:
            return "gemini-2.5-pro"
        if "2.5-flash" in norm or "2-5-flash" in norm:
            return "gemini-2.5-flash"
        if "2.0" in norm or "2-0" in norm:
            return "gemini-2.0"
        return "gemini-other"
    if "mistral" in fam or "mistral" in norm or "mixtral" in norm:
        if "large" in norm:
            return "mistral-large"
        if "small" in norm:
            return "mistral-small"
        if "medium" in norm:
            return "mistral-medium"
        if "ministral" in norm:
            return "ministral"
        return "mistral-other"
    if "gpt-oss" in fam or "gpt-oss" in norm:
        if "120b" in norm:
            return "gpt-oss-120b"
        if "20b" in norm:
            return "gpt-oss-20b"
        return "gpt-oss-other"
    if "claude" in norm:
        return "claude"
    if "grok" in norm:
        return "grok"
    if "command" in norm:
        return "command"
    if "phi" in norm:
        return "phi"
    if "whisper" in norm:
        return "whisper"
    if "embed" in norm:
        return "embed"
    if "glm" in norm:
        return "glm"
    return fam or "other"


def family_label(key: str) -> str:
    """Human-readable label for a family key."""
    return key.replace("-", " ").title()


def main():
    data = json.loads(DATA.read_text())
    active = [p for p in data if p["free_tier"]["type"] != "discontinued"]

    # Build family -> [(provider, model_id, context)]
    fam_map = defaultdict(list)
    for p in active:
        for m in p.get("models") or []:
            key = family_key(m, m["id"])
            fam_map[key].append((p["name"], m["id"], m.get("context")))

    # Sort families: most-covered first
    fams_sorted = sorted(fam_map.items(), key=lambda kv: (-len(kv[1]), kv[0]))

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out = []
    out.append("# Model Coverage Matrix")
    out.append("")
    out.append(f"_Cross-provider lookup: which model is available where, sorted by coverage. Auto-generated from `data/providers.json` on {today}._")
    out.append("")
    out.append("[← Back to README](../README.md) · [Bahasa Indonesia](../README.id.md)")
    out.append("")
    out.append("## Overview")
    out.append("")
    out.append(f"- **{len(fam_map)}** model families across **{len(active)}** providers")
    out.append(f"- **{sum(len(v) for v in fam_map.values())}** total free model entries")
    out.append("")
    out.append("## By Coverage")
    out.append("")
    out.append("Models grouped by family, sorted by number of providers offering them.")
    out.append("")

    for key, entries in fams_sorted:
        if len(entries) < 1:
            continue
        out.append(f"### {family_label(key)}")
        out.append("")
        out.append(f"_{len(entries)} provider{'s' if len(entries) > 1 else ''}_")
        out.append("")
        for provider, model_id, ctx in sorted(entries):
            ctx_str = f"{ctx // 1000}k" if ctx and ctx >= 1000 else (str(ctx) if ctx else "—")
            out.append(f"- **{provider}**: `{model_id}` ({ctx_str} ctx)")
        out.append("")

    out.append("---")
    out.append("")
    out.append("_Generated by `scripts/build_matrix.py`._")
    out.append("")

    OUT.write_text("\n".join(out))
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(fam_map)} families, {sum(len(v) for v in fam_map.values())} entries)")


if __name__ == "__main__":
    main()
