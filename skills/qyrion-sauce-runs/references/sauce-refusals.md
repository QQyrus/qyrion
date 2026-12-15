# Sauce refusals and the next safe step

Scope: cloud reads and create/replay requests from the C0 contract. Sources:
`apps/qyrion/docs/sauce-targets.md`, `client/sauce.py`, shared `errors.json`.
CLI prints `{error:{code,message,remediation,retryable,request_id?}}`; MCP uses
the fixed message plus remediation. Arbitrary upstream text is discarded.
Safe request ids may be included for support. Never quote raw provider errors.

| CLI code | Exit | Next step |
|---|---:|---|
| `sauce_not_connected` | 2 | Ask the person to connect Sauce Labs in Settings → Connected Clouds. |
| `sauce_unavailable` | 4 | Deployment/gateway availability needs checking. No alternate origin or silent managed-cloud fallback. |
| `auth_failed`, `sauce_identity_required` | 3 | Check Qyrus credentials/team and verified personal identity. Never use an audit-email override to select another person's account. |
| `sauce_region_required` | 2 | Read `clouds status`; explicitly choose an enabled region. |
| `sauce_region_not_enabled` | 2 | Add the region in Settings or have the person explicitly choose another. |
| `sauce_region_unreachable` | 4 | Check the region in Settings; do not silently switch it. |
| `sauce_connection_rejected` | 3 | Replace the saved Sauce key in Settings before retrying. |
| `sauce_not_entitled` | 3 | Ask the account owner to check the plan. Do not guess another target. |
| `sauce_target_unavailable` | 2 | Refresh the relevant catalog and ask for a new choice. Never broaden a device pattern automatically. |
| `sauce_busy` | 1 | Wait for capacity, then a manual retry of the same target is possible. |
| `sauce_plan_limit_reached` | 1 | Wait for a session of that kind to end. Phone/desktop limits are separate; null usage remains unknown. |
| `sauce_rate_limited` | 1 | Wait before another manual request. |
| `sauce_start_refused` | 1 | Check the target before another manual start. |
| `sauce_allocation_unknown` | 1 | Do not start again. Inspect `sessions list` and the existing result; reconcile an unresolved outcome. |
| `sauce_upload_unknown` | 1 | Do not start/upload again. Ask Qyrus support to reconcile the copy. |
| `sauce_app_unavailable`, `sauce_app_too_large` | 2 | Choose another canonical project app, or correct its availability/size. |
| `sauce_asset_not_ready` | 1 | Wait before reading artifacts again; no new session. |
| `sauce_session_expired` | 4 | Read the prior result; the old session cannot be reused. |
| `sauce_attachment_unavailable`, `sauce_takeover_unavailable` | 4 / 1 | Read results/artifacts or watch only; no takeover. |
| `sauce_upstream_unavailable`, `sauce_invalid_response` | 4 | Check regional health or contact Qyrus support with safe request id. |
| `invalid_usage` | 2 | Correct selection fields; rejected input is not echoed. |

New coded refusals all have `retryable:false`. There is no automatic allocation
retry, queue, broader-device substitution or Qyrus Cloud fallback. No response
establishes a billing amount; do not promise no charge or infer occupancy from
an allowed count. A bounded positive plan limit may be named, but not invented
in-use counts. Unknown allocation/upload and start timeout need reconciliation
before any new start, since the server may still be processing the request.

Legacy fixed-string servers retain `sauce_region_mismatch` and
`sauce_session_not_prepared` compatibility handling. A legacy region mismatch
needs status inspection and explicit selection, especially with several regions.
A legacy prepare failure means cleanup was requested; verify cleanup before a
manual retry. Old Connectors refusal text now directs the caller to Settings.
`--view`/`--viewer-open` with explicit Sauce remains a local usage error; read
screenshots through artifacts instead.
