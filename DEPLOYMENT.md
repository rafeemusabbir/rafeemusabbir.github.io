# Deploy v2.0 to your existing GitHub Pages repository

Repository: https://github.com/rafeemusabbir/rafeemusabbir.github.io
Public URL: https://rafeemusabbir.github.io/

## Recommended: GitHub Desktop on Windows (preserves nested/hidden folders)
1. In your existing repository, confirm the current site is on `main`. Check for uncommitted changes or additional files you want to preserve. Do not overwrite any unrelated custom work.
2. Install/open GitHub Desktop from https://desktop.github.com/ and sign in. Use File → Clone repository, choose `rafeemusabbir/rafeemusabbir.github.io`, and choose a local folder.
3. Extract this ZIP in a separate folder. Copy all extracted files and directories into the cloned repository root, including `.github` and `.nojekyll`. Do not copy the enclosing folder. Never replace or delete the `.git` directory. If Windows asks, replace the existing `index.html`, README and matching release files. The archive includes the exact prior delivered v1.0 files, but Git also retains your existing commit history.
4. In GitHub Desktop review the changed file list and check the public-facing content. Commit to `main` with summary `Portfolio v2.0 – Research & Engineering Studio`, then click Push origin.
5. In GitHub: Settings → Pages. Keep Source = Deploy from a branch, Branch = `main`, Folder = `/ (root)`. Enforce HTTPS when available. Do not change to GitHub Actions deployment: the included workflow is a separate quality check, not the publisher.
6. Open Actions and check the Pages build/deployment and the Portfolio quality checks. Check the deployed site on desktop and phone. A successful quality check is not a substitute for confirming the Pages deployment.
7. Confirm links: `/`, `/projects/`, `/research/`, `/publications/`, `/lab/`, `/atlas/`, `/archive/v1.0/`. In the lab test inputs and CSV; in the atlas select Sacramento. Verify light/dark mode and the menu on mobile. Request indexing via Google Search Console after review.

## Browser-only alternative
Extract the ZIP, open https://github.com/rafeemusabbir/rafeemusabbir.github.io/upload/main, drag the extracted **contents**, preserving directories, and commit. GitHub's browser upload may omit hidden directories or files; verify `.nojekyll` remains in the repository, the subdirectories are correct, and use GitHub Desktop if `.github/workflows` is missing. Never upload only the ZIP. The site itself needs no Actions workflow to publish with branch deployment.

## Rollback
Your previous Git commit remains in history. Use GitHub Desktop's revert-commit workflow to revert the v2.0 commit if necessary; do not force push or erase history. The exact previous delivered package is also accessible at https://rafeemusabbir.github.io/archive/v1.0/ after deployment. If the existing public repo had edits not present in the delivered v1 ZIP, use the prior Git commit for an exact live rollback.
