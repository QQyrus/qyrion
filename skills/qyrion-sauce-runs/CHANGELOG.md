## 2026-11-11 — Q1 connected cloud parity

- Add status/catalog discovery, explicit enabled-region selection, native
  canonical project apps, saved/project-linked replay and gateway prerequisite.
- Replace single-region, staff-only native-app and broad-pattern substitution
  guidance with the frozen C0 contract. Align fixed refusal messages/next steps;
  no automatic queue/retry/fallback, usage inference or billing guarantee.
- Sources: `apps/qyrion/docs/sauce-targets.md`, `src/qyrion/client/{sauce,device_clouds}.py`,
  `dev-docs/command-catalog.md`, `docs/plans/df-ai-sauce-connected-fleet/contract.md`.

# Changelog

## Unreleased — 2026-11-11 (plan limits and busy refusals, lane sauce-busy)

- Sauce plans limit real devices (Android, iPhone) and desktop browsers separately: a one-device plan runs one phone
  session at a time and a desktop browser session can run beside it. Asked for several runs, start what fits, queue
  the rest after the current one ends, and tell the person. A refusal means nothing was started and nothing is
  charged; only `sauce_allocation_unknown` (or a timed-out start) needs the `sessions list` check.
- `references/sauce-refusals.md`: new rows `sauce_plan_limit_reached` (adapter `concurrency_full`, names the limit)
  and `sauce_start_refused` (Sauce "session not created", nothing started); "Several Sauce runs at once".
- Why: 2026-11-11, an iOS Safari run held the person's one real device, the Android start came back
  `sauce_allocation_unknown`, and the tester held back a desktop Chrome start the plan's desktop limit would have run.
- Sources: `apps/qyrion/src/qyrion/client/sauce.py` (`plan_limit_refusal`), `services/awsdf/src/awsdf/sauce/concurrency.py`,
  `services/awsdf/src/awsdf/sauce/errors.py` (`session_not_created`).

## Unreleased — 2026-11-11 (start URL and re-runs)

- The start URL comes from the person or the ticket they asked about; with none, ask ("search for X" may mean a
  search engine) and never borrow an app from earlier in the conversation. Local run 0a4caf30: "run one Sauce Labs
  session on Safari to search for Qyrus" opened qbank.qyrus.com because MON-65 (QBank) was earlier in the chat.
- A re-run reuses the earlier `--sauce` target and `--start-url` and starts at once.

## Unreleased — 2026-11-11 (prepare failure)

- `references/sauce-refusals.md`: `sauce_session_not_prepared` (Runbridge 424 "could not be prepared"): start once
  more, then offer an ordinary Qyrion session. Source: `apps/qyrion/src/qyrion/client/sauce.py` (`_NOT_PREPARED`).

## Unreleased — 2026-11-11 (first version)

- New skill: start Qyrion sessions on the person's own Sauce Labs connection (desktop Chrome/Edge, Android Chrome,
  iOS Safari) with `--sauce` and no `connection_id`; device name patterns (Sauce dynamic allocation); one Sauce
  session at a time and end it when done; native app runs not available to testers yet; each `sauce_*` refusal and
  its next step (`references/sauce-refusals.md`). Owner decision 2026-11-11: testers learn Sauce through a Qyrion
  skill, with no Assure Box UI, prompt or service change.
- Sources: `apps/qyrion/docs/sauce-targets.md`, `apps/qyrion/src/qyrion/client/sauce.py` (`sauce_refusal`),
  runbridge `sauce_service.py` (`resolve_target`, `SAUCE_NOT_CONNECTED`), awsdf `sauce/service.py`
  (`appium:deviceName` passes the pattern through), Sauce Labs real-device docs (regular expressions in
  `deviceName` allocate any matching device).
