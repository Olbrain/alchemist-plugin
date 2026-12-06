"""The directory build (the `directory` branch) carries nothing the Claude plugin directory refuses from us."""
import json
import os
import shutil
import subprocess
import tempfile
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github/workflows/directory-branch.yml"
# What the directory's automatic check takes from an organisation that isn't Verified and has no live version:
# no hooks or scripts, which includes any file starting with #! (seen Nov 25 on 0.9.21), and no images or fonts
# (seen Dec 3 on 0.9.26).
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml"}
# A committed checkout, as the workflow gets from actions/checkout.
SETUP = "git init -q && git add -A && git -c user.name=test -c user.email=test@example.com commit -qm base\n"
# Without GIT_DIR and friends (git sets them in hooks), which would point the temp repo's commands at the real one.
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def build(tmp):
    """Run the workflow's own step on a copy of the tracked files, up to the point where it would commit and push."""
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, env=ENV, capture_output=True, text=True, check=True).stdout.split("\n")
    for path in filter(None, tracked):
        if (ROOT / path).exists():
            (tmp / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, tmp / path)
    step = textwrap.dedent(WORKFLOW.read_text().split("        run: |\n", 1)[1])
    step, found, _ = step.partition("tree=$(git write-tree)")
    assert found, "the workflow step no longer has the write-tree line this test stops at"
    subprocess.run(["bash", "-ec", SETUP + step], cwd=tmp, env=ENV, check=True, timeout=60)
    return subprocess.run(["git", "ls-files"], cwd=tmp, env=ENV, capture_output=True, text=True, check=True).stdout.split()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        plugin = [f for f in build(tmp) if f.startswith("plugins/alchemist/")]
        assert "plugins/alchemist/skills/alchemist/SKILL.md" in plugin, plugin
        refused = [f for f in plugin if Path(f).suffix.lower() not in ALLOWED or (tmp / f).read_bytes()[:2] == b"#!"]
        assert not refused, f"the directory would refuse these; take them out in {WORKFLOW.name}: {refused}"
        manifest = json.loads((tmp / "plugins/alchemist/.claude-plugin/plugin.json").read_text())
        assert "hooks" not in manifest and "icon" not in manifest, sorted(manifest)
        assert manifest["mcpServers"]["alchemist"]["url"], manifest
    print("directory branch ok")


if __name__ == "__main__":
    main()
