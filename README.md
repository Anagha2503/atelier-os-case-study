# Atelier OS case study — DRAFT build
Static, no-framework site generated from the DOCX brief (Python + vanilla CSS/JS). Not deployed; noindex.
Run: `python3 build.py` (needs /tmp/brief.md from pandoc of the DOCX), then open `dist/index.html`.
Layout: content in `dist/content.json` (60 anchors #s01–#s60), assets in `dist/assets/*`, manifest in `dist/assets/manifest.json`.
Add `?internal` to the URL (or use the header button) to show composition, rationale and verify notes.
Fonts: Source Serif 4 and Poppins, self-hosted (@fontsource, OFL).
## NOT done (blockers, nothing fabricated)
- No Figma/FigJam exports, official photography, brand pattern/logo, or demo captures: each is a placeholder with an ID in manifest.json (permission_status: pending). Needs an exported ZIP from the team.
- Not built: lightbox, bespoke diagrams (sitemap, blueprint, SWOT, ER, permissions), RoleSwitcher, pinned sequences (18, 54, 58), bibliography, Behance/PDF exports.
- "Evidence notes" shows the DOCX Required Content text verbatim as a draft; it still needs rewriting into labels/tables.
- No browser QA at 360/390/768/1440, contrast or keyboard testing has been run.
