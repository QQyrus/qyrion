# Qyrion CLI contract: literal @NAME, report email, run attribution and final report (plugin copy)

Continues `cli-contract.md`, which is kept short enough to be read whole in one skill read.
The source of truth is `shared/cli-contract-reports-and-names.md` in the plugin repository.

## Attribute agent launches

When you start or rerun a Qyrion session, include your host ID if known. Use `codex`, `claude_code`, `antigravity`, or `cursor` for those hosts. Add `--launch-agent <id>` to `qyrion run`, `sessions create`, `sessions rerun`, or `tests rerun`. For local Qyrion MCP pass `launch_agent` in the tool arguments. For hosted Qyrus MCP pass `body.launch_agent` when the tool schema exposes it. Continue without attribution when the host is unknown or the installed version lacks support.

The agent-run examples use Codex. Substitute your own host ID when applicable.

## Confirming one @NAME as literal data (AS-1436)

`--skip-credential-pattern-matching` is not the tool for an unknown `@NAME`,
and there is no global "ignore missing variables" switch. A submission whose
`@NAME` matches no test data in the selected project is rejected with the
structured `unresolved_references` error, which names each occurrence
(`field_index`, `start`, `end`, `name`) and never a value:

```bash
qyrion run --launch-agent codex --project <project-id> --message-file ./objective.md --platform web \
  --start-url https://test.example.com --mode ci --jsonl
# {"error": {"code": "unresolved_references", "message": "... No test data matches @pass1.",
#            "references": [{"field_index": 0, "start": 12, "end": 18, "name": "pass1"}]}}
qyrion run --launch-agent codex --project <project-id> --message-file ./objective.md --platform web \
  --start-url https://test.example.com --mode ci --jsonl --literal-reference pass1
```

`--literal-reference NAME` is repeatable and is accepted by `run`,
`sessions create` and `sessions send`. Each name is resolved against the exact
text being sent, so it applies to every occurrence of that spelling in that
message and fails with exit 2 when the message no longer contains it — editing
the text invalidates an earlier confirmation instead of moving it. It cannot be
combined with `--secure`, whose reply is never appended as a message. Retried
starts reuse the first attempt's idempotency key, so a confirmed resend cannot
produce a second run.

On a terminal the command names the expressions on stderr and asks once; only
an explicit `y` resends as written, and stdout stays parseable. With
`--json`/`--jsonl` (or `--no-interactive` on `run`) it exits 2 and returns the
occurrences instead. Ask the person; never pass `--literal-reference` on your
own judgement.

A confirmed literal keeps the exact spelling and case the person typed and
still goes through credential detection — literal is not public text, so
`Password: @pass1` confirmed as literal remains protected. Never use a
confirmation to work around a missing variable, and never put a secret value on
the command line, in a shell history or in machine output in its place: create
the variable with `projects variables create --value-file <path>`.
`qyrion capabilities --json` advertises
`features.literal_reference_confirmation`; it requires a matching Runbridge
deployment, and an older backend rejects the new field with a plain 422.

## Optional report email (0.4.0)

Email is opt-in on a fresh session: omit `--email` to send no mail when it ends.
`qyrion run` and `qyrion sessions create` accept repeated `--email address`.
Never implicitly select the signed-in user or add recipients to an ordinary
objective. Confirm that sending to those recipients is authorized by the task.

`qyrion tests rerun` and `qyrion sessions rerun` inherit the linked saved test's
enabled notification recipients when both flags are omitted. An unlinked rerun,
or a saved test with notifications disabled, sends no email by default.
Repeated `--email` replaces the defaults for that execution; `--no-email`
suppresses enabled defaults. These two flags conflict. No opt-out flag is needed
for a fresh session that has no recipients.

MCP `qyrion_create_session` and `qyrion_send_message` accept the same decisions
as optional `literal_references`, whose objects are copied verbatim from the
rejection's `data.references` (hosted MCP: `body.literal_references`, with the
rejection as `error.code: "unresolved_references"` and
`error.details.references`). Omitting the field keeps the request older clients
send.

MCP `qyrion_create_session`, `qyrion_rerun_test` and `qyrion_rerun_session` use
optional `email_recipients`: omission follows the same fresh/rerun rules, an
explicit empty array suppresses, and a nonempty array replaces. Hosted MCP
forwards that field inside its operation's `body`; deployment must enable
`TESTHUB_MCP_ENABLED` separately from report-email delivery.

Retained TUI `/run` and `/send` take repeated `--literal-reference NAME`
alongside the message; bare chat has no options, so a rejection there names the
`/run` or `/send` command that resends the same text with the confirmation
attached.

Retained TUI `/run`, `/test-rerun` and `/session-rerun` preserve repeated email
options; reruns accept `--no-email`. `/email address ...` configures the next
fresh bare-chat session, `/email` shows its count and `/email clear` clears it.
Selection survives a failed creation and is consumed only after a successful
fresh start; active-session messages do not change recipients.

Emails contain Download PDF and Download HTML links for the exact report,
without report attachments. Links expire 48 hours after email is sent and anyone
with a link can download that report without Qyrus sign-in. Email acceptance
does not confirm inbox receipt or change the run verdict or CLI exit code.
At most ten supplied addresses are accepted; trim, lowercase and deduplicate,
reject invalid addresses, and never print credentials or signed report links.
Deploy matching TestHub/RunBridge/ArtifactArchiver contracts before the client.

## Email reports from History without rerunning

Use an existing run ID from `qyrion sessions list --json`. This operation does
not start, resume, finish or cancel an execution and does not edit saved-test
notifications. Select recipients explicitly; no signed-in user or saved defaults
are added. Up to ten supplied addresses are trimmed, lowercased and deduplicated.

```console
qyrion sessions email-report RUN_ID --email qa@example.com --email lead@example.com --idempotency-key share-1 --json
qyrion sessions email-status RUN_ID REQUEST_ID --json
```

`--report-type auto` (default), `session` or `rerun` uses the same report
resolution as the UI. The service reuses an available report or prepares missing
artifacts through the existing pipeline; it never reruns the test. Both PDF and
HTML are shared as 48-hour download links, with one separate email per recipient.

Reuse the same key after uncertain acceptance/timeouts. Do not change recipients
or report type under that key (HTTP 409). A new key intentionally resends. Keep
the returned request ID for progress lookup. Machine status `queued` describes
preparation; `accepted` means SMTP/provider acceptance, not mailbox receipt.
Other terminal statuses are `failed` and `partial_failure`, with sanitized counts
and error codes only. Human output avoids queue terminology.

TUI uses `/email-report RUN_ID --email qa@example.com --idempotency-key share-1`
and `/email-status RUN_ID REQUEST_ID`. Repeated `--email` is supported. These
commands do not consume `/email` choices for the next fresh chat or change the
active session. Existing fresh omission still means no email; linked rerun
omission still inherits enabled saved defaults and `--no-email` suppresses them.

Local MCP tools are `qyrion_email_session_report` (run_id, email_recipients,
idempotency_key, optional report_type) and `qyrion_get_report_email_status`
(run_id, request_id). Hosted MCP exposes the same operation names through
`qyrion_search`/`qyrion_execute`; sharing recipients/report_type are nested in
`body`, while run_id and idempotency_key are top-level operation arguments.

Deploy Runbridge aliases before using these commands:
- POST `/api/cli/sessions/{run_id}/reports/email` (Idempotency-Key required).
- GET `/api/cli/sessions/{run_id}/reports/email/{request_id}`.

They share the existing browser handlers, team authorization, request ledger and
delivery worker. Publish these two aliases in the Runbridge CLI gateway Swagger;
no new env variables, tables, cloud resources or credentials are introduced.
Hosted MCP also requires the updated TestHub catalog. No public Qyrion release
is cut by this change; 0.4.0-beta is published; 0.4.1-beta is prepared but not published.

AS-1728 release preparation: Qyrion **0.4.1-beta** (`0.4.1b0` in Python and
consumer locks) adds usage-limit codes/messages and exit handling. Publishing
requires the separately authorized `qyrion/v0.4.1-beta` release branch.

## Final report: the agent's last message as the result (`--final-report`)

`qyrion sessions create ... --final-report` and `qyrion sessions send <run_id> "..." --final-report` make a **web**
session return the agent's last message as the result of a completed objective: the `summary` of the
`objective_segment_completed` / `run_completed` event and so `report.summary` in `sessions result`, cut to 2,000
characters. Without it a completed web objective says only "Objective complete. Ready for the next instruction." and
the verdict has to be rebuilt from steps and screenshots. Nothing changes without the option.

- `create --final-report` applies to every instruction of the run; `send --final-report` to the one instruction that
  message starts (the run's other instructions keep their own choice).
- `sessions finish` on a parked run ends it with the summary of the instruction it parked on, so with the option the
  same message.
- Blocked, cancelled and failed summaries are unchanged. Mobile and desktop sessions already return the agent's last
  message and accept the option without changing anything.
- Not for `--secure` replies (usage error). `qyrion run` does not take it. JSON output of `create` and `send` is
  unchanged. It needs a runbridge and runner that know the option: an older backend ignores it on `send` and rejects it
  on `create` with 422. Check command help before passing it to an older CLI.
