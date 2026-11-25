import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dependabot_tamer as dt  # noqa: E402


def repo(tmp_path, files):
    for rel, text in files.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return tmp_path


def test_scan_monorepo(tmp_path):
    r = repo(tmp_path, {"package.json": "{}", "apps/web/package.json": "{}", "node_modules/x/package.json": "{}",
                        "api/pyproject.toml": "", "api/uv.lock": "", "worker/requirements.txt": "", "Dockerfile": "FROM x",
                        "infra/main.tf": "", ".github/workflows/ci.yml": "on: push"})
    assert dt.scan(r) == {"docker": ["/"], "github-actions": ["/"], "npm": ["/", "/apps/web"], "pip": ["/worker"],
                          "terraform": ["/infra"], "uv": ["/api"]}


def test_generated_yaml_is_valid_and_grouped(tmp_path):
    text = dt.generate({"npm": ["/", "/apps/web"], "github-actions": ["/"]})
    data = yaml.safe_load(text)
    npm, gha = data["updates"]
    assert data["version"] == 2 and npm["directories"] == ["/", "/apps/web"] and gha["directory"] == "/"
    assert npm["groups"]["npm-minor-patch"]["update-types"] == ["minor", "patch"]
    assert npm["groups"]["npm-security"]["applies-to"] == "security-updates"
    assert npm["cooldown"]["default-days"] == 3 and "cooldown" not in gha
    assert npm["schedule"]["interval"] == "weekly"


def test_check_finds_problems(tmp_path):
    r = repo(tmp_path, {"package.json": "{}", "svc/go.mod": "module x", ".github/dependabot.yml":
                        "version: 2\nupdates:\n  - package-ecosystem: npm\n    directory: /\n    schedule: {interval: daily}\n"})
    issues = dt.check(r / ".github" / "dependabot.yml", dt.scan(r))
    text = " ".join(issues)
    assert "daily" in text and "no groups" in text and "no cooldown" in text and "gomod" in text


def test_cli_write_and_refuse_overwrite(tmp_path, capsys):
    r = repo(tmp_path, {"package.json": "{}"})
    assert dt.main([str(r), "--write", "--automerge"]) == 0
    assert (r / ".github" / "dependabot.yml").is_file() and (r / ".github" / "workflows" / "dependabot-automerge.yml").is_file()
    assert dt.main([str(r), "--write"]) == 2
    assert dt.main([str(r), "--check"]) == 0
    assert dt.main([str(tmp_path / "empty")]) == 2
    (tmp_path / "e").mkdir()
    assert dt.main([str(tmp_path / "e")]) == 2
