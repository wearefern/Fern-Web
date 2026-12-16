# Fern homepage v3

The new Fern homepage as one self-contained page (`index.html`, about 475 KB). Fonts, logo, nature clips, Lenis and all scripts are inlined, so it runs with no install and no internet.

## Run it locally

From this folder, either:

```bash
npm run dev
```

or, with no Node:

```bash
python3 -m http.server 3000
```

Then open **http://localhost:3000**

Useful address options:

- `http://localhost:3000/?intro=1` always plays the intro
- `http://localhost:3000/?intro=0` skips the intro
- The intro otherwise plays once every 2 hours per browser

## What's in the folder

| Path | What it is |
|---|---|
| `index.html` | The finished page. This is what you open. |
| `source/src.html` | The editable source, with placeholders for the inlined parts |
| `source/build.py` | Rebuilds `index.html` from the source: `npm run build` or `python3 source/build.py` |
| `source/fern.js` | The fern drawing code (hero, process sprouts, Products disc) |
| `source/springs.css` | Spring easings as CSS `linear()` curves |
| `source/lenis.js` | Lenis 1.1.13, smooth scrolling |
| `source/assets/fonts/` | Inter (regular and italic, variable) and Albert Sans (variable), woff2 |
| `source/assets/media/` | Fern logo and the four nature clips (morning, afternoon, evening, night) |

## Hover colours (this version)

Every control turns fern green on hover:

- Outline buttons (See how we work, All insights, Menu, Skip): green ring, green text, light green tint
- Solid buttons with a nature clip (Start a project, Get in touch): the clip plays tinted fern green
- Header links: green text and green underline. Header Contact pill: fills green
- Theme toggle: green icon on a light green circle
- Footer links: light fern green (#A8CC86), readable on black
- Header over the black footer and dark mode use the light green #A8CC86, light mode uses #30560C

## Before it goes into the repo

1. **Remove the preview-only block.** Search `index.html` (or `source/src.html`) for `Preview only`. That small script sends `/contact`, `/products` and the other site links to the live wearefern.co in a new tab, so the preview works on its own. In the real site the links should go to your own routes.
2. **Footer links.** `/privacy`, `/terms`, `/support` and `/marketplace` are linked as on the live site. Some of them return 404 on wearefern.co today. Build those pages or hide the links.
3. **Porting to Next.js.** To make it proper components rather than one HTML file, use `source/` and `source/assets/` as the starting point, not `index.html`.

## Prompt for Claude in VS Code

```text
This folder (fern-homepage-v3) is the approved design for Fern's new homepage. Read README.md first.
On a new branch (never main or develop), add it to the repo without changing anything else:
put the folder at design/homepage-v3/ as a reference, then port it into the repo's own stack as
the homepage, using source/ and source/assets/. Keep the intro, the footer, the growing fern,
the small ticket and every fern-green hover exactly as in index.html. Remove the "Preview only"
link script and use real routes. Run the build and lint, start the dev server, and give me the
localhost link so I can compare it with index.html side by side. Do not push until I say so.
```
