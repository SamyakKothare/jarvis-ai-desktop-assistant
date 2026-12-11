# Maintaining the JARVIS GitHub showcase

The public repository already contains the reviewed source snapshot and the GitHub Pages showcase:

https://github.com/SamyakKothare/jarvis-ai-desktop-assistant

The original local project at `D:\my-agent` was kept separate. Publishing was performed from a separate staging clone at `D:\JARVIS-GitHub-Staging`; do not treat the original project folders as the publishing workspace.

## 1. Preserve private material

Never add the personal Obsidian vault (including `Sam's Memory`), private notes, local `.claude` worktree/settings, credentials, `.env` files, API tokens, cookies, personal recordings, logs containing secrets, model weights, caches, or installers.

Before staging any future change, inspect the exact files:

```powershell
git status --short
git diff --stat
git diff
git diff --cached --name-only
```

Use a secret scanner such as Gitleaks and inspect the results. A filename scan alone cannot prove that a file is safe. If a credential may have been committed, revoke or rotate it; deleting it in a later commit is not sufficient.

## 2. Make future source changes safely

Work from the separate publishing clone, not the original local project or the upstream component clones. Review upstream license and attribution requirements before copying or redistributing any third-party changes.

Stage only the intended paths. Avoid blindly running `git add .`. Review the staged diff and run:

```powershell
git diff --cached --check
git diff --cached --stat
git status --short
```

Commit and push to `main` only after reviewing the staged contents. Do not force-push or overwrite upstream component remotes.

## 3. GitHub Pages deployment

The showcase is deployed from the `docs/` folder using the workflow in `.github/workflows/pages.yml`. Changes to `docs/**` or the workflow on `main` trigger deployment automatically.

Published website:

https://samyakkothare.github.io/jarvis-ai-desktop-assistant/

This is a static project showcase, not a hosted copy of the Windows desktop application.

## 4. Updating the demo video

The current showcase embeds the demo from Google Drive. The file must be shared as **Anyone with the link — Viewer** for public visitors to play it.

Current video link:

https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view

The website embeds the Drive preview URL in `docs/index.html`. To replace the video, update both:
- The iframe `src` in `docs/index.html` to `https://drive.google.com/file/d/NEW_FILE_ID/preview`.
- The demo URL in the README to the corresponding Drive sharing URL.

Do not commit the raw video file into this repository; embedding the hosted video keeps the Git repository smaller.

## 5. Licensing

This repository aggregates separately licensed components. Preserve upstream copyright notices and each component's license file. The AGPL-3.0 components and the CC BY-SA 4.0 AI Memory Vault content have distinct terms; review `LICENSE` and `UPSTREAMS.md` before redistributing modifications.
