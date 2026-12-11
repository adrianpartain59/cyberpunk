# AI tells and what replaces them

`scripts/tells.py` greps for most of these. The layout ones (small card, small title, everything centred in a
1200 px box) only show in a screenshot.

| Tell | Replace with | Step |
|---|---|---|
| Emoji in the logo, badge or buttons (🎮 ✨ 🚀) | Nothing; the type carries it | 1 |
| Pill badge, tinted fill, emoji, "Coming soon" | Uppercase mono label with a 24 px rule before it | 1 |
| Filler sentence ("Experience the future of X like never before") | Cut it; keep the facts | 1 |
| Gradient buttons with a purple glow shadow | One flat accent button, chamfered, black label | 1, 6 |
| Hover zoom on the image | Nothing; a 1 px lift on the button | 1 |
| Slate or navy page (#0f172a) | Pure black #000 | 2 |
| Photo in a 480 px rounded card with a shadow | The subject full height, edges faded into the black | 2 |
| Brand name as a small gradient title over the headline | The brand name huge, behind the head, glowing | 3 |
| Inter (or system-ui) for everything | Michroma + Lexend Exa light + IBM Plex Mono | 4 |
| Seven or more sizes and weights | Five text styles | 4 |
| Everything centred in a max-width container, two equal columns | Full-width 12-column grid, copy bottom-left | 5 |
| Random gaps (20, 28, 36, 44 px) | 4, 8, 12, 16, 24, 32, 40, 48 only | 5 |
| Stats squeezed in a row with big gaps | Three equal cells under one hairline | 5 |
| Purple, blue, cyan and pink all at once | One accent, used twice | 6 |
