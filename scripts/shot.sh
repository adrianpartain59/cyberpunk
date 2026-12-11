#!/usr/bin/env bash
# Screenshot a page at desktop (1440x900) and phone (390x844) with headless Chrome.
#   bash scripts/shot.sh <url or file> [outdir]      -> outdir/desktop.png, outdir/phone.png
# Headless Chrome won't lay a page out narrower than about 500 px, so the phone shot loads the page inside a
# 390 px iframe and crops to it. Audio is muted.
set -euo pipefail
src="${1:?usage: shot.sh <url or file> [outdir]}"; out="${2:-shots}"; mkdir -p "$out"; out="$(cd "$out" && pwd)"

chrome=""
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "/Applications/Chromium.app/Contents/MacOS/Chromium" \
         "$(command -v google-chrome || true)" "$(command -v chromium || true)" "$(command -v chromium-browser || true)"; do
  [ -n "$c" ] && [ -x "$c" ] && chrome="$c" && break
done
[ -n "$chrome" ] || { echo "Chrome or Chromium not found" >&2; exit 1; }

case "$src" in http://*|https://*|file://*) url="$src" ;; *) url="file://$(cd "$(dirname "$src")" && pwd)/$(basename "$src")" ;; esac

shoot() { # size file url
  "$chrome" --headless=new --user-data-dir="$(mktemp -d)" --mute-audio --hide-scrollbars --allow-file-access-from-files \
    --virtual-time-budget=6000 --window-size="$1" --screenshot="$2" "$3" >/dev/null 2>&1 || true
}

shoot 1440,900 "$out/desktop.png" "$url"

wrap="$out/.phone-wrap.html"
printf '<!doctype html><html><body style="margin:0;background:#000"><iframe src="%s" style="width:390px;height:844px;border:0;display:block"></iframe></body></html>' "$url" > "$wrap"
shoot 520,844 "$out/phone.png" "file://$wrap"
rm -f "$wrap"
if python3 -c "import PIL" 2>/dev/null; then
  python3 -c "from PIL import Image; import sys; p=sys.argv[1]; Image.open(p).crop((0,0,390,844)).save(p)" "$out/phone.png"
else
  echo "phone.png is 520 px wide: the page is its left 390 px (install Pillow to crop it)" >&2
fi
ls -1 "$out"/desktop.png "$out"/phone.png
