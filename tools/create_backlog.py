"""Preview or create Sprint 1 issues using the authenticated GitHub CLI."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

REPO = "Yasar2019/MapleIntel"
ROOT = Path(__file__).resolve().parents[1]


def gh(*args):
    return subprocess.run(["gh", *args], check=True, text=True, capture_output=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Create missing issues in GitHub")
    args = parser.parse_args()
    stories = json.loads((ROOT / "docs" / "sprint_01.json").read_text(encoding="utf-8"))
    if not args.apply:
        for s in stories:
            print(f"{s['id']} — {s['title']} ({s['points']} SP)")
        return
    if not shutil.which("gh"):
        parser.error("Install GitHub CLI and run gh auth login first.")
    try:
        existing = json.loads(gh("issue", "list", "--repo", REPO, "--state", "all", "--limit", "1000", "--json", "title,url"))
        for s in stories:
            prefix = s["id"] + " —"
            match = next((i for i in existing if i["title"].startswith(prefix)), None)
            if match:
                print("Already exists:", match["url"])
                continue
            body = f"## User story\n{s['story']}\n\n**Sprint:** 1 | **Estimate:** {s['points']} story points | **Priority:** High\n\n## Acceptance criteria\n" + "\n".join(f"- [ ] {item}" for item in s["criteria"]) + f"\n\n## Dependencies\n{s['dependencies']}\n\n## Definition of done\nAcceptance criteria met; relevant checks passed; documentation updated; PR reviewed and merged.\n"
            print(gh("issue", "create", "--repo", REPO, "--title", f"{prefix} {s['title']}", "--body", body).strip())
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.stderr or str(exc)) from exc


if __name__ == "__main__":
    main()
