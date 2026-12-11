# The cyberpunk look: recipes

Every recipe is live in `assets/template.html`; the headings below match its CSS comments. Copy from there.

## The photo

What works, best first:
1. A cutout (transparent PNG) of a person, character or product, lit from the side or behind, on nothing.
2. A photo shot on black or a very dark background. The figure's masks fade its edges into the page.
3. A photo on a busy or light background: cut the subject out first (any background-removal tool), or ask the
   user for another image. Don't put a light rectangle on a black page.

Framing: strict side profile or three-quarter, facing into the page (towards the copy is fine, towards the right
edge reads better with the word running behind), head near the top, cropped by the bottom edge. If the user
generates one, a prompt that worked: "Cinematic photoreal render, a single adult in strict side profile facing
right, head and shoulders, oversized in the frame, [their product or headset], lit by a cool blue rim light from
behind, one glowing part in [accent], pure black background, transparent PNG."

Set `--photo-ratio` to the image's width / height and `--word-top` so the eyes (or the glowing part) cross the
middle of the giant word.

## Tokens

Black `#000`, ink `#F5F5F5`, secondary ink at 66%, glow blue `#4D9FFF` / `#8DC3FF`, word `#D3E5FB`, aurora navy
`#172440`, the one accent `#FF2E88` (hover `#FF6BAA`, black label). Lines at 14% and 36% white. Swap the glow
blue for the colour already in their photo if it fights it; keep it cool and keep it to the title and the
kicker.

## The giant word

The brand name in Michroma, uppercase, fitted margin to margin by the script at the bottom of the template,
capped at 34vh (a short name stays centred). Two copies: the letters (pale, tight edge glow) and the bloom behind
them (blue, four stacked text-shadows, cut into soft horizontal bands by a repeating mask). One faint streak across
the top. It sits at z 2, under the figure at z 3, so the head covers part of it.

## The figure

`position: absolute; right: 7.5%; top: 0; height: 130%` with three intersected mask gradients: fade the right edge
(9%), the bottom (14%), and thin the left side (30% to 100% over the first third) so the word shows through any
smoke or hair. `.spill` screen-blends a little of the title's light onto the subject, masked by the photo's own
alpha so only the subject catches it.

## Accent on the subject

If the photo has no light in the accent colour, `.accent-light` tints one part of it: a radial gradient in the
accent, `mix-blend-mode: color`, masked by the photo. Move `--lx --ly --lw --lh` onto the lens, screen or LED.
For a stronger glow add a second copy with `mix-blend-mode: screen` at lower opacity. Better still, recolour that
part of the image itself if you have an image tool.

## The stage

`.stage` is the 12-column grid at the bottom of the page: `.copy` (h1, lede, buttons) in columns 1-6, `.facts`
(three equal cells, hairline on top) under it, `.card` in 10-12, bottom-aligned. The h1 is the site's headline,
not the brand name. The main button is the accent with chamfered corners and a mono label; the second action is
text with a small triangle.

## Atmosphere

`.aurora`: blurred radial gradients rising from below, blue core where the subject leaves room, navy around it.
`.grain` under the art at 35% and `.grain-top` over everything at 22%, both overlay-blended (overlay leaves true
black alone, so the grain only shows in the light).

## Phone

At 720 px and under: subject in the upper middle (`top: 21%; height: 56%`), word over it, links and the card
hidden, copy at the bottom over a black scrim, facts in three auto-width cells.

## Why it works (for explaining it)

Cyberpunk is the look movies like Blade Runner made famous: a city at night in the future, everything dark, the
only light is neon. On a page that means black, light only on the subject and the title, and one neon colour. It
reads as expensive because almost nothing is lit, so whatever glows matters. And it is a choice: an AI left alone
doesn't pick an aesthetic, which is why every one-shot page looks the same.
