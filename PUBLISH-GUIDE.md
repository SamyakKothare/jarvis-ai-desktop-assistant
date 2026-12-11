# Publishing the local JARVIS source

The public repository currently contains project documentation only. The actual application source lives in the developer's local project directory. Set `$sourceRoot` below to that directory.

## 1. Inspect before staging

Open PowerShell. Do not copy the personal Obsidian vault or any local credential/config directories into the repository.

```powershell
$sourceRoot = "C:\Path\To\my-agent"
Set-Location $sourceRoot
git status --short
git remote -v
git branch --show-current
```

If this is already a Git repository, preserve its history and inspect its existing remotes before changing anything. Do not overwrite an existing origin blindly.

## 2. Check the private directories

At minimum, exclude the canonical personal vault:

```powershell
git check-ignore -v "<PRIVATE_VAULT_FOLDER>"
```

The repository-level `.gitignore` should exclude credentials, private memory, logs, model weights, caches, recordings, and environment files. Review local configuration files manually; filenames alone cannot prove that they contain no secrets.

## 3. Scan before adding

Run a secret scanner appropriate for your environment (for example, Gitleaks) and inspect the results. Do not paste secret values into chat or commit them. Rotate any credential that may already have been exposed.

Review the staged file list before every commit:

```powershell
git add -N .
git status --short
```

Do not run `git add .` until every listed path has been reviewed. Add only intended source directories and safe documentation/assets.

## 4. Connect this repository

The portfolio repository is:

```text
https://github.com/SamyakKothare/jarvis-ai-desktop-assistant
```

First inspect whether this local project already has an `origin`. If it does, preserve it and add the new destination with a distinct remote name:

```powershell
git remote add portfolio https://github.com/SamyakKothare/jarvis-ai-desktop-assistant.git
```

If `portfolio` already exists, inspect it rather than replacing it.

After committing only reviewed files, push the intended branch:

```powershell
git push -u portfolio HEAD:main
```

Do not force-push. If the remote has a README commit already, fetch and integrate it first.

## 5. GitHub Pages

After the source and landing page have been reviewed, open repository **Settings → Pages** and configure deployment from the `main` branch, `/docs` folder. The intended site URL is:

```text
https://samyakkothare.github.io/jarvis-ai-desktop-assistant/
```

The page is only a static project showcase. It does not host or execute the Windows desktop assistant.

## 6. Demo recording

Record a short real demonstration showing:
1. Starting the desktop assistant.
2. Home-key push-to-talk.
3. A spoken question and Jarvis's audio response.
4. One safe, non-destructive file/tool action.
5. The visual interface.

Before publishing, trim any windows, notification banners, usernames, private documents, tokens, or personal recordings from the video. Upload the reviewed video to a public video platform and add its URL to the README and showcase page.
