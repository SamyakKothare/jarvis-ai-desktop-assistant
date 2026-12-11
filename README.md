# JARVIS — Personal AI Desktop Assistant

![JARVIS project cover](<img width="1672" height="941" alt="jarvis-cover-art" src="https://github.com/user-attachments/assets/60c13a6a-0c1f-4319-b99d-b81e2a95ea50" />
)

A modular, voice-controlled desktop assistant for Windows, combining push-to-talk interaction, speech recognition, text-to-speech, agentic tool use, local project context, and a visual workspace.

> **Project status:** The GitHub repository has been created. The source code has not yet been imported from the developer's Windows machine. Features below describe the current local project and will be reconciled against the audited source tree before a release.

## Demo

**Video demo:** Coming soon.

A real demonstration should show the running desktop application: startup, Home-key push-to-talk, spoken response, one safe tool operation, and the visual interface. A browser-hosted website can present the project, but it cannot reproduce the full desktop assistant.

## Current project components

| Component | Role |
|---|---|
| Backtalk | Voice interface and agent integration |
| AI Visualizer | Visual assistant interface |
| BareHands | Visual workspace / glass-board component |
| Fullstack Agent | Startup and integration layer |
| AI Memory Vault | Assistant memory-vault setup/templates; private user vault excluded |
| OmniRoute | Local model gateway |
| Kilo Free combo | Current configured AI route |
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

These are local test results, not a guarantee that installation works on a clean machine. Reproducible installation instructions and a recorded demo are still pending.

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

AI Visualizer and BareHands provide visual/workspace components. AI Memory Vault provides the upstream setup/templates for a local vault.
A private Obsidian vault may provide local context; its personal notes are never part of this repository.
```

## Configuration notes

The current developer setup uses Windows, an OmniRoute gateway at `http://localhost:20128`, Home-key push-to-talk, Faster-Whisper `small.en`, Kokoro voice `bm_lewis`, and the OmniRoute model alias `jarvis-kilo`.

Your own configuration may differ. Never commit API tokens, passwords, local environment files, private recordings, personal notes, machine-specific configuration, or logs containing secrets.

## Planned repository structure

```text
.
├── backtalk/
├── ai-visualizer/
├── barehands/
├── fullstack-agent/
├── ai-memory-vault/
├── docs/
│   ├── architecture/
│   └── demo/
├── config/
├── scripts/
├── .gitignore
└── README.md
```

This is the intended structure only. The actual source directories will be confirmed during the local import.

## Security before publishing

The source import must exclude at least:

- API keys, tokens, passwords, cookies, certificates, and `.env` files.
- The personal Obsidian vault and private notes.
- Voice recordings, transcripts, and personal logs.
- Local caches, downloaded model weights, installers, and temporary files.
- Machine-specific absolute paths and personal account identifiers.
- Third-party code or assets that cannot be redistributed.

If a credential has ever been committed, deleting it from the latest commit is not enough: revoke or rotate it.

## Roadmap

- [ ] Audit the local source tree and existing Git history.
- [ ] Import the reviewed application source.
- [ ] Add safe example configuration files.
- [ ] Document installation and startup on a clean Windows machine.
- [ ] Add an architecture diagram based on the actual source.
- [ ] Record and link a real demo video.
- [ ] Add genuine screenshots of the running application.
- [x] Add GNU Affero General Public License v3.0; preserve the individual component license notices.

## License

The AGPL-3.0 software components retain their original license notices; AI Memory Vault content is separately licensed under CC BY-SA 4.0. See [`LICENSE`](LICENSE), [`UPSTREAMS.md`](UPSTREAMS.md), and each component's own license file. This is an aggregate of separately licensed components; review the applicable terms before redistributing modifications.

## Disclaimer

Independent personal project; not affiliated with or endorsed by Marvel, OpenAI, Anthropic, Kilo, OmniRoute, or third-party dependency authors.
