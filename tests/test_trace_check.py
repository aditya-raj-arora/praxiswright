"""Tests for skills/test-quality/scripts/trace_check.py. Run with: pytest"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "skills/test-quality/scripts/trace_check.py"

REQS = """# Requirements

### REQ-001: Sign in with email
- Priority: High
- Status: Agreed

### REQ-002: Reset a forgotten password
- Priority: High
- Status: Agreed

### REQ-003: Sign in with a passkey
- Priority: Low
- Status: Deferred
"""


def make(root, files):
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text) if isinstance(text, bytes) else path.write_text(text, encoding="utf-8")


def run(root, *args):
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), "--json", *args],
        capture_output=True, text=True, encoding="utf-8",
    )
    return done.returncode, json.loads(done.stdout) if done.returncode != 2 else done.stderr


def req(report, rid):
    return next(r for r in report["requirements"] if r["id"] == rid)


def test_reports_missing_code_and_test(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "src/auth.py": "# REQ-001\ndef sign_in(): ...\n",
        "tests/test_auth.py": "def test_sign_in():  # REQ-001\n    pass\n",
    })
    code, report = run(tmp_path)
    assert code == 1
    assert req(report, "REQ-001")["missing"] == []
    assert req(report, "REQ-002")["missing"] == ["code", "test"]


def test_deferred_is_not_a_gap(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "src/a.py": "# REQ-001 REQ-002\n",
        "tests/test_a.py": "# REQ-001 REQ-002\n",
    })
    code, report = run(tmp_path)
    assert code == 0
    assert req(report, "REQ-003")["checked"] is False


def test_design_only_expected_when_a_design_file_exists(tmp_path):
    files = {
        "docs/engineering/requirements.md": REQS,
        "src/a.py": "# REQ-001 REQ-002\n",
        "tests/test_a.py": "# REQ-001 REQ-002\n",
        "docs/engineering/design.md": "REQ-001 uses sessions.\n",
    }
    make(tmp_path, files)
    code, report = run(tmp_path)
    assert code == 1
    assert req(report, "REQ-002")["missing"] == ["design"]


def test_different_zero_padding_is_the_same_requirement(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": "### REQ-1: One\n- Status: Agreed\n",
        "src/a.py": "# REQ-001\n",
        "tests/test_a.py": "def test_req_01_works(): pass\n",
    })
    assert run(tmp_path)[0] == 0


def test_table_format(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            "| ID | Requirement | Priority | Status |\n|---|---|---|---|\n"
            "| BR-01 | Lock with the key | High | Agreed |\n"
            "| BR-02 | Left-handed mode | Low | Dropped |\n",
    })
    code, report = run(tmp_path)
    assert code == 1
    assert req(report, "BR-01")["title"] == "Lock with the key"
    assert req(report, "BR-02")["checked"] is False


def test_ids_in_code_fences_are_not_requirements(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": REQS + "\n```\n### REQ-099: Example\n```\n"})
    _, report = run(tmp_path)
    assert "REQ-099" not in [r["id"] for r in report["requirements"]]


def test_unknown_and_lookalike_ids(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "src/a.py": "# REQ-001 REQ-002 REQ-042 PREREQ-012 UTF-8 REQ-0010x\n",
        "tests/test_a.py": "# REQ-001 REQ-002\n",
    })
    code, report = run(tmp_path)
    assert code == 1
    assert [u["id"] for u in report["unknown"]] == ["REQ-042"]


def test_duplicate_ids(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": REQS + "\n### REQ-1: Again\n- Status: Agreed\n"})
    code, report = run(tmp_path)
    assert code == 1
    assert report["duplicates"] == ["REQ-001"]


def test_test_plan_only_counts_but_is_flagged(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "src/a.py": "# REQ-001 REQ-002\n",
        "tests/test_a.py": "# REQ-001\n",
        "docs/engineering/test-plan.md": "TC-02 covers REQ-002\n",
    })
    code, report = run(tmp_path)
    assert code == 0
    assert req(report, "REQ-002")["plan_only"] is True
    assert req(report, "REQ-001")["plan_only"] is False


def test_code_link_field(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            "### REQ-001: One\n- Status: Agreed\n- Code: `src/a.py:12`, `src/gone.py`\n",
        "src/a.py": "x = 1\n",
        "tests/test_a.py": "# REQ-001\n",
    })
    code, report = run(tmp_path)
    assert code == 1
    assert req(report, "REQ-001")["missing"] == []
    assert report["stale_links"] == [{"id": "REQ-001", "path": "src/gone.py"}]


def test_windows_encodings(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS.replace("\n", "\r\n").encode("utf-16"),
        "src/a.py": b"\xef\xbb\xbf# REQ-001 REQ-002\r\n",
        "tests/test_a.py": "# REQ-001 REQ-002 \u0939\u093f\u0928\u094d\u0926\u0940\n",
    })
    assert run(tmp_path)[0] == 0


def test_plain_prefix_needs_option(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": "### F1.1 Login\n- Status: Agreed\n",
        "src/a.css": "a { color: #f1f1f1 }\n",
        "src/a.py": "# F1.1\n",
        "tests/test_a.py": "# F1.1\n",
    })
    assert run(tmp_path)[0] == 2
    code, report = run(tmp_path, "--prefix", "F")
    assert code == 0
    assert report["unknown"] == []


def test_dependencies_are_ignored(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "node_modules/x/index.js": "// REQ-001 REQ-002\n",
    })
    _, report = run(tmp_path)
    assert req(report, "REQ-001")["missing"] == ["code", "test"]


def test_proposed_only_is_not_reported_as_complete(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": "### REQ-001: One\n- Status: Proposed\n"})
    code, report = run(tmp_path)
    assert code == 1
    assert report["nothing_agreed"] is True


def test_missing_file_is_a_usage_error(tmp_path):
    code, err = run(tmp_path)
    assert code == 2
    assert "requirements.md" in err


def test_nothing_is_written(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": REQS})
    before = sorted(tmp_path.rglob("*"))
    run(tmp_path)
    assert sorted(tmp_path.rglob("*")) == before


def test_threats_file_alone_does_not_demand_a_design(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": REQS,
        "docs/engineering/threats.md": "| T-01 | sign-in | REQ-001 |\n",
        "src/a.py": "# REQ-001 REQ-002\n",
        "tests/test_a.py": "# REQ-001 REQ-002\n",
    })
    code, report = run(tmp_path)
    assert code == 0
    assert report["unknown"] == []


def test_qualities_need_a_test_but_not_a_code_label(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            "### NFR-001: Pages are quick\n- Status: Agreed\n\n### NFR-002: Works by keyboard\n- Status: Agreed\n",
        "tests/test_a.py": "# NFR-001\n",
    })
    code, report = run(tmp_path)
    assert code == 1
    assert req(report, "NFR-001")["missing"] == []
    assert req(report, "NFR-002")["missing"] == ["test"]


def test_summary_table_and_headings_describe_the_same_requirement(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            "| ID | Requirement | Status |\n|---|---|---|\n| REQ-001 | Sign in | Agreed |\n| REQ-002 | Pay | Deferred |\n"
            "\n### REQ-001: Sign in\n\nAcceptance:\n\n- It works.\n",
        "src/a.py": "# REQ-001\n",
        "tests/test_a.py": "# REQ-001\n",
    })
    code, report = run(tmp_path)
    assert code == 0
    assert report["duplicates"] == []
    assert len(report["requirements"]) == 2
    assert req(report, "REQ-001")["status"] == "Agreed"


def test_same_id_twice_in_a_table_is_still_a_duplicate(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            "| ID | Requirement | Status |\n|---|---|---|\n| REQ-001 | Sign in | Agreed |\n| REQ-001 | Pay | Agreed |\n",
    })
    assert run(tmp_path)[1]["duplicates"] == ["REQ-001"]


# The tests below were written after mutation testing showed what the ones above would not notice.

AGREED = "### REQ-001: Sign in\n- Priority: High\n- Status: Agreed\n"


def run_text(root, *args, cwd=None):
    done = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)] + (["--root", str(root)] if root else []),
                          capture_output=True, text=True, encoding="utf-8", cwd=cwd)
    return done.returncode, done.stdout


def test_text_report_names_every_kind_of_problem(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md":
            AGREED + "- Code: src/gone.py\n### REQ-002: Pay\n- Status: Agreed\n### REQ-002: Pay again\n"
            "### REQ-003: Later\n- Status: Deferred\n### REQ-004: Export\n- Status: Agreed\n",
        "docs/engineering/test-plan.md": "REQ-001\n",
        "src/a.py": "# REQ-001 REQ-004 REQ-042\n",
        "src/b.py": "# REQ-042\n",
        "tests/test_a.py": "# REQ-004\n",
    })
    code, out = run_text(tmp_path)
    assert code == 1
    assert out == (
        "4 requirements: 3 checked, 1 not checked (proposed, deferred or dropped)\n"
        "\nGaps:\n  REQ-002  missing code, test  - Pay\n"
        "\nIn the test plan, but no test file names them: REQ-001\n"
        "\nUnknown ID REQ-042 in src/a.py, src/b.py\n"
        "\nDuplicate ID REQ-002 in the requirements file\n"
        "\nREQ-001 points to a file that does not exist: src/gone.py\n"
        "\nA link shows that a file names the requirement, not that the work is correct.\n"
    )


def test_text_report_when_all_is_well_and_from_the_current_folder(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": AGREED, "src/a.py": "# REQ-001\n", "tests/test_a.py": "# REQ-001\n"})
    code, out = run_text(None, cwd=tmp_path)
    assert code == 0
    assert out == (
        "1 requirements: 1 checked, 0 not checked (proposed, deferred or dropped)\n"
        "\nEvery checked requirement is linked to a test, and every feature to code.\n"
        "\nA link shows that a file names the requirement, not that the work is correct.\n"
    )


def test_text_report_when_nothing_is_agreed(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": "### REQ-001: One\n- Status: Proposed\n"})
    out = run_text(tmp_path)[1]
    assert "\nNo requirement is agreed yet, so there was nothing to check.\n" in out
    assert "Every checked" not in out


def test_json_says_which_files_and_what_priority(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": AGREED + "- Code: src/linked.css\n### REQ-002: Pay\n",
        "docs/engineering/design.md": "REQ-001\n",
        "docs/engineering/test-plan.md": "REQ-001 REQ-002\n",
        "src/a.py": "# REQ-001 REQ-099\n",
        "src/linked.css": "a {}\n",
        "tests/test_a.py": "# REQ-001\n",
    })
    _, report = run(tmp_path)
    first, second = report["requirements"]
    assert first == {
        "id": "REQ-001", "title": "Sign in", "status": "Agreed", "priority": "High", "checked": True,
        "missing": [], "plan_only": False, "design": ["docs/engineering/design.md"],
        "code": ["src/a.py", "src/linked.css"], "tests": ["tests/test_a.py"],
    }
    assert second["missing"] == ["design", "code"]
    assert (second["status"], second["priority"], second["plan_only"]) == ("Not set", "", True)
    assert second["tests"] == ["docs/engineering/test-plan.md"]
    assert report["unknown"] == [{"id": "REQ-099", "files": ["src/a.py"]}]


def test_no_requirements_found_explains_what_to_do(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": "# Ideas\n"})
    code, err = run(tmp_path, "--prefix", "BR,F")
    assert code == 2
    assert "BR-001" in err and "--prefix" in err


@pytest.mark.parametrize("path, kind", [
    ("docs/adr/0001.md", "design"), ("docs/ADRS/0001.md", "design"), ("decisions/1.md", "design"),
    ("docs/architecture.md", "design"), ("notes.md", None),
    ("docs/test-plan.md", "tests"), ("docs/test_plan.md", "tests"),
    ("src/test_a.py", "tests"), ("src/a_test.go", "tests"), ("src/a.test.ts", "tests"), ("src/a.spec.ts", "tests"),
    ("src/PayTest.java", "tests"), ("Tests/helper.py", "tests"), ("e2e/deep/er/pay.ts", "tests"),
    ("src/contest.py", "code"), ("a.py", "code"),
])
def test_kind_of_file(tmp_path, path, kind):
    make(tmp_path, {"docs/engineering/requirements.md": AGREED, path: "REQ-001\n"})
    row = run(tmp_path)[1]["requirements"][0]
    assert {k for k in ("design", "code", "tests") if row[k]} == ({kind} if kind else set())


def test_reading_goes_on_after_the_requirements_file_a_large_file_and_a_fence(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": "```\n### REQ-099: Example\n```\n" + AGREED,
        "docs/engineering/zz-design.md": "REQ-001\n",
        "src/a.py": "x" * 1_000_001 + " REQ-042\n",
        "src/b.py": "# REQ-001\n",
        "tests/test_a.py": "# REQ-001\n",
    })
    code, report = run(tmp_path)
    assert code == 0
    assert [r["id"] for r in report["requirements"]] == ["REQ-001"]


def test_a_fence_ends_only_with_its_own_marker(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md":
                    AGREED + "````\n```\n### REQ-098: Example\n```\n````\n~~~\n```\n### REQ-099: Example\n~~~\n"
                    "### REQ-002: Pay\n"})
    assert [r["id"] for r in run(tmp_path)[1]["requirements"]] == ["REQ-001", "REQ-002"]


def test_placeholders_in_the_code_field_are_not_paths(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": AGREED + "- Code: -, None; TBD\n"})
    code, report = run(tmp_path)
    assert report["stale_links"] == []
    assert req(report, "REQ-001")["missing"] == ["code", "test"]


def test_bytes_that_are_not_text_do_not_stop_the_check(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": AGREED.encode("utf-16-be").join([b"\xfe\xff", b""]),
        "src/a.py": b"# \xff\x80 REQ-001\n",
        "tests/test_a.py": b"\xff\xfe" + "# REQ-001\n".encode("utf-16-le") + b"\x00",
    })
    assert run(tmp_path)[0] == 0


def test_a_table_header_does_not_leak_into_the_next_table(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md":
                    "| Name | Priority | Status |\n|---|---|---|\n\n| REQ-001 | Sign in | Deferred |\n| REQ-002 |\n"})
    rows = run(tmp_path)[1]["requirements"]
    assert [(r["title"], r["status"]) for r in rows] == [("Sign in", "Not set"), ("", "Not set")]


def test_lookalikes_with_letters_after_the_number(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": AGREED, "src/a.py": "REQ-042b REQ-043B REQ-044\n"})
    assert [u["id"] for u in run(tmp_path)[1]["unknown"]] == ["REQ-044"]


def test_code_inside_a_line_does_not_open_a_fence(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": "```inline``` words\n" + AGREED})
    assert run(tmp_path)[0] == 1


def test_a_fence_with_a_language_name_inside_does_not_close_it(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": AGREED + "```\n```md\n### REQ-099: Example\n```\n"})
    assert len(run(tmp_path)[1]["requirements"]) == 1


def test_a_group_row_does_not_replace_the_column_names(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md":
                    "| ID | Requirement | Status |\n|---|---|---|\n| **Later** | | |\n| REQ-001 | Export | Deferred |\n"})
    assert run(tmp_path)[1]["requirements"][0]["status"] == "Deferred"


def test_another_requirements_file_that_would_count_as_a_design(tmp_path):
    make(tmp_path, {
        "docs/design-brief.md": AGREED, "src/a.py": "# REQ-001\n", "tests/test_a.py": "# REQ-001\n"})
    code, report = run(tmp_path, "--requirements", str(tmp_path / "docs/design-brief.md"))
    assert code == 0
    assert req(report, "REQ-001")["design"] == []


def test_prefix_may_end_with_its_separator(tmp_path):
    make(tmp_path, {"docs/engineering/requirements.md": "### UC-1: One\n### F2: Two\n### F2b: Not one\n"})
    assert [r["id"] for r in run(tmp_path, "--prefix", "UC-, F")[1]["requirements"]] == ["UC-1", "F2"]


def test_several_of_the_same_problem_and_a_hindi_title(tmp_path):
    make(tmp_path, {
        "docs/engineering/requirements.md": "### REQ-001: \u0939\u093f\n### REQ-002: B\n",
        "docs/engineering/test-plan.md": "REQ-001 REQ-002\n",
        "src/a.py": "# REQ-001 REQ-002 REQ-051 req-050\n",
    })
    assert [u["id"] for u in run(tmp_path)[1]["unknown"]] == ["REQ-050", "REQ-051"]
    assert "names them: REQ-001, REQ-002\n" in run_text(tmp_path)[1]
    make(tmp_path, {"src/a.py": ""})
    assert "missing code  - \u0939\u093f\n" in run_text(tmp_path)[1]
