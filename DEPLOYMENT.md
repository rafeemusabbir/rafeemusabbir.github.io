# Deploy v2.1 — Neural Systems Edition

Existing repository: https://github.com/rafeemusabbir/rafeemusabbir.github.io
Live URL: https://rafeemusabbir.github.io/

## Recommended: apply the homepage-only patch
Prerequisite: v2.0 is deployed and its `assets/`, `projects/`, `research/`, `lab/`, `atlas/` and other directories are present.
1. Clone or fetch the existing repository in GitHub Desktop; ensure it is on `main` and up to date. Save unrelated edits before copying.
2. Extract `Portfolio_v2.1_Homepage_Patch.zip` into a separate directory. Copy `index.html` into the repository root, replacing the old homepage. Copy `neural-home.css`, `neural-home.js`, `neural-social.png` into the existing `assets/` folder. Do not replace the entire `assets/` folder or `.git`.
3. Confirm the four modified/new files in GitHub Desktop. Commit `Portfolio v2.1 — Neural Systems Edition` and push origin. Optionally copy the updated test and release documents from the complete release after reviewing them.
4. Leave Pages set to Deploy from a branch → main → / (root). Check Actions for the Pages deployment tied to your new commit. The test workflow is separate from publication.
5. Open the homepage with a cache-busting URL https://rafeemusabbir.github.io/?v=2.1 and hard-refresh. Select People, Data, Mobility, AI, Policy and Systems. Verify contextual links and pause/resume. Check mobile navigation, light/dark preference and other pages.

## Browser upload alternative
Upload the three assets first via https://github.com/rafeemusabbir/rafeemusabbir.github.io/upload/main/assets and commit; then upload `index.html` to https://github.com/rafeemusabbir/rafeemusabbir.github.io/upload/main and commit. This avoids a transient homepage with missing assets. Do not upload the ZIP or its enclosing directory. If GitHub's upload UI rejects replacement, edit/replace the existing index file or use GitHub Desktop. Keep `.nojekyll` and the existing v2.0 directories.

## Full release
If v2.0 is missing or you want the updated tests and release documentation, use `Portfolio_v2.1_GitHub_Pages.zip`. Extract and merge its contents at repository root, preserving `.github`, `.nojekyll`, directories and `.git` history. Review all changes before committing; don't overwrite unrelated live edits. Original v1.0 remains archived and 23 current non-home pages remain unchanged from delivered v2.0. The package does not contain a verified snapshot of any live edits made since v2.0.

## Rollback
Revert the v2.1 commit(s), or restore the previous root index.html from Git history. The original v2.0 package is retained separately. Do not force-push.

## Testing
`python -m pip install playwright==1.57.0`, `python -m playwright install chromium`, `python tests/test_site.py`. The included local test results use isolated Chromium rendering because direct HTTP navigation was blocked. Normal HTTP mode in CI remains the intended deployment-level regression check. Actual GitHub Pages publishing, storage across real routes, CSP delivery, physical-device testing, Safari and Lighthouse remain unverified.
