# Save element checks to Qyrus Web Testing

Scope: turning the checks a Qyrion **web** run recorded into Qyrus Web Testing
steps. It covers element checks (`df_verify_element`), values captured from an
element and the expected result an action recorded. It does not cover how to
find the project and module or how to read back the saved script; for those use
`test-preservation.md`. Read the steps with the full rows, never `--compact`
(`--compact` and `--fields` leave out the blocks below).

## What the steps carry

`qyrion sessions steps <run_id> --locators --json` adds, next to `locators`
(the strongest-first candidates, as for a click):

| Step | Block | Holds |
|---|---|---|
| Element check | `check` | `assert`, `expected`, `key` (a captured value's name), `attribute`, `ignore_case`, `expected_source`, `element`, `table_target`, `target_text`, `verdict_status`, `values_hidden`, `one_time_value` |
| Value captured from an element | `capture` | `key`, `element`, `partial` |
| Action with an expected result | `expectation` | `outcome`, `text_or_state`: every condition (`text`, `absent_text`, `state`, `value`) with its own `export`; `locators` of the control it names |

Each block has `export: {status, reason}`. A check with `values_hidden: true`, or
one linked to a one-time value (`fresh_input_step_id`, or `fresh_input_step` on
a re-run), is always blocked: decide this from those fields, never from an
`expected` that reads `[hidden input]` or `[REDACTED]`, which can be page text.
`blocked` means no step is written:
record the source step as a **blocked** disposition (`test-preservation.md`)
with that reason, and carry on with the next. Never turn a blocked check into a
weaker one (a presence check for a text check, a literal for a variable).

| `export.reason` | Why it is blocked |
|---|---|
| `hidden_value` | The check has `values_hidden: true` (a protected field or a private value); the value is never saved |
| `one_time_value` | The step links to a one-time value entered during the run (`fresh_input_step_id`) |
| `expected_from_input` | The value comes from a typed or project input, not a fixed value |
| `count_not_supported` | Web Testing has no action for a row count |
| `case_insensitive_not_supported` | `ignore_case` has no Web Testing option |
| `check_not_run` | The check could not be run, so it proved nothing |
| `no_recorded_element` | No locator was recorded for the element |
| `partial_capture` | Only part of the element's text was captured; the offsets are not recorded |
| `expectation_not_confirmed` | The action's expected result was not met or not checked |
| `value_not_mapped` | A value expectation has no mapping |

A visual check (`df_verify_visual`) has no Web Testing action either: blocked,
reason "a visual check compares a picture, not an element". A check that was
`contradicted` is still exported as the same assertion, and the report says it
failed in the run; do not soften it.

## The mapping

Confirm each action's fields with `qyrus_web_step_action_schema_get` and run
`qyrus_web_steps_validate` before saving; the names below were read from the
live catalogue and a schema can change. If validation refuses a step, record
it as blocked with the refusal as the reason.

| `check.assert` | Action | Value |
|---|---|---|
| `text_equals` | `Verify Text` | `check.expected` |
| `text_contains` | `Verify Text Contains` | `check.expected` |
| `visible` / `not_visible` | `Verify Element Visible` / `Verify Element Not Visible` | none |
| `enabled` / `disabled` | `Element Enabled` / `Element Disabled` | none |
| `attribute_equals` | `Verify Attribute`, `target.property` = `check.attribute` | `check.expected` |
| `checked` / `unchecked` | `Verify Attribute` / `Verify Attribute Is Not`, property `checked` | `true` |
| `selected` / `not_selected` | `Verify Attribute` / `Verify Attribute Is Not`, property `aria-selected` | `true` |
| `visible` with `target_text` | `Verify Text Present` (it needs the element's locator too) | `target_text` |
| `not_visible` with `target_text` | `Verify Text Is Not Present` (text only, no locator) | `target_text` |

- **Target.** Use strategy `Recorded Elements`. Build `target.locator_attributes`
  from `locators.candidates`, strongest first, each Web Testing type once:
  `id` is `Id`, `name` is `Name`, `css` is `Css`, `xpath` is `Xpath`; a
  `data-testid`, `data-qa`, `data-cy`, `aria-label` or `placeholder` candidate
  is `Css` with its `selector`. Skip `text` and `role-text` candidates. Set
  `target.recorded_locator` to the type of the first one kept. A step with no
  candidate that maps is blocked as `no_recorded_element`.
- **A check with `key`** compares with a variable, not a literal: use
  `Dynamic Verify` (`text_equals`) or `Dynamic Contains` (`text_contains`) with
  `metadata.dataColumn` = `check.key` and the same target. The variable must
  exist in the script: map the `capture` that set it first. If that capture was
  blocked, block the check too, reason `capture_not_saved`.
- **A `capture`** that is not partial is `Create Variable` with the element as
  target and `metadata.dataColumn` = `capture.key`. `Save as Dynamic Variable`
  copies a script variable to a global one and has no element; add it only when
  another script reads the variable.
- **A table cell** (`check.table_target`): the table's locators are the target
  and `Verify WebTable Element Text` checks the cell; a row named by
  `row_where` is found with `GetRowNumber` or `GetDynamicRowNumber`. These
  actions' schemas list no field for the row or the column, so save the cell
  only if `qyrus_web_steps_validate` accepts a step that says which row and
  column; otherwise it is blocked, reason `table_cell_position_unsupported`.
- **An `expectation`** whose conditions are `met`: `absent_text` is
  `Verify Text Is Not Present`; `text` is `Verify Text Present` with
  `expectation.locators` as the target; `state` uses the state's action above
  with the same locators. Place each step right after the action it follows.
  Each condition has its own `export`; write one step per `mapped` condition.

## Report

Per scenario, count the checks, captures and expectations read, how many were
written, and how many were blocked, by reason. Read the saved steps back
(`test-preservation.md`); a saved script with fewer assertions than the run had
is incomplete until every missing one has a blocked reason.
