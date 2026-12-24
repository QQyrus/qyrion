# Session names, discovery and reruns

Scope: Qyrion CLI session naming, report links and reusing Qyrion saved tests. Verified
against `apps/qyrion/src/qyrion/cli/main.py`, `client/api.py`, `mcp/server.py`
and `apps/qyrion/dev-docs/command-catalog.md` (2026-10-09). Check installed
help after the capabilities handshake; a source change is not proof that an
older release or the deployed backend supports it. Use the shared credential
wrapper, or `private-execution.md` for credential-bearing input/history.

## Open a run report in Qyrus

When asked for the report URL or deep link for a Qyrion run, reply with a
clickable **View report in Qyrus** link using the full `run_id` and the Qyrus
application origin for that run's tenant (the effective `QYRION_APP_URL`).
Add `https://` if the tenant is configured as a bare hostname and remove the
trailing slash. For example:

```text
https://stg.qyrus.com/device-farm/ai-session-df/runs/1234567890abcdef1234567890abcdef
```

This is the authenticated run detail URL used by the Qyrus Reports menu's
**Copy deep link** action and Assure Box
(`apps/qyrus-ai-df-session/USAGE.md`, `docs/plans/assure-box-run-links.md`).
The reader signs in to that tenant and selects the team that owns the run.
The Qyrus app origin is distinct from the tested website and the CLI gateway.

Reuse the run ID and tenant from the current work when known. For an existing
run identified by name, look up the exact match in the configured tenant and
team with `sessions list --json` using the private wrapper. If several runs
fit, ask which one. Ask for the missing run ID or tenant only when it cannot
be resolved from context or scoped lookup.

Return the link directly when asked. The live view and stream API fields
serve the running session. Presigned artifact URLs remain private. Email,
downloads and the local viewer are separate operations.

## Attribute agent launches

When you start or rerun a Qyrion session, include your host ID if known. Use `codex`, `claude_code`, `antigravity`, or `cursor` for those hosts. Add `--launch-agent <id>` to `qyrion run`, `sessions create`, `sessions rerun`, or `tests rerun`. For local Qyrion MCP pass `launch_agent` in the tool arguments. For hosted Qyrus MCP pass `body.launch_agent` when the tool schema exposes it. Continue without attribution when the host is unknown or the installed version lacks support.

The agent-run examples use Codex. Substitute your own host ID when applicable.

## Name new sessions

`qyrion run` and `qyrion sessions create` accept `--session-name`; `--run-name`
is an alias on those two commands. Both web and mobile forward `run_name`.
The supplied name takes precedence over automatic naming. Omitting the option
keeps automatic naming; it does not rename an existing session or saved test.

- Honor a user-supplied non-secret name exactly, without replacing it with a
  generated title. For a multi-scenario task without explicit names, use short
  scenario-specific names such as `AS-609 | S01 | Login validation`.
- Never put passwords, account identifiers, raw ticket content or secrets in
  names. If a supplied name contains a secret, use a safe descriptive label.
- Names aid navigation, not identity or duplicate prevention: capture the
  returned `run_id`, and reconcile uncertain creates before retrying.

Examples below omit the wrapper for readability; resolve it from the installed
plugin root. Objective files and subsequent output follow private execution.

```bash
qyrion run --launch-agent codex --message-file ./objective.md --platform web \
  --start-url https://test.example.com --session-name "AS-609 | S01 | Login" \
  --mode ci --timeout 1800 --jsonl
qyrion sessions create --launch-agent codex --message-file ./objective.md --platform mobile \
  --device-ref <device-ref> --app <app-id> \
  --session-name "AS-609 | S02 | Onboarding" --mode ci --jsonl
```

## Discover an existing Qyrion test

Use discovery for an explicit reuse request or a save destination, not as a
replacement for requested fresh exploration (`execution-routing.md`).

```bash
qyrion projects list --page 1 --page-size 25 --json
qyrion tests list --project <project-id> --page 1 --page-size 25 --json
qyrion tests get <test-id> --json
```

Both lists are scoped to the configured team and support `--profile`.
Follow their returned page/total metadata until the relevant inventory is
exhausted; these commands use `--page`/`--page-size`, not step-history cursors.
Read the chosen test and verify project, platform, saved target and replayable
steps. Reuse a confirmed destination once per task (`test-preservation.md`).
Qyrion projects/tests and Aegis web projects/modules are separate contracts;
do not substitute IDs between them or invent Qyrion module flags.

## Choose the intended rerun

| Request | Command and boundary |
|---|---|
| Run the current saved test definition | `tests rerun <test-id>`; automatically uses that test's project; no `--project` flag needed |
| Replay a prior completed session's recorded steps | `sessions rerun <source-run-id>`; Web uses its saved URL; Mobile requires `--device-ref`, with optional `--app` |
| Continue an existing live/parked session | `sessions send <run-id>`; a new objective in that session, not a rerun |
| Fresh exploration/new coverage | `run` or `sessions create`; do not silently switch to replay |

Saved-test reruns support web and mobile. Web uses the saved/previous-run URL;
`--start-url` explicitly overrides it or supplies a missing URL. Omit mobile
device/app flags for web; `--device-ref desktop:<id>` runs it in a browser on that computer
(`local-browser-runs.md`). Mobile requires `--device-ref` or
`--project-device-id`, with `--app` when needed. Select actual returned IDs.
Both rerun commands use **`--run-name`**, not `--session-name`. A rerun name
labels the new run and does not rename the saved test. Optional `--dataset`
on `tests rerun` selects a known supported dataset; do not invent one.

```bash
qyrion tests rerun --launch-agent codex <web-test-id> --run-name "AS-609 | S01 | Verification" --json
qyrion tests rerun --launch-agent codex <mobile-test-id> --device-ref <device-ref> \
  --app <app-id> --run-name "Onboarding verification" --json
qyrion sessions rerun --launch-agent codex <source-run-id> --device-ref <device-ref> \
  --run-name "Prior mobile run replay" --json
```

All create a **new run ID**. Capture it immediately; record the source test/run
relationship in sanitized evidence. The rerun command's exit 0 means submission
worked, not that assertions passed. Prefer submission with `--json`, then bounded
`sessions stream <new-run-id> --until input-required --max-seconds 900 --jsonl`
and terminal `sessions result`/step inspection. Handle questions and cleanup as
for fresh sessions. `--stream --jsonl` is available on reruns, but does not by
itself add a finite wait budget or turn exit 0 into a passing-test verdict.
Apply `event-contract.md`'s advisory replay rules: count unverified checks and
their reasons separately, including when the completed run returns exit 0.
Both replay paths require curated replayable steps; missing steps or unsupported
web session-replay options are concrete blockers, not permission to invent flags
or silently create a different test/project. Reconcile before any retry.

## Act on a parked session

A run in `waiting_user_input` waits for you; waiting on it again only returns
the same park. Read `qyrion sessions question <run_id> --json` and act on its
`waiting_for`:

- `answer`: the agent asked `question`; answer it with `sessions send` (see
  `answer-qyrion-agent-questions`) or escalate it.
- `next_instruction`: a live run (a desktop run, or any run without
  `--mode ci`) did its instruction and `last_message` is what it found. Read it
  against the objective: send the next step to the same run with
  `qyrion sessions send <run_id> "<next instruction>"`, one instruction per
  send, rather than starting a new session; when the work is done or the run
  is blocked, end the run and report.
- `replay_input`: a live sign-in or a saved replay needs a private value.
  The person enters it with `qyrion sessions send <run_id> --secure --follow`
  in an interactive terminal. For a live `qyrion run --interactive`, the CLI
  can show the masked prompt itself.

A parked run times out after about ten minutes without a reply, so act on it
before other work.

## MCP and attribution

For project references, automatic Default capture, dataset management,
preflight and exact replacement confirmation, follow `test-data-workflows.md`.
Gate these operations on the installed capabilities before use.

When the separate Qyrion MCP server is connected, discover its live schemas:
`qyrion_list_projects`, `qyrion_list_tests`, `qyrion_get_test`,
`qyrion_rerun_test`, `qyrion_rerun_session`, and `qyrion_create_session` mirror
these operations; naming arguments use `run_name`. The bundled hosted Aegis
MCP is different and need not expose these `qyrion_*` tools.

Runbridge/TestHub can resolve the run creator email from the validated API
token response, including its `login` field. This is backend attribution,
not the target-app test account. Do not request a separate email/gateway token
or put that identity into the objective to work around missing attribution.
Deployment and auth configuration determine availability; old run records are
not automatically backfilled by a CLI/skill update.

## End a live session

A `--mode live` session (a desktop run, or any run started without
`--mode ci`) parks after each instruction for the next one. When its work is
done and read, end it with `qyrion sessions finish <run_id> --json` (MCP
`qyrion_finish_session`): the run ends `completed` with the summary of its last
instruction and History reads COMPLETED. `qyrion sessions cancel <run_id>` is
for abandoning a session (stalled, wrong app, no longer needed); it reads
CANCELLED.

`finish` is refused (exit 1) with the reason and what to do instead while the
session is still working (wait again), parked on a question (answer it with
`qyrion sessions send`), or already ended (read `sessions result`).

## Resend a report from History

When asked to email an existing run, do not rerun it. Use `sessions email-report
RUN_ID --email ADDRESS --idempotency-key SHARE_KEY --json`, then
`sessions email-status RUN_ID REQUEST_ID --json`. Reuse the key after uncertain
acceptance; use a new key only for an intentional resend. Recipients are explicit.
Local/hosted MCP provide qyrion_email_session_report and qyrion_get_report_email_status.
Hosted sharing takes recipients/report_type inside body. Accepted is provider
acceptance, not mailbox delivery. Require deployed CLI gateway aliases before use.


## Session allowance (newer Qyrion builds)

Check capabilities for `session_usage` before calling `qyrion usage --json`.
It reads the authenticated user's shared mobile/web session-time allowance;
it is not model token usage. Use local MCP qyrion_get_usage with no arguments,
or discover/execute that operation in hosted MCP with selected team context.
When metered:false is returned, omit quota counters instead of displaying zero.
Do not infer a balance from run history or retry a start to measure allowance.
The server's remainingSeconds/resetsAt are authoritative; no allowance top-up
operation is provided. Older binaries/backends may not support the read yet.
