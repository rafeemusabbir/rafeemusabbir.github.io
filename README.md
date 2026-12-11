# Sarder Rafee Musabbir | Research & Engineering Studio v2.1 — Neural Systems Edition

A personal, static multi-page portfolio designed for GitHub Pages at https://rafeemusabbir.github.io/. Modern scientific theme, horizontal desktop navigation, accessible mobile menu, light/dark display, and no runtime framework, server, analytics, or API credentials.

## Release contents
- Reconstructed dark scientific homepage with a six-node Canvas network, 12 curved signal pathways, branching filaments, relay pulses, native node buttons, context links, pause/resume, reduced-motion support and offscreen suspension. All 23 non-home pages and original shared assets remain byte-identical to v2.0. The dark homepage hero remains dark in light display mode; the rest of the page adapts.
- Use the four-file patch for an already deployed v2.0 site. See DEPLOYMENT.md.
- 24 current HTML pages: home, profile/printable summary, eight engineering project detail pages, three research detail pages, six selected public publications, interactive lab, California atlas, technical notes and contact.
- Three educational browser calculators: mobility scenario accounting, annual emissions difference and first-hit risk. Each has explicit equations, reset and CSV output. These are not the complete project engines or official agency tools.
- Census Bureau 2020 population, land area and geographic centroids for all 58 California counties, with sortable indicator rankings, filtering, point map, keyboard selection and source CSV. No county boundary geometry or observed VMT/emissions series.
- Original v1.0 deployment package contents under `archive/v1.0/`, unchanged byte-for-byte, with SHA-256 manifest `archive/v1.0.sha256.json`.
- SEO metadata, sitemap, robots.txt, social image, favicon, reduced-motion styles, focus states, and content-security policy meta tags. These are implementation measures, not a formal accessibility/security certification.
- Automated Chromium and static tests in `tests/`; optional GitHub Actions quality check workflow. Existing Pages branch publishing configuration remains the deployment mechanism.

## Publish the release

See [DEPLOYMENT.md](DEPLOYMENT.md). No build process needed. Keep Pages set to **Deploy from a branch → main → / (root)**. Upload/copy the contents of this package to the existing repository root (not the enclosing folder or ZIP). Ensure hidden `.github` and `.nojekyll` entries are retained. The original v1.0 archive is a preserved copy of the prior delivered ZIP, not a verified snapshot of any later live repository changes.

## Preview on Windows

Extract the package. For a full local preview, open a terminal in the extracted folder and run `py -m http.server 8000`, then visit `http://localhost:8000/`. This uses Python's standard local file server; Python is optional for the hosted site. Alternatively, publish to GitHub Pages to preview. Opening index.html directly may show directory listings when following links to folders.

## Testing

Run `python -m pip install playwright==1.57.0`, then `python -m playwright install chromium`, then `python tests/test_site.py`. The default mode tests an actual local HTTP server and browser navigation. `CHROMIUM_PATH` optionally specifies an installed browser. The packaged results are from isolated HTML rendering because the development environment blocked all direct HTTP/file browser navigation. In isolated mode, local assets are embedded for test purposes; the deployed CSP, browser storage persistence across origins/pages, actual route navigation, and server delivery need normal HTTP validation. Static relative link checks are included. Real-world mobile devices, Safari, Lighthouse audits, and live GitHub deployment were not tested.

## Content and disclosure

Selected publication records use institutional repositories and DOI links. The professional profile is a selected summary, not a complete or verified CV. Technical notes are explanatory drafts to review before public publication. Project names and scopes reflect the personal portfolio; no confidential datasets, contractor submissions, internal agency source code, or unpublished quantitative findings are included in the v2 pages. Review the preserved v1.0 archive and public-facing descriptions before committing them. No direct email address is asserted. The site does not represent CARB or another agency.

Original template attribution: `website-templates/portfolio_one-page-template`, MIT; see LICENSE.md and archived v1.0. This release uses newly constructed static pages rather than a direct fork of its original build tooling.
