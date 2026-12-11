#!/usr/bin/env python3
"""List the AI / vibe-coded tells in a site's source, each with the fix from the tech-noir steps.

  python3 scripts/tells.py <project dir or file> [--max 200]

Reads .html .css .scss .js .jsx .ts .tsx .vue .svelte .astro .mdx and skips node_modules, build output and
minified files. It is a grep, not a judge: every hit is worth a look, a few will be fine to keep.
"""
import re, sys
from pathlib import Path

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "out", "coverage", ".vercel", ".output"}

EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✨]")
TELLS = [
    # (name, pattern, fix)
    ("emoji in the UI", None, "step 1: delete it; a label or a small icon from the type system replaces it"),
    ("gradient text", r"background-clip:\s*text|bg-clip-text|text-transparent",
     "step 3: solid pale letters with a glow (look.md, 'The giant word')"),
    ("gradient fill", r"linear-gradient\(\s*(90deg|to right|135deg|45deg)[^)]*(#8b5cf6|#7c3aed|#a855f7|#6366f1|#3b82f6|#ec4899|purple|violet|indigo)|bg-gradient-to-|from-(purple|violet|indigo|fuchsia|pink)-\d",
     "step 1/6: flat accent on the main button only"),
    ("purple / indigo palette", r"#8b5cf6|#7c3aed|#a855f7|#6366f1|#4f46e5|\b(purple|violet|indigo)-[1-9]00\b",
     "step 6: one accent, used twice"),
    ("slate / navy page background", r"#0f172a|#020617|#111827|#1e293b|\bbg-(slate|gray|zinc|neutral)-(9|95)0\b",
     "step 2: pure black #000"),
    ("pill badge", r"border-radius:\s*(999|9999)px|rounded-full[^\"']*\b(px-|py-)",
     "step 1: an uppercase mono label with a short rule before it"),
    ("coloured glow shadow", r"box-shadow:[^;]*rgba\(\s*(139|124|168|99|59)\s*,|shadow-(purple|violet|indigo|blue|pink)-",
     "step 1: no shadows; light comes from the title and the subject"),
    ("image in a rounded card", r"object-fit:\s*cover|object-cover|rounded-(2xl|3xl|xl)",
     "step 2: the photo full height on black, edges faded with mask-image"),
    ("hover zoom", r"scale\(1\.0[2-9]\)|scale\(1\.1\)|hover:scale-",
     "step 1: remove; a 1 px lift on the button is enough"),
    ("default font", r"['\"]Inter['\"]|family=Inter|font-sans\b|system-ui,\s*-apple-system",
     "step 4: Michroma + Lexend Exa + IBM Plex Mono, five text styles"),
    ("centred max-width container", r"max-w-(6|7)xl|max-width:\s*1(1|2|28)0px",
     "step 5: a full-width 12-column grid on clamp(24px, 4.44vw, 64px) margins"),
    ("filler copy", r"(?i)experience the future|like never before|unleash|seamless(ly)?|revolutioni[sz]e|next[- ]gen(eration)?|cutting[- ]edge|elevate your|supercharge|game[- ]changer|unlock (the|your)|take .{0,20} to the next level|immersive experience",
     "step 1: cut the sentence; keep the facts"),
]


def files(root):
    p = Path(root)
    if p.is_file():
        yield p
        return
    for f in p.rglob("*"):
        if f.suffix.lower() in EXTS and not any(part in SKIP for part in f.parts) and ".min." not in f.name and f.is_file():
            yield f


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    cap = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 200
    compiled = [(n, re.compile(p, re.I) if p else None, fix) for n, p, fix in TELLS]
    hits, counts = [], {}
    for f in files(sys.argv[1]):
        try:
            lines = f.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines, 1):
            if len(line) > 2000:
                continue
            for name, rx, fix in compiled:
                found = EMOJI.search(line) if rx is None else rx.search(line)
                if found:
                    counts[name] = counts.get(name, 0) + 1
                    hits.append(f"{f}:{i}: {name}: {found.group(0)[:60]!r}  -> {fix}")
    for h in hits[:cap]:
        print(h)
    if len(hits) > cap:
        print(f"... {len(hits) - cap} more")
    print("\nSummary:" if counts else "No tells found. Still screenshot it: the layout tells (small card, small title) don't grep.")
    for name, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {n:4d}  {name}")


if __name__ == "__main__":
    main()
