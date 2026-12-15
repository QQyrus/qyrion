# Choose the testing workflow

Scope: QyrusAI Assure tasks on every host. Apply this before opening a browser,
searching a test inventory, or starting a run. The user's explicit choice and
host policies take precedence. Users need to describe the outcome, not know
which Qyrus tool implements it.

## Resolve intent with the context already available

| User intent | Route |
|---|---|
| Test, explore, or reproduce behavior on a website from an objective/ticket | Qyrion web session: `--platform web --start-url <target-url>` |
| The same, for `localhost`, or a VPN host the person asks to run on their computer or a cloud run cannot reach | Qyrion web session in a browser on their computer: add `--device-ref desktop:<agent id>` (`local-browser-runs.md`) |
| Test, explore, or reproduce behavior on a mobile app | Qyrion mobile session with the selected device/build |
| Create new web/mobile coverage, run and save a test, or explicitly use an agent | New Qyrion objective, inspect evidence, then save within the requested scope |
| Find, reuse, update, or rerun an existing test/suite; a supplied test ID | Discover/read the matching saved asset through Qyrion or MCP, then the requested operation |
| Create API tests or explicitly author Qyrus automation steps without exploration | MCP or SDK as appropriate, using the live guide and schemas |
| Explicit Playwright/CUA/host-browser request | Honor that choice and host policies; do not substitute Qyrion |
| Generate test ideas only, review read-only, or write unit tests | No cloud execution or saved-test mutation unless requested |

## Qyrus product names

People name Qyrus products, not tools; they never have to say "MCP".

| The person says | It means | Served by |
|---|---|---|
| Web Testing (web automation, "my web tests") | Web Testing projects, modules, scripts and suites in a Qyrus team | Aegis MCP `qyrus_web_*` (`qyrus-mcp`) |
| Mobility (mobile automation, "my mobile tests") | Mobility projects, suites, scripts, test sets, device pools and saved-script/test-set runs in a Qyrus team | Aegis MCP `qyrus_mobility_*` (`qyrus-mcp`) |
| Desktop Testing (desktop automation, "my desktop tests") | Desktop Testing projects, modules, scripts, suites, sprints and saved-script/suite runs in a Qyrus team | Aegis MCP `qyrus_desktop_*` (`qyrus-mcp`) |
| API Testing | API projects, suites and scripts | Aegis MCP `qyrus_api_*` |
| Orchestration | Workflows across tests | Aegis MCP `qyrus_orchestration_*` |
| TDM (test data) | Test data sources | Aegis MCP `qyrus_tdm_*` |
| Running or exploring a website, mobile app, or desktop app from an objective | A fresh AI session on a browser, real/virtual device, or computer | Qyrion sessions |
| A saved Qyrion test | A reusable Qyrion test in a Qyrion project | `qyrion sessions save-test` |

"Save it to (my) Web Testing" means a Web Testing script in one of the
person's teams, made through the MCP (`test-preservation.md`), never a
Qyrion project named "Web Testing". The same routing split applies to
Mobility (and Desktop Testing): testing, exploring, or reproducing a mobile
objective on a device uses a Qyrion mobile session (`qyrus-device-testing`),
never a Mobility MCP search or script rerun; finding, editing, or executing
an existing saved Mobility script, suite, or test set uses Aegis MCP
(`qyrus_mobility_*`). When "projects", "tests" or "suites" could be Web
Testing, Mobility, Desktop Testing or API Testing and nothing says which,
ask which product. A product the request names needs no question.

Teams come from the MCP tool `qyrus_teams_get_by_api_key`
(`credentials.md`, "Team discovery through MCP"). A team the request, the
brief, notes or a remembered preference names is the team; one team is
used without asking. When several fit and none is selected, ask which
team; never read every team's lists instead of asking. Offer the product
or team names (never their IDs) as choices with one recommended and why,
where the host can show choices, and ask each kind of question once.

A generic bounded request such as "test the login flow on this website" is
an objective, so run it with Qyrion. Do not ask the user to select a browser
tool. If the requested saved-test work genuinely leaves **new coverage vs
reuse** unclear, and no applicable preference is known, ask once:
**"Create and save a new test, or look for an existing test to run?"**
Use the answer for this scope. Explicit new-test intent needs no such question.
A remembered preference is a hint; the current request overrides it.

The host's Playwright, CUA, browser tab, or local login is not the default
execution surface. Never silently substitute one when Qyrion is unavailable.
Report the concrete blocker and prepare the objective; a different execution
surface requires the user's choice. Reading connectors or viewing downloaded
Qyrion artifacts is still useful and does not change the execution surface.

## Reuse facts, not assumptions

Read the requested ticket once and use its target URL, assertions, environment,
and authorized test-account details. Do not ask again for values already
provided and unambiguous. The shared `QYRION_APP_URL` is the Qyrus tenant;
`--start-url` is the website being tested, even if both are Qyrus hosts.
Follow `safety-policy.md` for target credentials and human authentication.
Use `private-execution.md`'s input/output wrapper for credential-bearing
calls and history; plain stdin does not prevent CLI echoes or local logs.
Include the authorized target login in that private handoff; do not omit it
or require the user to type into each remote session. SDK Memory and recorded
steps may contain unrelated accounts: they are not a credential source unless
the user has authorized that account for this scenario. Encryption statements
must follow the verified boundaries in `private-execution.md`.
The parent's inability to type a password in its own browser does not by
itself establish a Qyrion limitation. Host restrictions still apply to
delegated actions; never route around them.

Reuse working setup and confirmed team selection via `credentials.md`.
Ask only for a genuinely missing target/build, destination for saving,
unresolved environment/team, or material scope/account dependency. Do not
make execution wait for project/module/suite metadata needed only at save
time when the authorized objective can already run.

## New coverage stays new

For a new objective, finding a similar saved script may inform assertions or
avoid an accidental duplicate save; it does not replace the requested fresh
web/mobile session. Do not begin with an exhaustive MCP project inventory.
After verifying a new run, save it using supported Qyrion `sessions save-test`
or the requested Aegis destination (a request to save to Web Testing names
the Aegis destination). Inspect captured login inputs and the live
save contract: do not assume `save-test` redacts them. Use supported runtime
parameters/secret references only when verified; never invent alias support.
Keep credentials out of plaintext exports, shared scripts and local records;
resolve a required save-time credential decision without blocking the
authorized exploratory run. Read the created asset back. "Create
and save" already authorizes that bounded save; do not ask again.
Follow `test-preservation.md`: reuse one project/module per work-item scope,
retrieve every page of steps, map every source step, and read back every saved
step before claiming complete conversion. Save success is distinct from a
successful rerun and verified reuse.

## Independent runs and continuity

Split independent objectives using `parallel-orchestration.md`; multiple CLI
processes are sufficient and do not require host subagent support. Preserve
sequential order for shared login/state or dependent flows. User-facing plans
describe the scenarios and relevant concurrency dependency, not tool catalogs.

Use `local-state.md` to retain scoped IDs, outcomes, and a safe host-memory
pointer after creation/completion. Revalidate saved IDs before reuse. Use
`update-checks.md` for the throttled CLI release check during active tasks;
do not interrupt a run or install an update without the user's acceptance.
