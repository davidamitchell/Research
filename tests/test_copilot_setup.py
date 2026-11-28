"""Tests for the Copilot cloud agent setup workflow."""

import subprocess
from pathlib import Path

import pytest
import yaml

WORKFLOW_PATH = Path(__file__).parent.parent / ".github/workflows/copilot-setup-steps.yml"
SKILLS = ("research-question", "swe", "tdd", "code-review")


def _workflow() -> dict:
    return yaml.safe_load(WORKFLOW_PATH.read_text(encoding="utf-8"))


def _git(directory: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(directory), *args], text=True).strip()


@pytest.fixture
def skills_checkout(tmp_path: Path) -> Path:
    skills = tmp_path / "skills"
    skills.mkdir()
    _git(skills, "init", "-q")
    _git(skills, "config", "user.email", "test@example.com")
    _git(skills, "config", "user.name", "Test")
    for skill in SKILLS:
        (skills / skill).mkdir()
        (skills / skill / "SKILL.md").write_text("skill\n", encoding="utf-8")
    _git(skills, "add", ".")
    _git(skills, "commit", "-qm", "skills")

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test")
    _git(
        repo,
        "-c",
        "protocol.file.allow=always",
        "submodule",
        "add",
        "-q",
        str(skills),
        ".github/skills",
    )
    _git(repo, "commit", "-qam", "pin skills")
    return repo


def _verify(repo: Path) -> subprocess.CompletedProcess:
    steps = _workflow()["jobs"]["copilot-setup-steps"]["steps"]
    script = next(step["run"] for step in steps if step.get("name") == "Verify pinned skills")
    return subprocess.run(
        ["bash", "-e", "-o", "pipefail", "-c", script], cwd=repo, capture_output=True, text=True
    )


def test_setup_workflow_configuration() -> None:
    workflow = _workflow()
    triggers = workflow[True]
    assert "workflow_dispatch" in triggers
    for event in ("push", "pull_request"):
        assert ".github/workflows/copilot-setup-steps.yml" in triggers[event]["paths"]
    assert set(workflow["jobs"]) == {"copilot-setup-steps"}
    job = workflow["jobs"]["copilot-setup-steps"]
    assert job["permissions"] == {"contents": "read"}
    checkout = job["steps"][0]
    assert checkout["uses"].startswith("actions/checkout@")
    assert checkout["with"]["submodules"] is True
    assert "token" not in checkout["with"]


def test_verification_accepts_pinned_skills(skills_checkout: Path) -> None:
    result = _verify(skills_checkout)
    assert result.returncode == 0, result.stderr


def test_verification_rejects_missing_skill(skills_checkout: Path) -> None:
    (skills_checkout / ".github/skills/research-question/SKILL.md").unlink()
    result = _verify(skills_checkout)
    assert result.returncode != 0
    assert "research-question" in result.stdout


def test_verification_rejects_wrong_revision(skills_checkout: Path) -> None:
    skills = skills_checkout / ".github/skills"
    _git(skills, "config", "user.email", "test@example.com")
    _git(skills, "config", "user.name", "Test")
    (skills / "extra").write_text("change\n", encoding="utf-8")
    _git(skills, "add", "extra")
    _git(skills, "commit", "-qm", "wrong revision")
    result = _verify(skills_checkout)
    assert result.returncode != 0
    assert "revision" in result.stdout.lower()
