# tech-noir

A Claude skill that turns a cheap, vibe-coded landing page into a designed one, in six steps.

| Before: what an AI one-shots | After: tech noir |
|---|---|
| ![The AI one-shot: slate background, emoji badge, gradient title, photo in a small rounded card](examples/mirage-before.jpg) | ![The finished page: black, a huge glowing title behind the head, one pink accent](examples/mirage-after.jpg) |

A fresh agent with only this skill and the page on the left made this on its first pass (desktop and phone):

![Before, after on desktop, and after on a phone, made by a fresh agent with the skill](examples/first-run.jpg)

## The six steps

1. Cut the AI tells: the emojis, the pill badge, the gradient buttons and the filler line.
2. Take the photo out of the little rounded card and make it full height on pure black.
3. Make the title huge and run it behind the head, with a glow instead of a gradient.
4. Swap the default font for fonts with character, and only use five text styles.
5. Line everything up on a 12-column grid, with the same few gaps everywhere.
6. Use one accent color only twice: on the subject and on the main button.

The look is called **tech noir**: film noir crossed with sci-fi. 1940s crime films lit only the actor and let the
rest of the set go black (a lot of them were made cheap, and the dark hid the sets), and 80s sci-fi like Blade
Runner added the neon. So the page is almost all black, with light only on the subject and the title.

## Install

Claude Code:

```bash
git clone https://github.com/adrianpartain59/tech-noir ~/.claude/skills/tech-noir
```

Any agent that reads skills from a folder works the same way: put this repo where it looks for `SKILL.md`.

## Use

Open your project and ask:

> Use the tech-noir skill on my landing page.

You need one strong subject image: a person, character or product, ideally a cutout with a transparent
background. The skill screenshots the page, lists the AI tells it finds, makes the six changes one at a time, and
checks the result at desktop and phone size.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The workflow the agent follows |
| `assets/template.html` | A working single-file hero in this look, to copy from |
| `references/look.md` | Every recipe: tokens, the glowing word, the faded figure, the grid, phone layout |
| `references/tells.md` | The AI tells and what replaces each one |
| `scripts/tells.py` | Greps a project for the tells: `python3 scripts/tells.py <dir>` |
| `scripts/shot.sh` | Desktop and phone screenshots with headless Chrome: `bash scripts/shot.sh <url or file> <outdir>` |

Fonts (Michroma, Lexend Exa, IBM Plex Mono) load from Google Fonts under the OFL. MIRAGE is a made-up game and the
person in the examples is a generated render; the images are here to show the look.

Made by [Adrian Partain](https://github.com/adrianpartain59). Also see [Tenfold](https://github.com/adrianpartain59/tenfold),
for ten design variations of any screen. MIT licence.
