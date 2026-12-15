# Personal connected-cloud reads and canonical app starts

Scope: Qyrion's C0 connected-cloud contract. This is command guidance, not proof
of deployed feature flags, gateway mapping, provider availability or entitlement.
Sources: `apps/qyrion/docs/sauce-targets.md` and `dev-docs/command-catalog.md`.

## Read without spending a session

```bash
qyrion clouds status --json
qyrion clouds devices --region eu-central-1 --platform Android --q Pixel --json
qyrion clouds browsers --region us-west-1 --json
```

All commands support `--profile`; without `--json` they render tables. Status
contains `items`, with the person's masked Sauce connection, enabled/reachable
regions, last good check, advisory limits and duration cap. Unknown counts are
null, not zero. Device results contain exact allocation `device_name`, display
name, OS/version, private flag, availability and freshness. Desktop catalog lists
only supported Chrome/Edge versions; never fabricate latest or an absent device.
These commands do not connect/check/save keys, upload an app or allocate a device.

Region codes: EU Central `eu-central-1`, US West `us-west-1`, US East `us-east-4`.
Choose an enabled reachable region. Multiple enabled regions require explicit
`region` in `--sauce`; the default is not silently selected. An empty catalog
stays empty. A disappeared device needs an explicit new choice from the person.

The frozen routes are `/api/device-clouds`, `/api/device-clouds/saucelabs/devices`
and `/api/device-clouds/saucelabs/browsers` on the configured runbridge base, using
existing Qyrus API-key/team headers. They are the only public-path exception to
Qyrion's `/api/cli/*` rule. The merged backend has no CLI aliases. A gateway that
exposes only `/api/cli/*` needs coordinator mapping before these commands work.
Do not guess aliases, change auth or redirect credentials to another origin.
A 404 may mean the feature is off or gateway exposure is missing; it does not
prove the person's Sauce connection is absent.

## Native apps

Discover/upload through the existing Qyrion apps workflow; use its canonical
project app id. It remains in our bucket until a start needs it on Sauce.

```bash
qyrion sessions create "Open the app and read the products" \
  --app <project-app-id> \
  --sauce '{"platform":"Android","region":"eu-central-1","device_name":"exact-name-from-catalog"}' --json
```

Do not add `app_id` or `browser_name` inside that native target. The SDK/MCP outer
`app_id` becomes wire `project_app_id`, just like CLI `--app`. The server copies
verified canonical bytes on demand per person/account/revision/region and reuses
an existing copy. It does not trust a filename or share a teammate's personal
registration. No Sauce storage id, key or connection id belongs in the command.
A legacy Qyrus SauceAppBuild reference inside `sauce.app_id` remains compatible
but cannot combine with a canonical project app. Never invent that private id.

Deleted remote-app recovery is not implemented by the merged adapter. Do not
promise automatic re-upload/allocation retry. An `upload_unknown` result requires
support reconciliation; repeating a start/copy may duplicate a paid operation.

## Saved tests and project links

`tests rerun <test-id>` and `sessions rerun <run-id>` can inherit the saved
selection/canonical app. Runbridge resolves the executing person's own verified
connection, not the original author's account. A missing connection or unavailable
region refuses, with no Qyrus Cloud fallback. To override a native target, provide
explicit `--sauce` and optionally `--app`; otherwise the saved canonical app is used.
A Sauce project device can be selected using `tests rerun --project-device-id`
without also supplying `--sauce`. The server authorizes that row's team/project.

Phone browsers remain mobile (Android Chrome/iOS Safari) with a start URL and
no app. Desktop uses outer `--platform web` and Chrome/Edge. A URL alone does
not select a desktop target. CLI viewers remain unavailable for Sauce.
