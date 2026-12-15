# Changelog

## Unreleased — 2026-11-30 (local browser web runs)

- New embedded `local-browser-runs.md`: when a web objective runs in a Chrome or Edge on the person's own computer
  (a loopback start URL, or a private host they ask for), how to pick the computer
  (`qyrion devices list --platform desktop`, Local browser column) and start it
  (`--platform web --device-ref desktop:<agent id>`), no `--view`, no `--app`, the refusal codes and their exit codes,
  and "never fall back to a cloud browser". `cli-contract.md` gates it on `local_browser_web_runs`;
  `execution-routing.md` and `session-workflows.md` point to it. Needs the matching Qyrion CLI (0.4.4-beta), runbridge
  and desktop app; check the feature flag first.
- Round 2: VPN or company hosts go to the cloud first (the person's computer when asked or when the cloud run reports
  the page unreachable); the loopback refusal exists only where the server flag is on; the first browser is a visible
  window, later ones are usually headless, and `qyrion sessions cancel` stops a run with no window.
- Round 3: `busy` is "another run is starting, try again" (not "wait for a run to finish"); the CLI never prints a
  computer's display name.
- Sources: `docs/plans/assure-box-local-browser-web-runs-contract.md` sections 5, 9 and 12,
  `apps/qyrion/src/qyrion/client/local_browser.py`.

## Unreleased — 2026-11-13 (virtual devices)

- Embedded `cli-contract.md`: `qyrion devices list --kind real|virtual` and the Kind column ("Real", "Emulator",
  "Simulator"); the Runs on column of `qyrion apps list` from `build_target`; `qyrion apps upload` accepts `.app.zip`
  (iOS simulator build, `--platform ios`); a build that does not fit the device is refused with the message returned.
- Sources: `docs/plans/df-ai-device-farm-virtual-devices/contract.md` section 4, `apps/qyrion/src/qyrion/cli/main.py`.

- 2026-11-23: Document explicit agent attribution for Qyrion runs.

## Unreleased — 2026-10-22 (compact session output)

- Waits use `sessions result <run_id> --wait --timeout 240 --json --compact`; steps are read with
  `sessions steps <run_id> --json --compact --limit 500`. Embedded `cli-contract.md` carries the field sets and the
  `compact_session_output` feature gate.

## Unreleased — 2026-10-22 (save-test is not Web Testing)

- `sessions save-test` saves a Qyrion test; "save it to my Web Testing" is a Web Testing script through the Qyrus MCP
  (`qyrus-mcp`), never a Qyrion project named "Web Testing". Embedded `execution-routing.md` and `credentials.md` carry
  the team rule.

## Unreleased — 2026-10-22 (long sessions)

- Waits use `--timeout 240`, and the skill says to start with `sessions create
  --json` (not `run`) where a host limits one command; the embedded
  `cli-contract.md` has the "Long sessions in a host that limits one command"
  paragraph.

## Unreleased — 2026-10-22 (waiting for a session)

- Exit code `5` (`run` parked on an agent question) is in the exit-code table.
- New paragraph under Core operations: wait with `sessions result --wait
  --timeout 300 --json`, check `run.status` and `sessions question` between
  waits, and recover a killed `run` (exit `-9`) from its `run_id`; the
  embedded `cli-contract.md` documents the 300-second default of `--wait`.

## CLI workflow guidance — 2026-10-09

- Document session names and aliases, paginated project/test discovery,
  platform-specific reruns, new run IDs and submission-versus-pass semantics.
- Distinguish Qyrion MCP from Aegis and backend creator attribution from
  target-app login credentials; check installed/deployed support before use.

## Unreleased — 2026-10-09

- Refresh bundled credential guidance: use authorized target logins, exclude
  unrelated Memory credentials, and state only verified encryption boundaries.
- Bundle the complete-step preservation and shared project/module save contract.

## 0.3.4 — 2026-10-06

- Use the private execution wrapper for credential-bearing inputs and history,
  filtering CLI echoes and isolating temporary logs.

- Default objective-driven web/mobile execution to Qyrion, preserve new-test
  versus existing-test intent, and reuse known ticket/login context.
- Support independent concurrent CLI sessions without requiring subagents;
  check account/state dependencies and clean up every owned session.
- Correct the unsupported account-alias claim; apply host policies and safe
  handling of authorized target test credentials, distinct from Qyrus keys.
- Route reusable scoped metadata and accepted CLI updates through the shared
  local-state and update-check references.

## 0.3.1 — 2026-10-05

- Document the Windows Rich JSON encoding failure and the required CLI fix;
  a traceback with exit 0 is not successful setup or proof of bad credentials.
- Use the shared Windows subprocess launcher for credential-wrapped CLI/SDK
  commands and MCP; distinguish native launch crashes from auth failures
  and resolve helper paths from the installed plugin.
- Refresh the shared setup runbook: choose the newest published CLI release
  including betas, download only the platform binary without checksum
  checks, and handle Windows installation and download timeouts explicitly.

## Unreleased — 2026-09-30

- Distinguish updated TestHub team discovery from older direct gateway
  binaries; retain MCP-first plugin setup and separate service checks.

## Unreleased — 2026-09-29

- Embed the agent-owned dependency setup runbook; plain setup handles
  missing tools and reuses the selected private file. Replace shared
  CLI install/upgrade handoffs with verified installation and one recheck.

## 0.3.0 — 2026-09-29

- Route shared team setup through MCP `qyrus_teams_get_by_api_key`; preserve
  exact team UUIDs and check Qyrion scope separately instead of requiring the
  gateway team-list probe.
- Added or refreshed this skill for the expanded Qyrus agent plugin.
- Shared credentials use one private X-API-Key file and tenant-derived MCP
  endpoint. MCP team discovery needs no separate Authorization token.
- See the plugin CHANGELOG for source conflicts and validation boundaries.

## 2026-11-03

- Refresh the shared CLI contract for the explicit initial-objective pattern bypass and required backend rollout.
