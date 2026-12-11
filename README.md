# JARVIS — Personal AI Desktop Assistant

![JARVIS project cover](docs/assets/jarvis-cover-art.png)

A modular, voice-controlled desktop assistant for Windows, combining push-to-talk interaction, speech recognition, text-to-speech, agentic tool use, local project context, and a visual workspace.

> **Project status:** The public repository contains the reviewed source snapshot for the five included components, project documentation, and a GitHub Pages showcase. The personal Obsidian vault and private local configuration are excluded. Installation on a clean Windows machine has not yet been independently verified.

## Demo

**Video demonstration:** [Watch the JARVIS demo on Google Drive](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing).

The video is also embedded in the [JARVIS project showcase](https://samyakkothare.github.io/jarvis-ai-desktop-assistant/).

The showcase presents the project; it does not host or execute the Windows desktop assistant. The Drive video must remain shared as **Anyone with the link — Viewer** for public visitors to watch it.

## Project components

| Component | Role |
|---|---|
| Backtalk | Voice interface and agent integration |
| AI Visualizer | Visual assistant interface |
| BareHands | Visual workspace / glass-board component |
| Fullstack Agent | Startup and integration layer |
| AI Memory Vault | Assistant memory-vault setup/templates; private user vault excluded |
| OmniRoute | Local model gateway |
| Kilo Free combo | Configured AI route in the developer's local setup |
| Faster-Whisper | Speech recognition |
| Kokoro | Text-to-speech |
| Obsidian | Optional local memory/context integration; personal vault is not included |

## Verified local tests

The developer has tested the following on their Windows machine:

- Claude Code returned the exact test response through the `jarvis-kilo` model alias.
- OmniRoute request logs showed a successful request through the `jarvis-kilo` combo to Kilo Free / Kilo Auto Free.
- Claude Code successfully read the first heading of the developer's local assistant instruction file.
- Backtalk's `gateway.model` and `gateway.deep_model` were changed to `jarvis-kilo`.
- Windows user-level `ANTHROPIC_MODEL` was changed to `jarvis-kilo`.
- The developer reported successful voice interaction after this change.

These are local test results, not a guarantee that installation works on a clean machine.

## Repository structure

```text
.
├── ai-memory-vault/
├── ai-visualizer/
├── backtalk/
├── barehands/
├── fullstack-agent/
├── docs/
│   ├── assets/
│   └── index.html
├── scripts/
│   └── setup_obsidian_vault.py
├── .github/
│   └── workflows/
│       └── pages.yml
├── .gitignore
├── LICENSE
├── PUBLISH-GUIDE.md
├── SECURITY.md
├── UPSTREAMS.md
└── README.md
```

## Architecture (high level)

```text
Microphone
   |
   v
Backtalk (push-to-talk)
   |-- Faster-Whisper (speech-to-text)
   |-- Agent / tool integration
   |       |
   |       v
   |   OmniRoute (local gateway)
   |       |
   |       v
   |   Kilo Free model combo
   |
   v
Kokoro (text-to-speech)

AI Visualizer and BareHands provide visual/workspace components. AI Memory Vault provides upstream setup/templates for a local vault.
A private Obsidian vault may provide local context; its personal notes are never part of this repository.
```

## Configuration notes

The current developer setup uses Windows, an OmniRoute gateway at `http://localhost:20128`, Home-key push-to-talk, Faster-Whisper `small.en`, Kokoro voice `bm_lewis`, and the OmniRoute model alias `jarvis-kilo`.

Your own configuration may differ. Never commit API tokens, passwords, local environment files, private recordings, personal notes, machine-specific configuration, or logs containing secrets.

## Security and privacy

The published repository intentionally excludes the developer's personal Obsidian vault and private local worktree/settings. Before future commits, inspect the staged file list and scan for secrets. Do not publish API keys, tokens, passwords, cookies, certificates, `.env` files, private recordings, personal notes, local caches, downloaded model weights, installers, or machine-specific configuration.

If a credential has ever been committed, deleting it from the latest commit is not enough: revoke or rotate it.

## Roadmap

- [x] Audit the local source tree and review files for publication.
- [x] Import the reviewed component source into the public repository.
- [ ] Add and verify safe example configuration files.
- [ ] Document installation and startup on a clean Windows machine.
- [ ] Add an architecture diagram based on the actual source.
- [x] Record and link a real demo video.
- [ ] Add genuine screenshots of the running application.
- [x] Add GNU Affero General Public License v3.0; preserve the individual component license notices.

## License

The AGPL-3.0 software components retain their original license notices; AI Memory Vault content is separately licensed under CC BY-SA 4.0. See [`LICENSE`](LICENSE), [`UPSTREAMS.md`](UPSTREAMS.md), and each component's own license file. This is an aggregate of separately licensed components; review the applicable terms before redistributing modifications.

## Disclaimer

Independent personal project; not affiliated with or endorsed by Marvel, OpenAI, Anthropic, Kilo, OmniRoute, or third-party dependency authors.
