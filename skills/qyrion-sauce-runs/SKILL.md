---
name: qyrion-sauce-runs
description: Read personal connected-cloud status/catalogs and run Qyrion sessions on the person's Sauce Labs connection. Use for Sauce Labs devices/browsers, native project apps, Android Chrome, iOS Safari, desktop Chrome/Edge, enabled regions, saved-test replay and safe Sauce refusal guidance. Credentials are managed in Qyrus Settings; Qyrion accepts no Sauce username or key.
---

<!-- Distilled from: apps/qyrion/docs/sauce-targets.md, apps/qyrion/src/qyrion/client/{device_clouds,sauce}.py, apps/qyrion/dev-docs/command-catalog.md, docs/plans/df-ai-sauce-connected-fleet/contract.md. Update those or this together. -->

# Run a session on Sauce Labs

A Sauce session is an ordinary Qyrion session on the person's own device-cloud
plan. Waiting, questions, results, artifacts and cleanup follow `qyrion-cli`.
Read only the reference matching the task; do not read every reference up front.

| You need | Read |
|---|---|
| Status, catalogs, enabled regions, native project apps and saved selections | `references/connected-clouds.md` |
| A refused start/read, an unknown allocation or an app copy needing reconciliation | `references/sauce-refusals.md` |
| Shared Qyrus credentials are missing | Use `qyrus-setup`; never ask for a Sauce key |

## Before starting

- Run the normal capability/setup handshake from `qyrion-cli`. Read cloud
  status and the relevant regional catalog before choosing a target.
- The person connects in **Settings → Connected Clouds → Sauce Labs**.
  Assure Box reads that same connection. You never type or display a Sauce
  username, key or connection id. Omit `connection_id` in `--sauce`.
- Choose an enabled, reachable region from status. Omit region only when
  exactly one is enabled. Never guess or silently switch a region/device/cloud.
- Copy the exact allocation `device_name` from the catalog. Availability is
  advisory; unknown does not mean free. Do not broaden a refused selection.
- Real devices and desktop browsers have separate plan limits. Null usage is
  unknown. No automatic queue or retry; report busy/limit refusal and let the
  person choose when to try again. Never infer a bill from the refusal.
- A session spends Sauce minutes. Never start a second session while the first
  start/copy outcome is unknown. Resolve that outcome before doing more work.
- Use the website/app named in the task. Ask if it is missing; do not borrow
  a target from an unrelated task. `--app` is a canonical Qyrus project app id,
  discovered from the existing app workflow, never a local file or Sauce id.
- CLI `--view` and `--viewer-open` remain unavailable for Sauce. Read screenshots
  and artifacts. Browser UI watch-only frames do not enable a CLI viewer.

## Supported selections

| Target | Outer platform | `--sauce` selection besides region | Additional field |
|---|---|---|---|
| Desktop Chrome/Edge | `web` | `platform:WEB`, `browser_name:chrome` or `MicrosoftEdge` | `--start-url` |
| Android Chrome | `mobile` | `platform:Android`, exact `device_name`, `browser_name:chrome` | `--start-url` |
| iPhone Safari | `mobile` | `platform:iOS`, exact `device_name`, `browser_name:safari` | `--start-url` |
| Android/iOS native app | `mobile` | OS platform and exact `device_name`, no browser/app id | `--app <project-app-id>` |

Desktop may specify an offered `browser_version`; phones may specify
`platform_version`. Desktop Safari/Firefox and mobile Edge are unsupported.
Do not combine explicit Sauce JSON with `--device-ref` or `--project-device-id`.
A linked Sauce row may instead use `tests rerun --project-device-id` without JSON.

## Start, wait and end

```bash
qyrion clouds status --json
qyrion clouds devices --region eu-central-1 --platform Android --json
qyrion sessions create "Read the products" --app <project-app-id> \
  --sauce '{"platform":"Android","region":"eu-central-1","device_name":"exact-name-from-catalog"}' --mode ci --json
qyrion sessions result <run-id> --wait --timeout 240 --json --compact
```

Use shared setup/private-execution wrappers from `qyrion-cli` when applicable.
Keep the returned run id, answer questions and read the verdict/evidence. When
finished, end a live session with `sessions finish <run-id> --json`; abandon it
with `sessions cancel <run-id>`. Do not leave it running or parked.
A saved Sauce test can replay with `tests rerun <test-id>` and a prior run with
`sessions rerun <run-id>`; the server resolves the executing person's connection
and canonical app again. An explicit target overrides the selection only.

## Report

Name the requested platform/device/browser/region, run id, verdict, evidence and
verified cleanup outcome. Report unknowns accurately. Never print account,
connection, key, provider session/job or private app-registration identifiers.
