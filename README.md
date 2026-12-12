# JARVIS — Personal AI Desktop Assistant

![JARVIS project cover](docs/assets/jarvis-cover-art.png)

![Platform: Windows](https://img.shields.io/badge/platform-Windows-0078D6)
![Interface: voice-first](https://img.shields.io/badge/interface-voice--first-0B7285)
![Project status: local prototype](https://img.shields.io/badge/status-local%20prototype-orange)
![Licensing: mixed by component](https://img.shields.io/badge/licensing-mixed%20by%20component-6C63FF)

**JARVIS is a modular, voice-controlled desktop assistant for Windows.** Hold a key, speak, and a local speech pipeline passes your request to an AI agent; the response is streamed back and spoken through a local text-to-speech voice. The project brings together voice, model routing, visual companion interfaces, and memory-vault setup material.

This repository is an integration and project-assembly effort built around existing open-source components. It does **not** claim original authorship of the upstream Backtalk, AI Visualizer, BareHands, Fullstack Agent, or AI Memory Vault projects.

## Demo

[![JARVIS project cover — click to watch the recorded demo](docs/assets/jarvis-cover-art.png)](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing)

**[Watch the JARVIS demonstration on Google Drive](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing)** · [Open the project showcase](https://samyakkothare.github.io/jarvis-ai-desktop-assistant/)

The image above is the project's cover artwork, not a screenshot or a frame extracted from the recording. The Google Drive file must be shared as **Anyone with the link — Viewer** for public playback.

## What it does

- **Push-to-talk voice interaction:** Backtalk uses the Home key in the developer's local configuration.
- **Speech recognition:** Faster-Whisper `small.en` is the configured local speech-to-text model.
- **Agent session:** Backtalk uses the Claude Agent SDK to run a persistent agent session, stream responses, and connect spoken interaction with agent tools.
- **Gateway-routed model:** a Backtalk extension passes the configured Anthropic-compatible gateway URL, token, and model into the SDK-spawned process. The developer's local route uses OmniRoute and the `jarvis-kilo` alias.
- **Spoken responses:** Kokoro provides local text-to-speech; the configured voice is `bm_lewis`.
- **Companion interfaces:** AI Visualizer and BareHands provide optional visual/workspace components. Their operation and wiring depend on each component's configuration.
- **Memory setup material:** AI Memory Vault provides templates and setup documentation. The developer's personal Obsidian vault is not included.

## What I built vs. upstream

### My integration work — Samyak Kothare

The main custom engineering contribution in this repository is adapting Backtalk's agent startup/configuration path to work with a local OmniRoute gateway.

**1. Gateway environment propagation — `backtalk/backtalk/brain.py`**

- Added `_gateway_env(model)` to build the environment passed to the Claude Agent SDK subprocess.
- When the gateway is enabled, it reads the credential from the configured environment-variable name (default: `ANTHROPIC_AUTH_TOKEN`) at connection time.
- Passes `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, and `ANTHROPIC_MODEL` to the spawned process.
- Does not store the token value in the repository or configuration file.
- Fails immediately with a clear error when the gateway is enabled but its base URL or token is missing, rather than silently appearing to start against an unintended backend.

**2. Gateway model selection — `backtalk/backtalk/config.py`**

- Added an optional `gateway` configuration block.
- Added `gateway.model` and `gateway.deep_model` overrides.
- This addresses model-selection precedence: the SDK's explicit `options.model` is passed to the CLI as a model argument and can take precedence over `ANTHROPIC_MODEL` from the process environment. The configured gateway model therefore also needs to be selected in Backtalk's application configuration.

**3. Local integration and validation**

- Configured the local OmniRoute endpoint at `http://localhost:20128`.
- Configured the local model alias `jarvis-kilo` for both the normal and deep model slots.
- Tested a model response through the alias and checked the corresponding successful request in OmniRoute logs.
- Tested a local file-reading request.
- Reported successful voice interaction through Backtalk after the gateway configuration was applied.

**4. Repository and publishing work**

- Assembled the five upstream component source trees into one public repository while preserving the component folders and their license notices.
- Kept the original local project and upstream Git repositories separate from the publishing staging clone.
- Added a portable Obsidian vault-registration helper that requires an explicit `JARVIS_VAULT_PATH` instead of embedding a machine-specific private path.
- Added this project documentation, the static showcase, and the Pages deployment workflow.

### Upstream projects and attribution

The following are existing upstream projects, not software originally authored in this repository. Their upstream repositories are published under [Jared Rhodenzier's `jaredrhod` GitHub account](https://github.com/jaredrhod). Original copyright notices, component documentation, and license files are retained.

| Component | Role in this project | Upstream |
|---|---|---|
| Backtalk | Voice input/output and Claude Agent SDK session | [jaredrhod/backtalk](https://github.com/jaredrhod/backtalk) |
| AI Visualizer | Browser-based assistant faces driven by a signal bus | [jaredrhod/ai-visualizer](https://github.com/jaredrhod/ai-visualizer) |
| BareHands | Webcam-based hand-tracked workspace | [jaredrhod/barehands](https://github.com/jaredrhod/barehands) |
| Fullstack Agent | Setup/orchestration guides and component launcher | [jaredrhod/fullstack-agent](https://github.com/jaredrhod/fullstack-agent) |
| AI Memory Vault | Memory-vault documentation and templates | [jaredrhod/ai-memory-vault](https://github.com/jaredrhod/ai-memory-vault) |

See [UPSTREAMS.md](UPSTREAMS.md) for the component-by-component attribution and license summary. The upstream projects and their authors retain their original rights and notices.

## Architecture

```mermaid
flowchart TD
    U([User]) -->|Hold Home and speak| B[Backtalk voice interface]
    B -->|Audio input| STT[Faster-Whisper small.en]
    STT -->|Transcribed request| SDK[Claude Agent SDK / WarmBrain]
    SDK -->|ANTHROPIC_BASE_URL / TOKEN / MODEL| OR[OmniRoute local gateway]
    OR -->|Configured alias: jarvis-kilo| K[Kilo Free route]
    K -->|Model response| SDK
    SDK -->|Streamed response text| B
    B -->|Text-to-speech| TTS[Kokoro bm_lewis]
    TTS --> S([Speakers])

    B -. optional state signals .-> V[AI Visualizer]
    B -. optional workspace integration .-> H[BareHands]
    MV[AI Memory Vault templates] -. setup material .-> O[User's Obsidian vault]
    O -. private local context; not in this repo .-> A[Agent workspace]
```

**Scope note:** the diagram shows the intended high-level component relationships. Companion interfaces and memory/context wiring require local configuration. The developer's own memory vault is excluded from this public repository.

## Engineering challenges solved

### Environment variables do not automatically override an explicit SDK model

The SDK is configured with an explicit `options.model`. That model selection is passed to the CLI and can win over an environment-only model setting. The integration therefore applies the gateway's normal/deep model values in Backtalk's configuration loader and supplies the gateway environment at SDK startup.

### Avoiding silent fallback when gateway credentials are missing

An enabled gateway without a usable URL or token is a configuration error. `_gateway_env()` raises a clear `RuntimeError` instead of letting the voice process continue as though it had connected to the intended backend.

### Keeping secrets out of source control

The token is read from an environment variable when the session starts. The repository contains the variable name and configuration structure, not the credential value. Local runtime configuration and personal memory remain outside the published source.

## Local configuration reference

The developer's tested local setup used:

| Setting | Value |
|---|---|
| Operating system | Windows |
| Push-to-talk key | `home` |
| Speech recognition | Faster-Whisper `small.en` |
| STT compute | `auto` device, `int8` compute |
| Speech output | Kokoro `bm_lewis` |
| Gateway | `http://localhost:20128` |
| Model alias | `jarvis-kilo` |
| Credential variable name | `ANTHROPIC_AUTH_TOKEN` |

The following is an **illustrative local configuration fragment**, not a complete installation file. Replace the agent directory with your own path and keep the token outside JSON and source control:

```json
{
  "agent_dir": "<path-to-your-agent-folder>",
  "name": "JARVIS",
  "ptt_key": "home",
  "voice": "bm_lewis",
  "stt_model": "small.en",
  "gateway": {
    "enabled": true,
    "base_url": "http://localhost:20128",
    "model": "jarvis-kilo",
    "deep_model": "jarvis-kilo",
    "auth_token_env": "ANTHROPIC_AUTH_TOKEN"
  }
}
```

Set `ANTHROPIC_AUTH_TOKEN` in your local Windows environment or launch environment. Do not put its value in `backtalk.json`, commit it, or share it in screenshots.

## Getting started and current limitations

This repository is a combined source snapshot and showcase, **not yet a verified one-command installer for a clean Windows machine**.

For setup details, start with the component guides:

- [Fullstack Agent setup guide](fullstack-agent/fullstack-agent.md)
- [Backtalk installation and Windows notes](backtalk/README.md)
- [AI Visualizer guide](ai-visualizer/README.md)
- [BareHands guide](barehands/README.md)
- [AI Memory Vault guide](ai-memory-vault/README.md)

After the components and their dependencies/configuration have been set up, the bundled Windows launcher is `fullstack-agent/start.bat`. Its `voice` argument starts the voice and face path without the BareHands window:

```powershell
.\fullstack-agent\start.bat voice
```

This launcher expects the component dependencies and local configuration to be ready; it is not a substitute for the setup guides. A clean-machine installation has not yet been independently tested.

### Manual checks completed on the developer's machine

- A Claude Code request returned the expected test response using the `jarvis-kilo` alias.
- OmniRoute logs showed a successful request through the configured Kilo Free / Kilo Auto Free route.
- A local file-reading test succeeded.
- Backtalk's normal and deep model configuration were set to `jarvis-kilo`.
- The developer reported successful voice interaction after the gateway changes.

These are manual local checks, not an automated test suite or a guarantee that every optional component works on every machine. The availability and terms of third-party free model routes can also change.

### Screenshots

Genuine screenshots of the running application are still to be added. The cover art at the top is project artwork, not a screenshot.

<!-- Add genuine, redacted screenshots when available. Suggested paths:
     docs/assets/screenshots/01-voice-interface.png
     docs/assets/screenshots/02-visualizer.png
     docs/assets/screenshots/03-barehands-workspace.png
-->

- [ ] Voice interface screenshot
- [ ] AI Visualizer screenshot
- [ ] BareHands workspace screenshot (only if demonstrated in the developer's setup)

## Repository layout

```text
.
├── ai-memory-vault/          # Upstream memory templates and documentation
├── ai-visualizer/            # Upstream visualizer component
├── backtalk/                 # Upstream voice component + gateway integration
├── barehands/                # Upstream hand-tracked workspace
├── fullstack-agent/          # Upstream setup and launcher component
├── docs/
│   ├── assets/
│   │   └── jarvis-cover-art.png
│   └── index.html            # GitHub Pages showcase
├── scripts/
│   └── setup_obsidian_vault.py
├── .github/workflows/
│   └── pages.yml
├── LICENSE
├── SECURITY.md
├── UPSTREAMS.md
├── PUBLISH-GUIDE.md
└── README.md
```

## Security and privacy

The public repository intentionally excludes the developer's personal Obsidian vault (`Sam's Memory`), local `.claude` worktree/settings, private notes, local credentials, and runtime backups.

Before publishing future changes:

- Review the exact staged file list and diff.
- Scan for secrets; a filename check alone is insufficient.
- Never commit API keys, tokens, passwords, cookies, certificates, `.env` files, personal recordings, private notes, unredacted logs, model weights, caches, or installers.
- Keep local runtime configuration separate from tracked example configuration.
- Rotate any credential that may have been exposed; deleting it in a later commit does not make it safe.

See [SECURITY.md](SECURITY.md) and [PUBLISH-GUIDE.md](PUBLISH-GUIDE.md).

## Licensing

This repository is an **aggregate of separately licensed upstream components**. It does not relicense all included material under one blanket license.

- Backtalk, AI Visualizer, BareHands, and Fullstack Agent declare **GNU AGPL-3.0-or-later** upstream.
- AI Memory Vault declares **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**.
- Original component license files and copyright notices are retained.
- The modified Backtalk files carry separate modification notices identifying the changes and date.

See [LICENSE](LICENSE), [UPSTREAMS.md](UPSTREAMS.md), and the individual component license files. Review the applicable terms before redistributing modifications.

## Roadmap

- [x] Assemble the reviewed upstream component source snapshot.
- [x] Add the OmniRoute gateway environment and model-configuration integration to Backtalk.
- [x] Test the configured model route and voice interaction on the developer's machine.
- [x] Publish the repository and deploy the GitHub Pages showcase.
- [x] Embed the Google Drive demonstration.
- [ ] Add genuine screenshots of the running application.
- [ ] Verify the Drive video from a signed-out/public visitor view.
- [ ] Document a reproducible clean-Windows installation.
- [ ] Add repeatable automated or scripted integration checks.

## Links

- **Source repository:** [SamyakKothare/jarvis-ai-desktop-assistant](https://github.com/SamyakKothare/jarvis-ai-desktop-assistant)
- **Project showcase:** [GitHub Pages](https://samyakkothare.github.io/jarvis-ai-desktop-assistant/)
- **Demo video:** [Google Drive](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing)

---

Independent personal project. JARVIS is not affiliated with or endorsed by Marvel, Anthropic, OpenAI, Kilo, OmniRoute, or the upstream component authors.
