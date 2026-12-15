# Run a web test in a browser on the person's own computer

Scope: a web objective whose page only the person's computer can reach
(`localhost`, a VPN or company-only host). Read it before starting such a run
or when a start is refused with a local-browser code. Ordinary public sites use
a cloud browser and need none of this.

A **local browser run** is an ordinary Qyrion web session. Its browser is a
Chrome or Edge that the Qyrus desktop app opens on the person's computer
(separate from their everyday browser profile). Everything else is unchanged:
objective, events, result, steps, artifacts, saving.

## When to use it

Decide from the **start URL's host alone**, never from words in the objective.

| Start URL host | Run it |
|---|---|
| `localhost`, a name ending `.localhost`, `127.x.x.x`, `::1`, `0.0.0.0` | Local browser: a cloud browser cannot open it. Where the Qyrus environment's loopback guard is on, a cloud start is refused (`loopback_needs_local_browser`, exit 2); where it is off, the cloud run just cannot load the page. Either way use the person's computer |
| A private address (`10.x`, `192.168.x`) or a company-only name | Cloud browser first. Use the person's computer when they ask for it, or when a cloud run reports the page unreachable |
| A public site, even if the objective mentions localhost | Cloud browser, unless the person asked for their own browser |

## How to start one

1. Check `qyrion capabilities --json` for the feature `local_browser_web_runs`.
   It says only that this CLI knows the syntax; whether the Qyrus environment
   has the feature on shows when a start is refused (`local_browser_runs_disabled`).
   An older CLI refuses any `--device-ref` on a web start: offer an update
   (`update-checks.md`); do not improvise.
2. List the computers: `qyrion devices list --platform desktop --json`. Pick one
   that is `online` with `local_browser` true. `local_browser_cap` is how many
   browsers it runs at once; `native_runs` false means it takes browser runs
   only (fine here). With several candidates and no hint, ask which computer.
3. Start it with that computer's ref, `desktop:<agent_id>`:

   ```bash
   qyrion sessions create --platform web --device-ref desktop:<agent_id> \
     --start-url http://localhost:3000 --message-file ./objective.md \
     --mode ci --timeout 1800 --json
   ```

   `qyrion run` takes the same options. Everything after the start (wait,
   steps, result, cancel) is as for any web session.
4. Saved web tests re-run the same way: add `--device-ref desktop:<agent_id>`
   to `qyrion tests rerun` or `qyrion sessions rerun`.

Never add `--view` or `--viewer-open` (refused, exit 2: the browser is on the
person's own screen). Never add `--app`, or a mobile device ref.

## What the person should know

- The first browser is a visible window on their computer (their saved
  sign-ins live there). Runs 2 and up use separate browsers that are usually
  hidden (headless), so there may be no window to see or close. Closing a
  visible window ends its run ("The browser on your computer was closed.");
  to stop any local browser run, including one with no window, use
  `qyrion sessions cancel <run_id>`.
- Up to `local_browser_cap` browsers run at once. The first keeps the person's
  sign-ins between runs; the others start **signed out**, so a brief for a
  parallel run says how to sign in (`safety-policy.md` governs the login
  details; a sign-in code is asked of the person like any question).
- It needs the desktop app open and signed in on that computer with "Allow
  local browser runs" on (Desktop agent page).

## Refusals

A refusal is printed as a structured error whose `message` is Qyrus's own
words; report it as written. The codes are lower case. Exit `1` unless noted.

| `error.code` | Meaning | You |
|---|---|---|
| `local_browser_off` | The switch is off on that computer | Ask the person to turn on "Allow local browser runs" there |
| `browser_not_found` | No Chrome or Edge installed | Ask the person to install one |
| `cdp_policy_blocked` | Company browser policy blocks remote debugging | Ask their IT team, or use a cloud browser if the page allows it |
| `browser_cap_reached`, `browser_in_use`, `app_in_use`, `cap_reached` | The computer is occupied (retryable) | Wait for a run to finish, then start again |
| `busy` | Another run is starting there (retryable) | Try the same start again in a moment |
| `native_runs_off` | A desktop-app run was asked of a browser-only computer | Ask the person to grant Accessibility, or use a browser run |
| `offline` | The desktop app is not connected | Ask the person to open it, or pick another computer |
| `browser_launch_failed` | The browser would not start (retryable) | Retry once; then ask the person to restart the desktop app |
| `browser_start_timeout` (exit `4`) | No browser within 30 seconds | Check the desktop app is open and online; start again |
| `local_browser_runs_disabled` (exit `4`) | This Qyrus environment has the feature off | Use a cloud browser if the page allows it; otherwise report it |
| `loopback_needs_local_browser` (exit `2`) | A localhost start URL in a cloud run | Start again with a computer's `--device-ref` |

Never fall back to a cloud browser, or to the host's own browser, for a page
only the person's computer reaches. A refusal that names "Allow local browser
runs", Accessibility or a browser limit cannot be fixed from here: report what
the person must do and stop.
