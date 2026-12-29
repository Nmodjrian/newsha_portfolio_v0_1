# Newsha Modjrian — Cities in Motion

Read README.md, DESIGN.md and CONTENT_CHECKLIST.md before making changes. This is a draft personal academic portfolio. Preserve the existing nine pages, navigation, visual concepts and lightweight static architecture. Get Newsha’s explicit approval before redesigning the website or pushing to GitHub. Keep draft noindex tags and do not publish without approval.

## Design and storytelling

- Keep the minimalist, artistic monochrome editorial style inspired by architectural drawings, scientific cartography and researchers’ notebooks. Preserve dark landing and map pages and paper-like academic and journal pages.
- Keep the interactive exploded city drawing central to Home. Show how terrain, built form, greenery, transport networks, climate and active travellers connect. Clearly distinguish conceptual paths and climate contours from observations or research findings.
- Use real OpenStreetMap-based geography at urban scale for figure-ground maps. Preserve visible OpenStreetMap and provider credits, approximate location markers and simplified Natural Earth fallback outlines.
- Keep place-based storytelling in Academic Journey and Professional Experience. Preserve chapter navigation and scroll-following maps. The MUrCS triangle shows a programme partnership, not a travel route.
- Keep research and publications easy to read, news on Home and Research, and skills linked to evidence. Retain space for architectural design, personal creativity and a PhD learning diary.

## Editorial integrity

Never invent qualifications, findings, publications, professional experience, dates, skill ratings or diary entries. Use verified sources or Newsha’s supplied material. Keep uncertainties explicit and track missing information in CONTENT_CHECKLIST.md. Bristol, Golestan and Tehran alone do not establish appointments. Check privacy, image rights, captions and data credits before publication.

## Editing and verification

- Edit content/site.json for structured data, content/city-layers.html for the landing illustration markup and tools/build.py for templates. Regenerate root HTML with python3 tools/build.py after source edits and review the generated changes.
- Keep shared styles in assets/site.css and interactions in the existing assets scripts. Preserve keyboard access, reduced motion, pause controls and offline usability.
- Run python3 tools/validate.py and node --check on each assets/*.js file. Preview affected pages with python3 -m http.server 8000 on desktop and mobile. For map changes check live tiles, attribution and offline behaviour.

## Git workflow

- Create descriptive local commits after completing
  and validating each approved development task.
- Prefix AI-assisted commit messages with [Codex].
- Use separate branches for major design experiments.
- Never push to GitHub or merge into main without
  Newsha's explicit approval.

  ## Git identity and workflow

- Use the existing Git author and committer identity.
- Do not change Git configuration or add Codex
  as a separate co-author.
- Create clear, descriptive commit messages.
- Commit locally after validating approved changes.
- Never push without Newsha's approval.