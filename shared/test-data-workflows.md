# Project variables and test-owned datasets

Check `qyrion capabilities --json` before using this workflow. Require
`project_references`, `project_variable_management`, `test_dataset_management`
`rerun_test_data_preflight` and `variable_types` in `features`. With Qyrion MCP, call
`qyrion_capabilities` and discover the tool schemas first. If a required
capability or tool is absent, refresh Qyrion and the plugin; report an older
backend rejection as a blocker rather than inventing a raw API workaround.
The hosted Aegis MCP and Qyrion MCP are separate servers.

## Discover before writing

List projects, then tests and their dataset metadata before creating anything.
Reuse confirmed IDs from the current environment/team. Ask the user to choose
when several projects match; never select the first silently. Fresh sessions
use flat project variables; named datasets belong to saved tests, not projects.
List variable metadata with search/pagination before proposing duplicates.

## Fresh session and Default capture

Create or update variables through `projects variables`. Names use uppercase
letters, digits and underscores; no `@` prefix is stored. Values are supplied
by `--value-file <path>` or `--value-file -` (stdin), or the hidden prompt.
New project variables default to `secret`; updates keep their current kind
unless `--kind text|secret` is supplied. Saved Secrets can only be replaced as
Secret. Updates require the current `--revision`. Use
authorized values only.

```bash
qyrion projects variables list --project <project-id> --json
qyrion projects variables create --project <project-id> --name LOGIN_USER --value-file ./user.txt --json
qyrion run --project <project-id> --message-file ./objective.md --platform web --start-url https://test.example.com --mode ci --jsonl
qyrion sessions save-test <run-id> --project <project-id> --test-name "Login check" --json
```

The objective can say `Log in using @LOGIN_USER and @LOGIN_PASSWORD`.
Send the reference expressions unresolved; never resolve them in the plugin or
fetch saved values to construct an objective. `sessions create` also accepts
`--project`. Supported hosted web and mobile starts use the team default when
omitted. A selected mobile app supplies its project for variable lookup.
Follow-up messages use the established session project. Saving captures Default automatically; old save-data
flags are compatibility options, not an opt-out. New saves do not require
`prepare`.

For a supported session, use `--test-account ACCOUNT` or a quoted
`@"Account name"` reference to select a saved account. Launch selection uses
the team default when `--project` is omitted. Use an explicit project when
selecting a launch account for a mobile app outside that default. Follow-up
selection, including a hosted web clarification reply, uses the saved session
project. Ordinary unquoted `@NAME` references still select variables.

Use `Open @SITE_URL` in a hosted web objective to navigate using a whole
HTTP(S) URL saved as a Text variable. Keep `--start-url` as the literal launch
address. JSON and Excel preserve portable navigation URL values and restore
them to the imported test's dataset. Signed or credential-bearing URLs and
other saved field values are omitted. Copy preserves available saved data.

## An @NAME with no test data

A start or follow-up whose `@NAME` matches no test data in the selected project
is rejected with `unresolved_references`, which names each occurrence
(`field_index`, `start`, `end`, `name`) and no value. That rejection is a
decision for the person, not for you: create the variable, correct the message,
or — only after they confirm the expression is data they typed rather than a
reference — resend it with `--literal-reference NAME` per confirmed name
(repeatable on `qyrion run`, `sessions create` and `sessions send`).

On a terminal the CLI names the expressions, asks once, and resends as written
only on an explicit yes. With `--json`/`--jsonl` it exits 2 and returns the
occurrences instead of assuming consent. A name the message being sent no
longer contains is a usage error, so editing the text invalidates an earlier
confirmation rather than moving it.

A confirmed literal keeps its exact spelling and case and still passes through
credential detection. Literal is not public text: `Password: @pass1` confirmed
as literal is still protected and still asks to be hidden. Never add
`--literal-reference` on your own judgement, never use it to work around a
missing variable, and never put a secret value on the command line in its
place — use `projects variables create --value-file` as above.

## Your vault (personal test data)

Use `--vault` instead of `--project` when the data is the person's own and not
a project's: one test account's password kept once, used from any project's
tests. Check the `vault` capability first. Variables are still written
`@NAME` in the objective, and the plugin still never resolves them.

```bash
qyrion vault list --json
printf '%s' "$VALUE" | qyrion vault set LOGIN_PASSWORD --value-file - --json
qyrion vault set LOGIN_USER --kind text --value-file ./user.txt --json
qyrion vault delete LOGIN_PASSWORD --yes --json
qyrion run --vault --message-file ./objective.md --platform web --start-url https://test.example.com --mode ci --jsonl
```

- `--vault` and `--project` never combine: the CLI refuses it before any call
  (`--vault takes no --project.`, exit 2). `sessions create --vault` works the
  same; follow-up messages and re-runs resolve from the caller's vault.
- `vault set` defaults to `secret`; `--kind text` shows the value in `vault
  list`. Setting a name that exists replaces its value. A secret cannot become
  text: delete it and add it again. The value arrives only through
  `--value-file <path|->` (one trailing newline dropped) or a hidden prompt;
  there is no `--value` argument, and `--json` or a non-terminal stdin without
  `--value-file` is a usage error. Never put a value in chat or a command line.
- `vault list` never returns a secret's value. A vault holds at most 200
  variables.
- The vault needs a Qyrus key that belongs to a person (a shared or service
  key gets `auth_failed`, exit 3).
- A name that is not in the caller's vault fails the start with
  `unresolved_references` (exit 2, names only). Tell the person to save it with
  `qyrion vault set NAME` (hidden prompt; the agent does not know the value),
  then start again. A teammate re-running a vault run needs their own
  variables of the same names.

## Manage and rerun test data

Use `tests datasets list|get|create|update|delete|prepare|template|export`
with `--test <test-id>`. Create/update accept a JSON file or stdin containing
string values and optional `--types-file <path|->`, a name-to-`text`/`secret`
JSON object. Values and types cannot both read from stdin. New dataset keys
default to `secret` when their kind is omitted; existing keys preserve their
kind unless the type map explicitly changes it. A type-only update is
supported for Text-to-Secret. Obtain `template` to get Default's
names with empty values; fill the values explicitly instead of copying secrets
from Default.
`template --typed` returns `{ "values": ..., "variable_kinds": ... }`.
Updates use the current revision. MCP key removal also requires `confirmed: true`;
terminal key removal requires confirmation or `--yes`. Preserve omitted values and explicitly
remove unwanted names. Renaming a variable creates a new identity; differently
named keys are never inferred as equivalent. `prepare` is for legacy datasets.

```bash
qyrion tests datasets list --test <test-id> --json
qyrion tests datasets template --test <test-id> --json
qyrion tests datasets create --test <test-id> --name QA --values-file ./values.json --types-file ./types.json
qyrion tests rerun <test-id> --check-test-data --json
qyrion tests rerun <test-id> --test-dataset <dataset-id> --check-test-data --json
qyrion tests rerun <test-id> --test-dataset <dataset-id> --json
```

Reruns need no new objective. Web uses its saved URL unless explicitly
overridden; datasets never change that URL. Mobile still needs a valid device.
Omitted selection follows the saved test default or source run's selection.
An alternate source affects only that run unless the user explicitly requests
remembering it. `--project-test-data` selects project variables;
`tests rerun --dataset` preserves legacy arbitrary-JSON execution variables;
it is separate from the reference-based `--test-dataset` selector. Legacy
datasets need no registry preparation. Do not combine these selectors, even
with the same ID. Reference preflight, replacements and saved-source preferences
require `--test-dataset` or `--project-test-data`. For legacy data, rerun the
owning saved test; session replay uses `--test-dataset` for reference-based data.
The selected reference source must contain every required key;
missing keys never fall back to another source.

The saved-test UI rerun selector offers test-owned datasets. Project variables
remain an explicit source through the CLI, MCP, and API; the UI scope does not
remove `--project-test-data` or `project_test_data` from those interfaces.
Historical-run replay without an override keeps its recorded source. Choosing a
test dataset for replay applies only to the new run and never changes the
historical run or the saved-test default.

Preflight returns readiness, issues, safe identities and `test_updated_at`.
Do not start when it is not ready. A deleted/recreated variable requires
explicit user confirmation of the exact name, previous ID and new ID; pass
`--confirm-test-data-replacement NAME:OLD_ID:NEW_ID` only after that confirmation.
Recheck when identities change. Persisting a selected default or replacement
requires the current test revision and explicit preference flags; a historical
session replay must never mutate its source run. A concurrent edit means reload
and reconcile, not retry with an invented revision. Authoritative Start checks
still apply after successful preflight.

Ordinary list/get/template/preflight responses contain metadata and masks.
Secret values are masked in ordinary dataset reads; Text values remain visible.
Templates and type-confirmation checks request metadata only. `export --typed`
keeps the default values-only format unless explicitly selected and writes
`{ "values": ..., "variable_kinds": ... }` to the requested file.
Only an explicit user request to export saved Text values permits
`tests datasets export <dataset-id> --test <test-id> --output <new-local-file>`.
Do not read/export values merely to choose data or run a test. Never put an
export in chat, source control or evidence. Deletion needs explicit confirmation
(interactive or `--yes` for an already-authorized automation).

## MCP parity

Use structured arguments directly, never shell out from MCP tools:

| Workflow | Qyrion MCP tools |
|---|---|
| Variables | `qyrion_list_project_variables`, `qyrion_create_project_variable`, `qyrion_update_project_variable`, `qyrion_delete_project_variable` |
| Datasets | `qyrion_list_test_datasets`, `qyrion_get_test_dataset`, `qyrion_create_test_dataset`, `qyrion_update_test_dataset`, `qyrion_delete_test_dataset`, `qyrion_prepare_test_dataset`, `qyrion_test_dataset_template` |
| Explicit private export | `qyrion_export_test_dataset` with a new local `output` path |
| Readiness | `qyrion_project_test_data_preview` with `subject_id` and `source: test` or `run` |
| Saved preferences | `qyrion_save_test_data_preference` with `expected_test_updated_at` and requested save flags |
| Execution | `qyrion_create_session` with `project_id`; `qyrion_save_session_as_test`; `qyrion_rerun_test` or `qyrion_rerun_session` |
| Unknown `@NAME` | `qyrion_create_session` / `qyrion_send_message` optional `literal_references` |

A rejected submission comes back as a JSON-RPC error whose `data` holds
`{"code": "unresolved_references", "references": [...]}`. Put the expressions
to the user, then resend with `literal_references` set to exactly the
occurrences they confirmed, copied verbatim — never guess offsets, never
confirm on their behalf, and never retry the same call hoping it passes. On the
hosted Qyrion MCP the same field is `body.literal_references` and the same
rejection arrives as `error.code: "unresolved_references"` with
`error.details.references`.

Rerun/preflight selection uses `test_dataset_id` or `project_test_data: true`.
Replacement objects contain exactly `name`, `previous_id`, `variable_id`.
Saved-test preference flags are `save_test_data_default` and
`save_test_data_replacements`; neither is supported on historical-run replay.
Management edits require revisions; deletion requires `confirmed: true`.
Create/update schemas accept `kind` or `variable_kinds`. Saved Secrets stay
replacement-only.
After submission retain the new run ID, inspect terminal results and steps,
and stop task-owned sessions. A successful submission is not a passing test.
Apply the advisory replay rules in `event-contract.md`: retain separate passed,
failed and unverified counts and the unverified reasons. Completed status,
exit 0 and `is_error: false` do not turn an advisory check into a pass.

## Pre-send masking and consent

The browser composer detects supported labelled credentials before Send. Secret
chips remain hidden; explicitly marking a chip Not secret requires the user's
consent. Users may change that choice until Send. Sent choices are immutable.
Only the final submitted choice is audited, without storing values in the consent
row; saving the test captures used inputs in encrypted Default data.

Qyrion CLI/MCP do not provide the browser's interactive chips or eye controls.
Prefer project references for terminal/agent workflows. Ordinary objectives with
no reviewed-input envelope retain backend Secret handling. Never claim consent
on the user's behalf, invent a receipt, or treat project/dataset Text as permission
to send its value literally to the model. The shared client supports typed
reviewed-input transport for callers that actually collected the explicit choice;
its decision API uses the CLI gateway alias. This is not a new terminal reveal UI.

# Saved-test links to project test accounts

Check `qyrion capabilities --json` for `saved_test_account_links` before
using these commands. A same-team Copy creates and links destination accounts.
After a file import, use this sequence when the rerun reports
`missing_test_accounts` or when setting up the test in advance.

1. Run `qyrion tests accounts list TEST_ID` to get the destination project,
   requirement keys, required capabilities, and current revision.
2. Run `qyrion projects accounts list --project PROJECT_ID` to find a
   compatible account. If needed, use `qyrion projects accounts create --help`
   and create a reusable account in the destination project with protected input.
3. Run `qyrion tests accounts bind TEST_ID --requirement account-1 --account-id ACCOUNT_ID --revision REVISION`.
   Use the returned revision for another binding. To remove a link, use
   `--unlink` in place of `--account-id`.
4. When the response reports `ready: true`, rerun the saved test. Future
   reruns use the saved links. Another test in the same project can link the
   same project account by ID.
