#!/usr/bin/env python3
"""Validate data/providers.json schema and link health.

Run:
  python scripts/validate.py            # schema only
  python scripts/validate.py --links    # schema + HEAD-check URLs (slower)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "providers.json"

REQUIRED_TOP = {"id", "name", "homepage", "free_tier"}
VALID_TIER_TYPES = {"free_forever", "free_credits", "trial", "discontinued"}


def validate_schema(data):
    errors = []
    seen_ids = set()

    if not isinstance(data, list):
        return ["root must be a list"]

    for i, p in enumerate(data):
        prefix = f"[{i}] {p.get('id', '?')}"
        # required keys
        missing = REQUIRED_TOP - p.keys()
        if missing:
            errors.append(f"{prefix}: missing keys {missing}")
            continue
        # unique id
        if p["id"] in seen_ids:
            errors.append(f"{prefix}: duplicate id")
        seen_ids.add(p["id"])
        # free_tier
        ft = p["free_tier"]
        if ft.get("type") not in VALID_TIER_TYPES:
            errors.append(f"{prefix}: invalid free_tier.type {ft.get('type')!r}")
        # discontinued: skip rest
        if ft["type"] == "discontinued":
            continue
        # models
        for j, m in enumerate(p.get("models") or []):
            if "id" not in m:
                errors.append(f"{prefix}.models[{j}]: missing id")
            if "context" in m and m["context"] is not None and not isinstance(m["context"], int):
                errors.append(f"{prefix}.models[{j}]: context must be int or null")
        # rate_limits
        rl = p.get("rate_limits") or {}
        for k in ("rpm", "rpd", "tpm", "tpd"):
            v = rl.get(k)
            if v is not None and not isinstance(v, int):
                errors.append(f"{prefix}.rate_limits.{k}: must be int or null")
        # signup_steps
        steps = p.get("signup_steps") or []
        if not isinstance(steps, list):
            errors.append(f"{prefix}.signup_steps: must be list")

    return errors


def validate_links(data):
    """HEAD-check homepage and signup_url. Optional, slow."""
    import urllib.request
    errors = []
    for p in data:
        for key in ("homepage", "signup_url"):
            url = p.get(key)
            if not url:
                continue
            try:
                req = urllib.request.Request(url, method="HEAD",
                                             headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=10) as r:
                    if r.status >= 400:
                        errors.append(f"{p['id']}.{key}: HTTP {r.status}")
            except Exception as e:
                errors.append(f"{p['id']}.{key}: {type(e).__name__}: {str(e)[:80]}")
    return errors


def main():
    if not DATA.exists():
        print(f"ERROR: {DATA} not found", file=sys.stderr)
        sys.exit(1)

    data = json.loads(DATA.read_text())
    errors = validate_schema(data)

    if "--links" in sys.argv:
        print("Checking links (HEAD requests)...")
        errors.extend(validate_links(data))

    if errors:
        print(f"\n{len(errors)} validation error(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print(f"OK: {len(data)} providers, schema valid.")


if __name__ == "__main__":
    main()
