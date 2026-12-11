---
name: cyberpunk
description: Turns a cheap, vibe-coded or AI one-shot landing page into a designed cyberpunk hero like MIRAGE - pure black, a full-height subject photo, a huge glowing title running behind the subject's head, one neon accent used exactly twice, fonts with character, everything on a 12-column grid. Use when someone wants their site, landing page or hero to stop looking AI-made, vibe-coded, generic or "like every other Tailwind page", asks for a dark, cinematic, sci-fi, neon, game-trailer or movie-poster look, or says "cyberpunk", "Blade Runner look" or "make it look like MIRAGE".
---

# Cyberpunk: from a vibe-coded page to a designed one

The cheap version of a landing page is easy to spot: slate background, Inter everywhere, a pill badge with an
emoji, a purple-to-blue gradient title, gradient buttons with a coloured glow, and the photo stuck in a small
rounded card on the right. This skill rebuilds that hero in six steps, in one aesthetic picked on purpose: **cyberpunk**,
the look movies like Blade Runner made famous. It feels like a city at night in the future, where everything is
dark and the only light is neon. It looks expensive because almost nothing is lit, so whatever glows matters:
the subject, the title and one neon colour.

`references/look.md` has every recipe (tokens, layers, CSS). `assets/template.html` is a working single-file hero
in this look: copy from it, don't reinvent it. `references/tells.md` lists the AI tells and what replaces each.

## Using the template

The template is one file so it renders on its own. In a real project:
- Move its `<style>` block into the project's CSS (or a new `cyberpunk.css` imported once), the Google Fonts
  `<link>` into the head, and the fit `<script>` to the end of the body (in React, a `useEffect` on the hero).
- The photo is named twice: the `<img src>` and `--photo: url(...)` in `:root`. Change both, and set
  `--photo-ratio` to its width / height.
- `.page` is a named-area grid (nav, kicker, word, stage), so element order doesn't matter, but every one of those
  four areas needs its element.
- Replace every word of the example copy with the site's own. Delete anything the site has no content for, above
  all the `.card` (a trailer card): never ship the template's invented "Official trailer 2:14".

## Workflow

### 0. Look before touching anything
- Find the hero: the file(s) for the nav and the first screen (HTML, React/Next/Vite components, Tailwind classes,
  Vue, Svelte, Astro). Work in the project's own styling system: in a Tailwind project, use Tailwind classes plus
  a small CSS file for what Tailwind can't do (masks, glow, grain); don't add a parallel design system.
- Screenshot it: `bash scripts/shot.sh <url or file> <outdir>` (desktop 1440x900 and phone 390x844).
- Run `python3 scripts/tells.py <project dir>` and keep the list: each line is a fix in step 1 (hits in code you're
  replacing wholesale, like the old hero's CSS, go away with it).
- Find the photo. The look needs **one strong subject image**: a person, character, product or device, ideally a
  cutout (transparent PNG) or shot on black. If the site has none, stop and ask the user for one; see
  `references/look.md` ("The photo") for what works and a prompt if they generate one. Never ship a placeholder.
- Keep the content: their brand name, headline, facts, links and buttons stay. You change how it looks, plus the
  filler line in step 1.

### 1. Cut the AI tells
Remove every tell from `tells.py`: emojis in the logo, badge and buttons; the pill badge (it becomes a small
uppercase mono label with a short rule before it); gradient text; gradient buttons and their coloured shadows;
hover-zoom on the image; the filler sentence ("Experience the future of X like never before"). Keep every fact.

### 2. Make the photo full height on pure black
Background `#000`, not slate or navy. Take the photo out of its card (no radius, shadow, fixed height or
`object-fit: cover`). The subject is huge: about 120-130% of the viewport height, anchored right, head near the
top, cropped by the bottom edge, covering half or more of the width. Fade its cut edges into the black with
`mask-image` (recipe: "The figure"). The page is exactly one viewport tall with `overflow: hidden`.

### 3. Make the title huge and run it behind the head
The brand word (not the headline) becomes the giant word: the wide display face, uppercase, sized so its ink runs
from the left margin to the right margin (the template's fit script does this; cap it at about 34vh). Place it so
the subject's eyes or the brightest part of the subject cross its middle. Z-order: background < giant word <
subject < text and UI. A glow instead of a gradient: pale letters, a tight edge glow and a wide bloom (recipe:
"The giant word"). The head covers part of the word on purpose; the first three or four letters stay readable.

### 4. Swap the default font for fonts with character, and use only five text styles
Three families, all free on Google Fonts: a wide display face for the giant word and the logo (Michroma), a light
geometric sans for the headline and body (Lexend Exa 300), and a mono for labels, nav and buttons (IBM Plex Mono
500, uppercase, tracked). Exactly five styles: label 11px, body 16px, stat 24px, h1 about 54px, and the giant word
(the logo is the giant face at 13px). Nothing else gets its own size. The brand name appearing twice, as the logo
and as the giant word, is intended. A headline longer than two lines at the h1 size gets shorter line breaks or
fewer words, never a sixth size.

### 5. Line everything up on a 12-column grid with one spacing scale
Margins `clamp(24px, 4.44vw, 64px)`, 24px gutters, 12 columns. Every gap is one of 4, 8, 12, 16, 24, 32, 40, 48.
Nav: logo on the left margin, links centred, an outlined button on the right margin. Copy (kicker, h1, lede,
buttons) in columns 1-6 at the bottom of the screen; facts in three equal cells under a hairline; an optional
card (trailer, demo, screenshot) in columns 10-12, bottom-aligned with the facts, only if the site has something real to put in it. Recipe: "The stage".

### 6. Use one accent colour only twice: on the subject and on the main button
Pick one saturated neon (default Glitch Pink `#FF2E88`, or the colour already glowing in their photo). It goes in
exactly two places: a light on the subject (a lens, visor, screen, LED or rim; if the photo has none, a
screen-blended tint masked to one part of the subject, recipe "Accent on the subject": open the photo, find the
lens or light's centre and size as a percentage of the image's width and height, and set `--lx --ly --lw --lh` to
those) and the primary button
(black label on the accent, chamfered corners). Everything else is black, white, white at 66% for secondary text,
and one cool light colour for the glow. The secondary button is text with a small triangle, not a second filled
button.

### 7. Atmosphere, lightly (optional)
A soft glow rising from below the frame, grain over the whole page at low opacity, and the title's light spilling
onto the subject where they overlap. Never a pattern, grid lines or noise you can see at arm's length.

### 8. Check, then show before and after
- `bash scripts/shot.sh` again, desktop and phone. Look at both screenshots yourself before reporting.
- Phone (390 wide): no horizontal scroll; the subject shrinks into the upper middle, the word sits over it, the
  copy goes to the bottom over a black scrim; the trailer card and any side HUD hide.
- Text contrast passes WCAG AA (secondary text at 66% white on black is fine; check text over the photo).
- The giant word still reads, nothing important hides behind the head, and the button label is legible.
- Show the user the before and after screenshots side by side, and name what each step changed in one line each.

If the user asks why it works: an AI left alone doesn't pick an aesthetic, so it gives every page the same
slate, gradients and little card. Leaning into one look on purpose is what makes a page stop looking vibe-coded.
Cyberpunk works because it's a city at night: almost nothing is lit, so the few things that glow (the subject, the
title, one pink) are where the eye goes, and that restraint is what reads as expensive.

## Rules
- One change per step, and screenshot after steps 2, 3 and 6 at least: if a step looks worse, fix it before the
  next one.
- Don't touch behaviour: routing, forms, analytics and button targets stay as they were.
- Fonts are OFL (Google Fonts). Don't bundle fonts or images you have no right to.
- Below the hero (if the page has more sections): same black, same five styles, same grid and margins, the
  accent on primary buttons only. No new cards with shadows, no gradients.
