# Upstream components, provenance, and attribution

This repository combines source snapshots from five independently maintained upstream projects. The source files, original copyright notices, component documentation, and license files are retained. The imported folders do not contain the upstream Git histories, so the exact source commit for each snapshot still needs to be recorded from the original checkouts used during import.

| Included component | Upstream repository | Upstream snapshot commit SHA | License status in the imported materials |
|---|---|---|---|
| Backtalk | https://github.com/jaredrhod/backtalk | TODO: fill in | AGPL-3.0-or-later is stated in the upstream source header; the retained LICENSE file is the AGPL version 3 text |
| AI Visualizer | https://github.com/jaredrhod/ai-visualizer | TODO: fill in | Upstream README states AGPL-3.0-or-later; retained LICENSE file is the AGPL version 3 text |
| BareHands | https://github.com/jaredrhod/barehands | TODO: fill in | AGPL-3.0-or-later is stated in the upstream README; the retained LICENSE file is the AGPL version 3 text |
| Fullstack Agent | https://github.com/jaredrhod/fullstack-agent | TODO: fill in | AGPL-3.0-or-later is stated in the upstream Windows launcher header; the retained LICENSE file is the AGPL version 3 text |
| AI Memory Vault | https://github.com/jaredrhod/ai-memory-vault | TODO: fill in | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) |

## Snapshot provenance

The consolidated repository contains file snapshots, not Git submodules or the full upstream commit histories. Do not guess snapshot commit SHAs. Fill each TODO using the exact original component checkout that was copied into the staging repository. If the original checkout is no longer available, leave the value marked as unknown rather than substituting the current upstream branch head.

## Modifications

The following two imported Backtalk files contain my OmniRoute gateway patch. The change date is December 11, 2026. Original Jared Rhodenizer copyright headers, SPDX identifiers, and license notices are retained.

| File | Modification summary |
|---|---|
| `backtalk/backtalk/brain.py` | Added `_gateway_env(model)` to read the configured gateway token from the process environment at connection time, fail fast when the base URL or token is missing, and return the gateway environment values. The helper is wired into `ClaudeAgentOptions(env=_gateway_env(self.model))`. |
| `backtalk/backtalk/config.py` | Added the optional gateway configuration block and gateway-specific normal/deep model overrides, so the explicit model passed by the SDK matches the configured OmniRoute model alias. |

Review the dated notices and changes in [Pull Request #1](https://github.com/SamyakKothare/jarvis-ai-desktop-assistant/pull/1), which was merged into `main` on December 12, 2026. The merge commit is [`baf1e6a`](https://github.com/SamyakKothare/jarvis-ai-desktop-assistant/commit/baf1e6a2e54f80b8b0027e87aee42d63a8e6ae2b).

## Project-authored files and licensing

The root [LICENSE](LICENSE) file contains the GNU Affero General Public License version 3 text. I release my project-authored files in `scripts/`, `docs/`, `.github/workflows/`, and project documentation including `README.md`, `UPSTREAMS.md`, `PUBLISH-GUIDE.md`, and `SECURITY.md` under AGPL-3.0-or-later. The portable helper includes an SPDX identifier. The upstream components remain subject to their retained component notices and license files.

AI Memory Vault is separately licensed under CC BY-SA 4.0. The root AGPL license does not replace or override that separate license. The AI Visualizer upstream README states AGPL-3.0-or-later.

This document is an attribution and provenance record, not legal advice. Preserve all original copyright and license notices. Verify third-party dependency licenses and source snapshot SHAs before redistributing a release.
