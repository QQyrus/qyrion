# Changelog

## Element checks saved to Web Testing — 2026-12-08

- Step 6 points to `references/web-element-check-export.md`: how an element check, a value captured from an element and
  an action's expected result map to Web Testing actions, which `export` verdicts are blocked dispositions (protected
  and one-time values, row counts, visual checks) and that each action's fields are confirmed with the schema tool and
  `qyrus_web_steps_validate` first. Needs a Qyrion whose `sessions steps --locators --json` carries the `check`,
  `capture` and `expectation` blocks; an older CLI returns raw steps only, so treat such a step as unmapped, not guessed.

## Local browser web runs — 2026-11-30

- Step 3 sends a `localhost` (or `*.localhost`, `127.x.x.x`, `::1`, `0.0.0.0`) start URL to the person's own computer
  with `--device-ref desktop:<agent id>` and no `--view`; a private or company-only host goes to the cloud first. The
  rules and refusal codes are in the embedded `local-browser-runs.md`. Round 2: the description and step 3 agree that
  VPN or company hosts try the cloud first. The description names localhost/VPN apps so the
  skill loads for them.

- 2026-11-23: Document explicit agent attribution for Qyrion runs.

## Compact session output — 2026-10-22

- Step 4 waits and reads steps with `--json --compact` (gated on `compact_session_output`); the Aegis save step keeps
  the full `--locators` read, a page at a time.

## Save to Web Testing — 2026-10-22

- Step 5 says "save it to my Web Testing" is an Aegis web asset (step 6), never a Qyrion project named "Web Testing".

## Progressive Qyrus tools — 2026-10-22

- Aegis save step reaches non-core tools through `qyrus_tools` / `qyrus_tool_schema` / `qyrus_tool_call`.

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
