"""The plugin tells an agent how to save web element checks to Qyrus Web Testing, and every skill carries the same copy.

Why: an element check has no Web Testing step the agent can guess, and a protected or one-time value must never be
written into a saved step. `qyrion sessions steps --locators --json` gives each such step an `export` verdict; these
checks keep the shared reference, the two skills that save web coverage and the embedded copies saying so.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = "web-element-check-export.md"
EXPORT_REASONS = (
    "hidden_value",
    "one_time_value",
    "expected_from_input",
    "count_not_supported",
    "case_insensitive_not_supported",
    "check_not_run",
    "no_recorded_element",
    "partial_capture",
    "expectation_not_confirmed",
    "value_not_mapped",
)


def text(path: Path) -> str:
    """A file's text with Windows line endings normalised, so the checks pass on any checkout."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(value: str) -> str:
    """The text on one line, so a check does not depend on where the Markdown wraps."""
    return " ".join(value.split())


def test_the_reference_names_every_export_reason_and_never_a_weaker_check():
    doc = flat(text(ROOT / "shared" / DOC))

    for reason in EXPORT_REASONS:
        assert f"`{reason}`" in doc, f"the reference explains the export reason {reason}"
    assert "Never turn a blocked check into a weaker one" in doc
    assert "`qyrus_web_steps_validate`" in doc
    assert "`qyrus_web_step_action_schema_get`" in doc


def test_the_reference_decides_hidden_and_one_time_steps_from_fields_not_text():
    doc = flat(text(ROOT / "shared" / DOC))

    assert "`values_hidden: true`" in doc
    assert "`fresh_input_step_id`" in doc
    assert "never from an `expected` that reads `[hidden input]` or `[REDACTED]`" in doc


def test_the_reference_says_to_read_the_blocks_without_compact_output():
    doc = flat(text(ROOT / "shared" / DOC))

    assert "`--compact` and `--fields` leave out the blocks" in doc


def test_the_web_skills_point_to_the_reference():
    for skill in ("qyrus-web-testing", "qyrus-mcp"):
        body = text(ROOT / "skills" / skill / "SKILL.md")
        assert f"references/{DOC}" in body, f"{skill} points to {DOC}"


def test_test_preservation_names_the_export_verdict_as_the_disposition():
    shared = flat(text(ROOT / "shared" / "test-preservation.md"))

    assert "`export` verdict" in shared
    assert "blocked disposition" in shared


def test_every_skill_carries_the_same_copy_of_the_reference_and_of_test_preservation():
    """`scripts/build-packages.sh` embeds `shared/*.md` into each skill; a hand edit to one copy would drift."""
    for name in (DOC, "test-preservation.md"):
        shared = text(ROOT / "shared" / name)
        for skill in sorted((ROOT / "skills").iterdir()):
            copy = skill / "references" / name
            assert copy.exists(), f"{copy.relative_to(ROOT)} is missing: run build-packages.sh"
            assert text(copy) == shared, f"{copy.relative_to(ROOT)} differs from shared/{name}: run build-packages.sh"
