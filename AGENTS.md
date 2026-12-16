# AGENTS.md

Repo-specific instructions for agents working in this blog repository.

## What this repo is

This is Danny McVey's personal blog / GitHub Pages repo.

Primary content source:
- `posts/*.md`

Rendering/build system:
- `app.py`
- `templates/`
- `static/`
- generated site output in `docs/`

## Main rules

1. **Do not auto-publish.**
   - Drafting and editing are allowed.
   - Publishing requires explicit user intent.

2. **Prefer drafting over shipping.**
   - New posts should default to `Draft` in front matter unless the user clearly asks to publish.
   - Default behavior is to push drafts to `main` with homepage-hiding tags intact unless Danny says otherwise.

3. **Do not invent experiences or outcomes.**
   - Posts should be grounded in real work, real experiments, real code, real notes, or real opinions.

4. **Match Danny's voice.**
   The voice should be:
   - practical
   - clear
   - direct
   - thoughtful
   - mildly opinionated
   - systems-minded
   - low on hype

5. **Keep structure simple.**
   Favor:
   - strong opening frame
   - a few clean sections
   - concrete examples
   - clear takeaway

## Front matter contract

Use YAML front matter like:

```yaml
---
title: Example Title
date: 2026-03-16
tags:
  - Draft
  - AI
  - GIS
---
```

## Standard article layout

- All articles automatically use `templates/post.html`, with the scroll progress bar, generated table of contents, publication date, reading time, and map embed support.
- No `layout` field is required. Existing `layout: rich` or `layout: default` metadata is tolerated but does not change rendering.
- `templates/post_rich.html` is only a compatibility alias. Make article layout changes in `post.html`; do not introduce separate reading layouts or gate features on front matter.
- Before publishing, verify the progress bar advances when scrolling, contents links work when the post has multiple headings, and images and map embeds still display.

## Filename contract

Use:
- `YYYY-MM-DD-short-slug.md`

## Draft workflow

When asked to draft a post:
1. Create the file in `posts/`
2. Include `Draft` in tags
3. Keep claims honest and specific
4. Do not run publish steps unless explicitly requested

## Publish workflow

Only when explicitly asked:
1. Remove `Draft` / `Stub` / `Unlisted` tags
2. Run:
   ```bash
   ./scripts/freeze_and_stage.sh
   ```
3. Review resulting staged changes in `posts/` and `docs/`
4. Commit and push if requested

Important:
- Do not tell humans or agents to run `python freeze.py` directly as the publish step.
- Do not hand-maintain a `git add` list for generated files.
- New tags can create new `docs/tag/*.html` pages, and those must be committed too.

## Good topics

High-fit topics include:
- GIS + AI
- geospatial tooling
- agent engineering
- workflow design
- practical software lessons
- product thinking
- career leverage grounded in technical work

## Avoid

- generic listicles
- fake confidence
- forced negation / contrastive "not X, but Y" framing (state what something is directly instead of defining it by what it is not first, e.g. avoid *"The point is not X. The point is Y."*, *"This isn't just X—it's Y"*, or contrastive *"X, not Y"* headings)
- overused AI vocabulary (`quietly`, `honest`, `grounded`, `delve`, `tapestry`, `reimagine`, `landscape`, `underscores`, `testament`, `nuanced`)
- repetitive anaphora / staccato triads (*"Here is X. Here is Y. Here is Z."*) and dramatic one-line mic-drop paragraphs
- overuse of em dashes and slogan-y lines
- stiff prose with zero contractions (use natural contractions like `don't`, `isn't`, `won't` where they fit)
- corporate assistant tone
- bloated introductions
- publishing without review
- writing that sounds tidy but does not help Danny think or feel anything
- apply these same rules to summaries, image captions, and text rendered inside generated diagrams
