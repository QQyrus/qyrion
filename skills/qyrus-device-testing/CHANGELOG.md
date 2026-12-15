# Changelog

## Unreleased — 2026-11-13 (virtual devices)

- New `references/virtual-devices.md`: prefer real devices unless the person asks for an emulator or simulator, or only
  a simulator build exists; which builds run where (`build_target`, the Runs on column); how to build an iOS simulator
  app (`xcodebuild ... -sdk iphonesimulator -destination "generic/platform=iOS Simulator" CODE_SIGNING_ALLOWED=NO`),
  zip it with `ditto -c -k --sequesterRsrc --keepParent MyApp.app MyApp.app.zip` and upload it with `--platform ios`.
- `SKILL.md`: `.app.zip` is an accepted build; device choice points at the new reference. Embedded `cli-contract.md`
  carries `devices list --kind`, the Kind column, the Runs on column and `.app.zip` uploads.
- Sources: `docs/plans/df-ai-device-farm-virtual-devices.md` (5.3, 5.4), its `contract.md`, `apps/qyrion/src/qyrion/cli/main.py`.

- 2026-11-23: Document explicit agent attribution for Qyrion runs.

## Compact session output — 2026-10-22

- Terminal results are read with `sessions result --wait --timeout 240 --json --compact` and steps with
  `sessions steps --json --compact --limit 500`; plain `--json` is hundreds of KB on a long run.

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
