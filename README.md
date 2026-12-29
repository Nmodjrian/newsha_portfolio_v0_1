# Newsha Modjrian — portfolio draft

Version 0.1 · working draft. An original academic portfolio built around **Cities in Motion**, with architectural monochrome design, urban morphology, spatial storytelling and a learning diary.

## Preview

The static HTML/CSS/JavaScript website works without a framework or build service. To preview all interactive modules locally, extract the archive, open a terminal in the folder, and run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. The animated city-model illustration works offline; live figure-ground maps require internet access (MapLibre on unpkg and OpenFreeMap vector tiles). The fallback geographic outlines use Natural Earth public-domain data and are intentionally simplified. The city layers, paths and climatic contours on the landing page are conceptual; they are not research results or observed motion.

## Draft repository, then publication

1. Create a repository named `YOUR-USERNAME.github.io` in your GitHub account. Start private while editing and reviewing content. (GitHub Pages on a private repository may require an eligible plan; a published Pages site can be public even when its repository is private.)
2. Add the entire contents of this folder to the repository root, including `.nojekyll`, `assets/`, `content/`, `tools/`.
3. Commit changes on `main`, and create later branches or pull requests for each page.
4. Only when ready to launch, confirm the approved public content and choose repository **Settings → Pages → Deploy from a branch → main → /(root)**. See https://docs.github.com/en/pages/quickstart.
5. The user-site URL will be https://YOUR-USERNAME.github.io/. Review privacy, copyright, and data credits first. Every draft HTML page currently includes a `noindex` meta tag. This is not access control. Remove it in `tools/build.py` and rebuild only when ready for public indexing.

No publishing action is automated in this draft; the GitHub workflow only validates source changes.

## Editing the site

- `content/site.json` contains the editable profile, education and professional map locations, selected publications, news and skills.
- Under `skills.categories`, maintain method descriptions, reported tools and application examples separately. Each application contains a label, description and link. Credentials are labelled LinkedIn-reported unless Newsha personally confirms an entry and its `authorConfirmed` value is set to true.
- In `content/site.json`, set `about.portrait` to an image object with `src`, `alt` and an optional `caption`. Add the same type of object to `about.photos` for personal photographs. Leave the portrait null and the array empty to omit them. The `archive` entry supplies the project details, preview and full-size plates.
- `content/city-layers.html` contains the interactive landing illustration markup; `assets/city-layers.js` contains its drawing and motion.
- `tools/build.py` generates the nine main HTML pages and any published Notebook articles from the shared layout and structured content.
- `assets/site.css` is the shared monochrome design system.
- `assets/cartography.js` and `assets/story.js` provide OSM-based maps, chapter-based camera motion, markers and the figure-ground view.
- `assets/cafe-*.webp` are Newsha's 2020 Arch Café renders from the supplied portfolio.
- The career timeline (`assets/career.js`) uses experience chapters in descending end-date order. Reuse a place index for roles in the same location. Label province examples with `context`. Use `points: []` and `location: "Not listed"` for unmapped roles.
- After editing the template or data, run `python3 tools/build.py` and `python3 tools/validate.py`, then commit the regenerated pages.
- A full framework such as Astro and selective React components can be added later if useful. The working draft is dependency-light to preserve the existing HTML prototypes and simplify the GitHub Pages setup.

## Public content checklist

See CONTENT_CHECKLIST.md. No fabricated posts, job details, skills ratings or research results have been added. Academic and professional record dates remain to be confirmed. The architectural archive should be reviewed for third-party materials before public deployment.

## Geodata and credits

Live maps use MapLibre GL JS and OpenFreeMap vector tiles derived from OpenStreetMap. Keep the visible attribution for OpenStreetMap contributors and the tile/style providers. Offline country outlines: Natural Earth (public domain). The displayed markers are approximate city or regional reference points, not exact workplaces. The MUrCS triangle represents the programme partnership, not a travel route.

## Publishing a Notebook entry

Write drafts and keep private images **outside the repository**, for example in
`~/Documents/Notebook-drafts/`. Everything in the repository, including Markdown
sources and unlinked media, can be served by GitHub Pages. Neither a draft status
nor the site's noindex tag protects a file already placed here.

1. Write a UTF-8 Markdown file outside the repository. Use a lowercase filename
   with hyphens, such as `my-note.md`. This becomes `note-my-note.html`.
   Start with the header below. Replace the bracketed fields with your own text.
   Each line is a plain key and value, without quotation marks.
2. Use exactly one category from **PhD Diary**, **Learning Notes**,
   **Cities & Field Notes**, or **Beyond Academia**. Use an ISO date.
   Omit `minutes` to hide the reading time. Omit all three image fields
   for a text-only post. A cover requires descriptive alt text. Its caption is optional.

````markdown
---
status: draft
title: [Article title]
date: YYYY-MM-DD
category: Learning Notes
minutes: 4
cover: assets/notebook/[image-name].webp
alt: [Describe the image]
caption: [Caption and credit]
---

[Opening paragraph]

## [Section heading]

[Text with a reference to a source][1]

```python
# Your code here
```

## References

1. [Descriptive source title][1]

[1]: https://example.org/
````

3. Review the text, links, media rights and privacy. When ready, set
   `status: published` in the approved copy. Copy **only that final file**
   to `content/posts/` and any approved cover to `assets/notebook/`.
   Leave future posts outside until their publication date. There is no scheduled publishing.
4. Use Python 3 and Pandoc 3 on your PATH for builds with articles. The empty
   site and the deployed pages need no Pandoc. The generator uses GitHub-flavoured
   Markdown with raw HTML disabled. Start sections at `##` because the template
   supplies the page title. Links and image paths are relative to the site root.

```sh
mkdir -p content/posts assets/notebook
pandoc --version
python3 tools/build.py
python3 tools/validate.py
python3 -m http.server 8000
```

5. Check the [local index](http://localhost:8000/notebook.html), article,
   cover, references and navigation. Review the Git diff before committing
   approved sources, assets, index and generated article pages together.
   Newest entries appear first, with filename order breaking same-day ties.
   To withdraw an entry, move its source and unused media outside the repository,
   rebuild and validate. The build retires generated pages and updates adjacent
   links. Withdrawal does not erase Git history or previously published copies.
