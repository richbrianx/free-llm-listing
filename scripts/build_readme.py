#!/usr/bin/env python3
"""Generate README.md (EN) and README.id.md from data/providers.json."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "providers.json"

I18N = {
    "en": {
        "title": "Free LLM API Providers",
        "subtitle": "A curated, auto-updated directory of LLM API providers offering free tier access. Single source of truth: [`data/providers.json`](data/providers.json).",
        "toc": "Table of Contents",
        "overview": "Overview",
        "tier_free_forever": "Free Forever",
        "tier_free_credits": "Free Credits",
        "tier_trial": "Trial",
        "tier_discontinued": "Discontinued",
        "summary_line": "**{n_active}** active providers · **{n_models}** free models · last updated **{date}** UTC",
        "providers_section": "Providers",
        "models_count": "models",
        "rate_limits": "Rate Limits",
        "models": "Models",
        "signup": "How to Sign Up",
        "caveats": "Caveats",
        "no_card": "No card required",
        "card_required": "Card required",
        "kyc_required": "KYC required",
        "credits": "Free credits",
        "expires": "Expires",
        "days": "days",
        "homepage": "Homepage",
        "openai_compat": "OpenAI-compatible",
        "geo_blocked": "Geo-blocked",
        "context": "context",
        "model_matrix_link": "→ See [Model Coverage Matrix](docs/model-matrix.md) for cross-provider model lookup.",
        "footer": "Auto-generated from `data/providers.json`. Contributions welcome — edit the JSON, the READMEs regenerate via CI.",
        "discontinued_section": "Discontinued / No Longer Free",
        "discontinued_note": "These providers previously offered free tier but have since changed pricing or shut down.",
    },
    "id": {
        "title": "Daftar API LLM Gratis",
        "subtitle": "Direktori penyedia API LLM yang menawarkan akses tier gratis, kurasi dan auto-update. Sumber data: [`data/providers.json`](data/providers.json).",
        "toc": "Daftar Isi",
        "overview": "Ringkasan",
        "tier_free_forever": "Gratis Selamanya",
        "tier_free_credits": "Kredit Gratis",
        "tier_trial": "Trial",
        "tier_discontinued": "Sudah Tidak Tersedia",
        "summary_line": "**{n_active}** provider aktif · **{n_models}** model gratis · update terakhir **{date}** UTC",
        "providers_section": "Daftar Penyedia",
        "models_count": "model",
        "rate_limits": "Batas Rate",
        "models": "Model",
        "signup": "Cara Daftar",
        "caveats": "Catatan Penting",
        "no_card": "Tidak butuh kartu",
        "card_required": "Butuh kartu kredit",
        "kyc_required": "Butuh KYC",
        "credits": "Kredit gratis",
        "expires": "Kadaluarsa",
        "days": "hari",
        "homepage": "Beranda",
        "openai_compat": "Kompatibel OpenAI",
        "geo_blocked": "Diblokir di",
        "context": "konteks",
        "model_matrix_link": "→ Lihat [Matrix Cakupan Model](docs/model-matrix.md) untuk pencarian model lintas provider.",
        "footer": "Dihasilkan otomatis dari `data/providers.json`. Kontribusi diterima — edit JSON, README regenerate via CI.",
        "discontinued_section": "Sudah Tidak Gratis",
        "discontinued_note": "Penyedia berikut sebelumnya menawarkan tier gratis tetapi sudah berubah harga atau ditutup.",
    },
}


def slugify(s: str) -> str:
    """GitHub-flavored slug: lowercase, drop punctuation, spaces to hyphens."""
    import re
    s = s.lower()
    # Drop everything except alnum, space, hyphen
    s = re.sub(r"[^\w\s-]", "", s)
    # Collapse whitespace to single hyphen
    s = re.sub(r"\s+", "-", s.strip())
    # Collapse multiple hyphens
    s = re.sub(r"-+", "-", s)
    return s


def fmt_number(n):
    if n is None:
        return "—"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.0f}k"
    return str(n)


def fmt_context(ctx):
    if ctx is None:
        return "—"
    if ctx >= 1000:
        return f"{ctx // 1000}k"
    return str(ctx)


def render_provider(p: dict, t: dict, lang: str) -> str:
    lines = []
    name = p["name"]
    lines.append(f"### {name}")
    lines.append("")
    if p.get("tagline"):
        lines.append(f"_{p['tagline']}_")
        lines.append("")

    # Badges line
    badges = []
    tier_label = {
        "free_forever": t["tier_free_forever"],
        "free_credits": t["tier_free_credits"],
        "trial": t["tier_trial"],
    }.get(p["free_tier"]["type"], p["free_tier"]["type"])
    badges.append(f"**{tier_label}**")
    if not p["free_tier"].get("requires_card"):
        badges.append(t["no_card"])
    else:
        badges.append(t["card_required"])
    if p["free_tier"].get("requires_kyc"):
        badges.append(t["kyc_required"])
    if p["free_tier"].get("credits_usd"):
        badges.append(f"{t['credits']}: ${p['free_tier']['credits_usd']}")
    if p["free_tier"].get("expires_days"):
        badges.append(f"{t['expires']}: {p['free_tier']['expires_days']} {t['days']}")
    if p.get("openai_compatible"):
        badges.append(t["openai_compat"])
    lines.append(" · ".join(badges))
    lines.append("")

    # Links
    link_parts = []
    if p.get("homepage"):
        link_parts.append(f"[{t['homepage']}]({p['homepage']})")
    if p.get("signup_url"):
        link_parts.append(f"[Signup]({p['signup_url']})")
    if link_parts:
        lines.append(" · ".join(link_parts))
        lines.append("")

    # Rate limits
    rl = p.get("rate_limits") or {}
    if any(rl.get(k) for k in ("rpm", "rpd", "tpm", "tpd")) or rl.get("notes"):
        lines.append(f"**{t['rate_limits']}**")
        rl_bits = []
        if rl.get("rpm"):
            rl_bits.append(f"RPM: {fmt_number(rl['rpm'])}")
        if rl.get("rpd"):
            rl_bits.append(f"RPD: {fmt_number(rl['rpd'])}")
        if rl.get("tpm"):
            rl_bits.append(f"TPM: {fmt_number(rl['tpm'])}")
        if rl.get("tpd"):
            rl_bits.append(f"TPD: {fmt_number(rl['tpd'])}")
        if rl_bits:
            lines.append("- " + " · ".join(rl_bits))
        if rl.get("notes"):
            lines.append(f"- {rl['notes']}")
        lines.append("")

    # Models
    models = p.get("models") or []
    if models:
        lines.append(f"**{t['models']}** ({len(models)})")
        for m in models[:20]:
            ctx = fmt_context(m.get("context"))
            note = f" — _{m['notes']}_" if m.get("notes") else ""
            lines.append(f"- `{m['id']}` ({ctx} {t['context']}){note}")
        if len(models) > 20:
            lines.append(f"- _...and {len(models) - 20} more_")
        lines.append("")

    # Signup steps
    steps = p.get("signup_steps") or []
    if steps:
        lines.append(f"**{t['signup']}**")
        for i, step in enumerate(steps, 1):
            lines.append(f"{i}. {step}")
        lines.append("")

    # Caveats
    caveats = p.get("caveats") or []
    if caveats:
        lines.append(f"**{t['caveats']}**")
        for c in caveats:
            lines.append(f"- {c}")
        lines.append("")

    # Geo-block
    geo = p.get("geo_blocked_countries") or []
    if geo:
        lines.append(f"**{t['geo_blocked']}**: {', '.join(geo)}")
        lines.append("")

    return "\n".join(lines)


def build(lang: str) -> str:
    t = I18N[lang]
    data = json.loads(DATA.read_text())
    active = [p for p in data if p["free_tier"]["type"] != "discontinued"]
    discontinued = [p for p in data if p["free_tier"]["type"] == "discontinued"]
    n_models = sum(len(p.get("models") or []) for p in active)

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    out = []
    out.append(f"# {t['title']}")
    out.append("")
    out.append(t["subtitle"])
    out.append("")
    out.append(t["summary_line"].format(n_active=len(active), n_models=n_models, date=today))
    out.append("")
    out.append(t["model_matrix_link"])
    out.append("")

    # Group by tier
    by_tier = {"free_forever": [], "free_credits": [], "trial": []}
    for p in active:
        tier = p["free_tier"]["type"]
        if tier in by_tier:
            by_tier[tier].append(p)

    # TOC
    out.append(f"## {t['toc']}")
    out.append("")
    for tier in ("free_forever", "free_credits", "trial"):
        if not by_tier[tier]:
            continue
        label = t[f"tier_{tier}"]
        out.append(f"- [{label}](#{slugify(label)})")
        for p in sorted(by_tier[tier], key=lambda x: x["name"].lower()):
            out.append(f"  - [{p['name']}](#{slugify(p['name'])})")
    if discontinued:
        out.append(f"- [{t['discontinued_section']}](#{slugify(t['discontinued_section'])})")
    out.append("")

    # Render each tier
    for tier in ("free_forever", "free_credits", "trial"):
        if not by_tier[tier]:
            continue
        out.append(f"## {t[f'tier_{tier}']}")
        out.append("")
        for p in sorted(by_tier[tier], key=lambda x: x["name"].lower()):
            out.append(render_provider(p, t, lang))

    # Discontinued
    if discontinued:
        out.append(f"## {t['discontinued_section']}")
        out.append("")
        out.append(t["discontinued_note"])
        out.append("")
        for p in sorted(discontinued, key=lambda x: x["name"].lower()):
            line = f"- **{p['name']}**"
            if p.get("homepage"):
                line += f" ([site]({p['homepage']}))"
            if p.get("caveats"):
                line += f" — {'; '.join(p['caveats'])}"
            out.append(line)
        out.append("")

    out.append("---")
    out.append("")
    out.append(f"_{t['footer']}_")
    out.append("")

    return "\n".join(out)


def main():
    en = build("en")
    (ROOT / "README.md").write_text(en)
    print(f"Wrote README.md ({len(en)} chars)")

    id_ = build("id")
    (ROOT / "README.id.md").write_text(id_)
    print(f"Wrote README.id.md ({len(id_)} chars)")


if __name__ == "__main__":
    main()
