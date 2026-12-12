# JARVIS | Personal AI Desktop Assistant

![JARVIS project cover](docs/assets/jarvis-cover-art.png)

![Platform: Windows](https://img.shields.io/badge/platform-Windows-0078D6)
![Interface: voice-first](https://img.shields.io/badge/interface-voice--first-0B7285)
![Project status: local prototype](https://img.shields.io/badge/status-local%20prototype-orange)
![Licensing: mixed by component](https://img.shields.io/badge/licensing-mixed%20by%20component-6C63FF)

**JARVIS is my integration of Jared Rhodenizer's open-source voice-agent stack, using a zero-cost model route through Kilo's free tier. I patched Backtalk to send its Claude Agent SDK session through a local OmniRoute gateway. Speech recognition and text-to-speech run locally; model inference is hosted.** Free-model availability, limits, provider routing, and terms can change.

This repository is an integration and project-assembly effort built around existing open-source components. It does **not** claim original authorship of the upstream Backtalk, AI Visualizer, BareHands, Fullstack Agent, or AI Memory Vault projects.

## What I built vs. upstream

### My contribution

- I patched Backtalk's configuration and agent startup code to route the Claude Code CLI subprocess through my local OmniRoute gateway.
- I configured and manually tested my own OmniRoute model route, using the local alias `jarvis-kilo` and Kilo's free-model route.
- I assembled the reviewed upstream source snapshots, added a portable Obsidian setup helper, and prepared the repository documentation and GitHub Pages showcase.

The patch is deliberately small and limited to two upstream Backtalk files.

**Gateway environment propagation** in `backtalk/backtalk/brain.py`:

- I added `_gateway_env(model)` to prepare the environment for the Claude Code CLI process spawned by the Claude Agent SDK.
- When the gateway is enabled, the helper reads the token at connection time from the environment variable named by `gateway.auth_token_env`. The default name is `ANTHROPIC_AUTH_TOKEN`.
- It passes `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, and `ANTHROPIC_MODEL` through `ClaudeAgentOptions(env=...)`.
- The token value is not stored in the repository or in the example configuration.
- If the gateway is enabled but its base URL or token is missing, the helper raises `RuntimeError` instead of silently starting as though the intended gateway were available.

**Gateway model selection** in `backtalk/backtalk/config.py`:

- I added an optional `gateway` configuration block.
- When enabled, `gateway.model` and `gateway.deep_model` override Backtalk's normal and deep model selections.
- This configuration-level override is the decisive model-selection fix. The SDK passes `options.model` to the CLI as `--model`, and Claude Code gives the startup `--model` argument higher priority than `ANTHROPIC_MODEL`.
- The `ANTHROPIC_MODEL` value also passed by `_gateway_env()` matches the selected model. It is consistent redundancy, not the decisive override.
- `ANTHROPIC_BASE_URL` controls where requests are sent; it does not select which model answers them.

See the official [Claude Code model configuration documentation](https://code.claude.com/docs/en/model-config) for model-selection precedence and gateway behavior.

### Upstream projects and attribution

The following components are existing projects maintained by [Jared Rhodenizer](https://github.com/jaredrhod). I retain their source files, original copyright notices, component documentation, and license files. I do not claim to have created these projects.

| Component | Role in my setup | Upstream repository |
|---|---|---|
| Backtalk | Voice input/output and Claude Agent SDK session | [jaredrhod/backtalk](https://github.com/jaredrhod/backtalk) |
| AI Visualizer | Browser-based assistant faces driven by a file-based signal bus | [jaredrhod/ai-visualizer](https://github.com/jaredrhod/ai-visualizer) |
| BareHands | Webcam-based hand-tracked workspace | [jaredrhod/barehands](https://github.com/jaredrhod/barehands) |
| Fullstack Agent | Setup/orchestration guides and component launcher | [jaredrhod/fullstack-agent](https://github.com/jaredrhod/fullstack-agent) |
| AI Memory Vault | Memory-vault documentation and templates | [jaredrhod/ai-memory-vault](https://github.com/jaredrhod/ai-memory-vault) |

See [UPSTREAMS.md](UPSTREAMS.md) for snapshot provenance, modification notices, and component licensing notes.

### Third-party dependencies and services

I use or document the following third-party software and services. The table identifies the published license or terms for each referenced project/service. It is a source-level reference, not a complete audit of transitive packages, downloaded model weights, or every provider behind a hosted route.

| Dependency or service | Purpose | Project link | License |
|---|---|---|---|
| Claude Code CLI | Agent runtime launched by the SDK | [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance) | Proprietary software; Anthropic Terms of Service apply |
| Claude Agent SDK for Python | Python integration library | [SDK repository](https://github.com/anthropics/claude-agent-sdk-python) · [MIT license](https://github.com/anthropics/claude-agent-sdk-python/blob/main/LICENSE) | MIT |
| OmniRoute | Local multi-provider model gateway | [OmniRoute](https://github.com/cheaper-inference/OmniRoute) · [MIT license](https://github.com/cheaper-inference/OmniRoute/blob/main/LICENSE) | MIT |
| Kilo Gateway | Hosted model inference and free-model routing | [Gateway documentation](https://kilo.ai/docs/gateway/models-and-providers) | Hosted service; Kilo and underlying provider terms apply |
| Faster-Whisper | Local speech recognition | [Project](https://github.com/SYSTRAN/faster-whisper) · [MIT license](https://github.com/SYSTRAN/faster-whisper/blob/master/LICENSE) | MIT |
| Kokoro | Local text-to-speech package | [Project](https://github.com/hexgrad/kokoro) · [Apache-2.0 license](https://github.com/hexgrad/kokoro/blob/main/LICENSE) | Apache-2.0 for the package; verify separate model-asset terms |
| MediaPipe | Hand tracking used by BareHands | [Project](https://github.com/google-ai-edge/mediapipe) · [Apache-2.0 license](https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE) | Apache-2.0 |
| three.js | 3D rendering used by BareHands | [Project](https://github.com/mrdoob/three.js) · [MIT license](https://github.com/mrdoob/three.js/blob/dev/LICENSE) | MIT |
| Obsidian (optional) | Local notes and memory-vault interface | [Obsidian](https://obsidian.md/) · [Terms of Service](https://obsidian.md/terms) | Proprietary software; governed by Obsidian terms |

BareHands' own README credits Google MediaPipe and three.js. For hosted model inference, the terms of the selected Kilo route and its underlying provider also apply.

## Demo

**[Watch my JARVIS demonstration on Google Drive](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing)** · [Open the project showcase](https://samyakkothare.github.io/jarvis-ai-desktop-assistant/)

The cover image at the top of this README is project artwork, not a screenshot or a frame from the recording. The Drive video must be shared as **Anyone with the link - Viewer** for public playback.


- [ ] Add a real screenshot or GIF of the running JARVIS voice interface.
- [ ] Add a real AI Visualizer screenshot, if available.
- [ ] Add a BareHands screenshot only if I have demonstrated that component in my own setup.

## Architecture

```mermaid
flowchart TD
    U([User holds Home and speaks]) --> B[Backtalk ears and mouth]
    B --> STT[Faster-Whisper local STT]
    STT --> WB[WarmBrain in Claude Agent SDK]
    WB -->|Spawns process and passes env| CLI[Claude Code CLI subprocess]
    CLI -->|Request with configured model alias| OR[OmniRoute localhost 20128]
    OR -->|Routes selected combo| K[Kilo hosted free-model route]
    K -->|Model response| OR
    OR --> CLI
    CLI -->|Stream events| WB
    WB -->|Completed sentences as they arrive| B
    B --> TTS[Kokoro local TTS]
    TTS --> S([Speakers])

    CLI -->|Tool request| GATE[Backtalk spoken permission gate]
    GATE -->|Approved| TOOLS[Agent tools in dedicated agent_dir]
    TOOLS -->|Tool result| CLI
    GATE -->|Denied or timed out| CLI

    DIR[Dedicated agent_dir with CLAUDE.md] -->|CLAUDE.md defines identity| WB
    B -. signals_dir file bus .-> V[AI Visualizer]
    B -. barehands_state_dir state files .-> R[BareHands ring]
    TOOLS -. agent scripts drive board .-> BH[BareHands board]
    MVT[AI Memory Vault templates] -. optional setup .-> OV[Optional Obsidian vault]
    OV -. accessible only through extra_dirs .-> WB
```

Solid arrows show the main voice and agent request path. Dotted arrows show optional, configuration-dependent integrations. The Claude Agent SDK spawns the Claude Code CLI subprocess; the CLI sends inference requests to OmniRoute. The SDK does not call OmniRoute directly. The BareHands board is driven by agent scripts; the `barehands_state_dir` connection is for its state-driven ring.

## Engineering challenges I addressed

### Model selection and environment-variable precedence

The Claude Agent SDK spawns the Claude Code CLI as a subprocess. Backtalk passes the environment supplied in `ClaudeAgentOptions(env=...)` to that child process. The child CLI then sends inference requests to the configured gateway.

Claude Code's documented priority order puts a startup `--model` argument above the `ANTHROPIC_MODEL` environment variable. Since the SDK receives `options.model` and passes it to the CLI, changing only `ANTHROPIC_MODEL` was not sufficient.

The decisive change is in `config.load()`: when the gateway is enabled, it assigns `gateway.model` and `gateway.deep_model` to Backtalk's actual model configuration. That means the SDK receives the gateway alias as its explicit model. `_gateway_env()` also sets `ANTHROPIC_MODEL` to the same value for consistency. The base URL determines the destination, not the model selection. See [Claude Code model configuration](https://code.claude.com/docs/en/model-config).

### Fail-fast gateway configuration

An enabled gateway without a base URL or token is a configuration error. I made `_gateway_env()` raise a clear `RuntimeError` in that case. This prevents a missing setting from being mistaken for a successful connection to the intended route.

### Token handling

The token is an **OmniRoute endpoint key**, not an Anthropic API key. Backtalk reads it from the environment variable named by `gateway.auth_token_env` at connection time. I do not store the token value in the repository or configuration examples.

### Free hosted inference and privacy

My tested alias, `jarvis-kilo`, is a local OmniRoute configuration. It is not a universal alias supplied by this repository. Anyone reproducing the setup must configure their own OmniRoute provider/combo and use that combo's exact model name.

Kilo's free-model lineup changes, and the current documentation describes a limit of 200 free-model requests per hour per IP. Kilo also warns that Auto Free may route prompts and outputs to providers that log them and use them to improve their services. I therefore do not treat this route as suitable for confidential or personal data. Check the current [Kilo free-model guidance](https://kilo.ai/docs/getting-started/using-kilo-for-free), [model catalog](https://kilo.ai/docs/gateway/models-and-providers), and [rate-limit documentation](https://kilo.ai/docs/gateway/usage-and-billing) before relying on it.

## Quick start and current limitations

This repository is a combined source snapshot and project showcase. It is **not yet a verified one-command installer for a clean Windows machine**.

### Prerequisites

- Windows 11 is the only environment I have tested.
- Install `uv` and make sure it is available on the PowerShell `PATH`.
- Have a working microphone and an internet connection. The voice runtime uses local speech and TTS models, but model inference is hosted through the configured gateway.
- For BareHands only, have a webcam and Chrome. BareHands loads MediaPipe and three.js from CDNs, so the first use needs internet access.
- Complete the component setup guides and create your own untracked Backtalk configuration before launching.

### Configure your own gateway

The alias `jarvis-kilo` belongs to my local OmniRoute setup. Create your own provider/combo in OmniRoute and substitute its exact model alias. Do not assume my alias or a particular Kilo model is available to you.

In your local Backtalk configuration, use a dedicated agent folder and your own gateway values. Do not use `~` for `agent_dir`; that defaults to the whole home folder. Keep the endpoint key out of JSON files and source control.

Example configuration fragment:

```json
{
  "agent_dir": "C:/path/to/a/dedicated-agent-folder",
  "name": "JARVIS",
  "ptt_key": "home",
  "voice": "bm_lewis",
  "stt_model": "small.en",
  "gateway": {
    "enabled": true,
    "base_url": "http://localhost:20128",
    "model": "your-own-OmniRoute-combo-alias",
    "deep_model": "your-own-OmniRoute-combo-alias",
    "auth_token_env": "ANTHROPIC_AUTH_TOKEN"
  }
}
```

In the PowerShell session used to launch JARVIS, set the environment variable to your **OmniRoute endpoint key**:

```powershell
$env:ANTHROPIC_AUTH_TOKEN = "<your-OmniRoute-endpoint-key>"
```

This sets the variable for that PowerShell process and its child processes. Do not replace the placeholder with a real token in a tracked file, screenshot, issue, or chat message.

### Launch the voice and face

After completing the component setup guides and configuring Backtalk, run this from the repository root:

```powershell
.\fullstack-agent\start.bat voice
```

The `voice` option starts Backtalk and the AI Visualizer face. It does not start the BareHands board. The batch file runs `uv sync --inexact` itself before launching `uv run python -m backtalk.main`. The first run may download a few hundred MB of packages. You still need to install `uv` beforehand.

The default launcher without the `voice` argument also attempts to start BareHands when its folder is present. BareHands needs a webcam and Chrome.

For detailed setup, read the [Fullstack Agent setup guide](fullstack-agent/fullstack-agent.md), [Backtalk guide](backtalk/README.md), [AI Visualizer guide](ai-visualizer/README.md), [BareHands guide](barehands/README.md), and [AI Memory Vault guide](ai-memory-vault/README.md).

### Known limitations

- I have tested the setup on Windows 11 only.
- I have not verified a clean-machine installation.
- There is no automated integration test suite yet.
- Kilo's free models have request limits, provider-specific terms, and a changing lineup. A free route is not a guarantee of permanent availability or privacy.
- Claude Code may assume a default context window for an unrecognized model alias such as `jarvis-kilo`. If the assumed context window does not match the routed model, review `CLAUDE_CODE_AUTO_COMPACT_WINDOW` and `CLAUDE_CODE_MAX_CONTEXT_TOKENS` as tuning options. See [Claude Code model configuration](https://code.claude.com/docs/en/model-config).
- I verified that the Google Drive demo link opens in a private browser tab without signing in.
- The local alias and OmniRoute combo described here are mine. Other users must configure their own route and inspect OmniRoute logs to confirm the model name and cost for each request.

### Manual checks completed

Manually verified on Windows 11: model round-trip via the alias, matching OmniRoute log entry, local file read, and a spoken voice turn. No automated tests yet.

## Configuration and safety

Backtalk gives the AI agent access to tools on the machine. The exact files and actions it can reach depend on `agent_dir`, `extra_dirs`, the installed tools, and the permission mode.

- The default `permission_mode` is `ask`. Gated actions are described aloud and require an exact affirmative response. Other responses deny the action, and silence for about 75 seconds also denies it.
- `bypassPermissions` auto-approves tool actions. I discourage using it for normal operation.
- Set `agent_dir` to a dedicated project/agent folder. Never leave it as `~`, which means the entire home directory.
- Review every entry in `extra_dirs`. Each one gives the agent additional folder access.
- Kilo Auto Free may route prompts and outputs to providers that log them and use them to improve services. Do not point the agent at private folders or send personal, confidential, or sensitive material through this route.
- Verify each request in OmniRoute logs and check the selected model and cost. Do not assume that every model in a changing free catalog has identical terms.

## Repository layout

```text
.
├── ai-memory-vault/          # Upstream memory-vault templates and documentation
├── ai-visualizer/            # Upstream visualizer component
├── backtalk/                 # Upstream voice component and gateway patch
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
├── PUBLISH-GUIDE.md
├── SECURITY.md
├── UPSTREAMS.md
└── README.md
```

## Security and privacy

I intentionally excluded private personal notes, local credentials, private runtime configuration, and unredacted local logs from this repository.

Before publishing future changes:

- Review the exact staged file list and diff.
- Scan for secrets; a filename check alone is insufficient.
- Never commit API keys, tokens, passwords, cookies, certificates, `.env` files, personal recordings, private notes, unredacted logs, model weights, caches, or installers.
- Keep local runtime configuration separate from tracked example configuration.
- Rotate any credential that may have been exposed; deleting it in a later commit does not make it safe.

See [SECURITY.md](SECURITY.md) and [PUBLISH-GUIDE.md](PUBLISH-GUIDE.md).

## Licensing

This repository aggregates separately licensed upstream components. The root [LICENSE](LICENSE) file contains the GNU Affero General Public License version 3 text. I release my project-authored files in `scripts/`, `docs/`, `.github/workflows/`, and project documentation including `README.md`, `UPSTREAMS.md`, `PUBLISH-GUIDE.md`, and `SECURITY.md` under **AGPL-3.0-or-later**. The portable helper also carries an SPDX identifier.

For upstream components, I retain the original notices and component license files:

- Backtalk, Fullstack Agent, and BareHands source notices I checked state **AGPL-3.0-or-later**.
- AI Visualizer's upstream README states **AGPL-3.0-or-later**; its retained LICENSE file contains the AGPL version 3 text.
- AI Memory Vault is separately licensed under **CC BY-SA 4.0**. The root AGPL license does not replace that license.

See [UPSTREAMS.md](UPSTREAMS.md) for snapshot provenance and modification details. Verify the license terms of third-party dependencies before redistribution.

## Roadmap

- [x] Assemble the reviewed upstream component source snapshots.
- [x] Add the OmniRoute gateway environment and model-configuration patch to Backtalk.
- [x] Manually verify a model round-trip, matching gateway log, local file read, and spoken voice turn on Windows 11.
- [x] Publish the repository and deploy the GitHub Pages showcase.
- [x] Link the Google Drive demonstration.
- [x] Verify that the Google Drive demo link opens in a private browser tab without signing in.
- [ ] Add genuine screenshots or a GIF of the running application.
- [ ] Confirm whether the cover artwork is AI-generated.
- [ ] Record upstream snapshot commit SHAs in UPSTREAMS.md.
- [x] Record the upstream README's AI Visualizer AGPL-3.0-or-later declaration.
- [x] Record published licenses/terms for the referenced third-party projects and services, with separate model-asset and provider terms noted.
- [ ] Confirm the original component folders contain no other unreviewed modifications.
- [ ] Document and test a reproducible clean-Windows installation.
- [ ] Add repeatable automated or scripted integration checks.

## Skills demonstrated

Async Python, Claude Agent SDK integration, LLM gateway routing, environment-based secret handling, open-source license attribution, GitHub Actions, and GitHub Pages.

## Contact

LinkedIn: TODO: add my LinkedIn profile URL.

## Links

- **Source repository:** [SamyakKothare/jarvis-ai-desktop-assistant](https://github.com/SamyakKothare/jarvis-ai-desktop-assistant)
- **Project showcase:** [GitHub Pages](https://samyakkothare.github.io/jarvis-ai-desktop-assistant/)
- **Demo video:** [Google Drive](https://drive.google.com/file/d/1p7QTSJ763MXlnxzNWfv6AL2U6NN8hEcu/view?usp=sharing)

---

Independent personal project. JARVIS is not affiliated with or endorsed by Marvel, Anthropic, OpenAI, Kilo, OmniRoute, or the upstream component authors.
