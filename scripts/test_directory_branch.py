"""The directory build (the `directory` branch) carries nothing the Claude plugin directory refuses from us."""
import json
import os
import re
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
# Since Dec 15 (0.9.28) a word check reads every file of the plugin folder, so the build keeps only what Claude Code
# loads. A new file goes on this list once its text is clear of DENIED.
KEPT = {".claude-plugin/plugin.json", "README.md", "skills/alchemist/SKILL.md", "skills/build/SKILL.md",
        "skills/status/SKILL.md"}
# Our reading of that check's own list of what it flags; the directory doesn't publish its words, so a pass here is
# no promise. Commands and install steps, variables, settings, credentials and agent file names, hook names, options,
# character codes, and links whose target has a space.
DENIED = re.compile(
    r"\$[A-Za-z_{(]|\b(npm|npx|pnpm|yarn|bunx|uvx|pipx?|brew|curl|wget|bash|sudo|chmod|git clone|codex \w+|claude -p)\b"
    r"|[Ii]nstall|[Dd]ownload|(?<![-\w])--[a-z]|\.env\b|\.mcp\.json|settings\.json|\.gitignore"
    r"|\b(CLAUDE|AGENTS|GEMINI)\.md\b|SessionStart|PreToolUse|PostToolUse|UserPromptSubmit|&#?\w+;|\bwindow\."
    r"|\]\([^)\n]*\s[^)\n]*\)|\b[A-Z][A-Z0-9]*(_[A-Z0-9]+)*_(KEY|TOKEN|SECRET|PASSWORD)\b"
    r"|(?<![\w/])/(mcp|plugin)\b|\bshell\b|<[Ss]cript\b|next/script")
# The wording this build's skills lost to that check (first two lines, as main had it), then one more of each kind.
# Value: protects=DENIED flags each kind of text the word check refuses, incl. the wording this change took out;
# fails_when=a DENIED edit stops matching a kind, or a credential variable's name gets no match;
# why_new=a clean build passes the word assert below whether DENIED works or not; seam=none;
# no_claim=the directory's own word list (unpublished; DENIED is our reading of it)
REFUSED = ["Request: $ARGUMENTS", "`codex mcp login alchemist` (Codex)", "in their CLAUDE.md,", "AGENTS.md or",
           "GEMINI.md.", "reads `OLBRAIN_API_KEY` from the", "(`.env.local`, `.env`, host", "is in `.gitignore` first",
           "npx skills add", "Install the plugin", "Download it", "pass --force", "in settings.json",
           "a .mcp.json file", "the PostToolUse hook", "Q&amp;A", "window.location", "[the guide](docs/my guide.md)",
           # Dec 17 (7d6f06d), refused as install text in the skill; the check didn't say which words.
           "`/mcp` (Claude Code)", "`/plugin` → alchemist", "run in their own shell", "with `next/script` for",
           "(`<Script src=\"…\" />`)",
           # Value: protects=DENIED flags a plain HTML <script> tag, not only Next.js's <Script>;
           # fails_when=DENIED's [Ss] is narrowed to S; why_new=the rows above only have <Script; seam=none;
           # no_claim=that the directory refuses a lowercase tag (its word list is unpublished)
           "paste the `<script>` tag"]
# Since Dec 21 (0.9.29), with the plugin live, a changed file holding a web address is refused as well (the skill's
# addresses, below). The skills get no addresses; README.md and plugin.json keep the links the listing shows.
WEB = re.compile(r"https?://|\bwww\.|\b[\w-]+\.(com|ai|io|dev|org|net)\b|\blocalhost\b")
# Value: protects=WEB flags each kind of address the skill held when 0.9.29 and 0.9.30 were refused;
# fails_when=a WEB edit stops matching one; why_new=a clean build passes the skills assert below whether WEB works or
# not; seam=none; no_claim=that the directory refuses a bare domain (its word list is unpublished)
WEB_REFUSED = ["http://localhost with", "`https://webhook.olbrain.com/api/agents/<agent_id>/upload`",
               "(in claude.ai: Customize", "invites happen in https://noesis.olbrain.com,"]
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
    missed = [s for s in REFUSED if not DENIED.search(s)] + [s for s in WEB_REFUSED if not WEB.search(s)]
    assert not missed, f"DENIED no longer flags these, so a build that passes it proves nothing about them: {missed}"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        plugin = [f for f in build(tmp) if f.startswith("plugins/alchemist/")]
        assert {f.removeprefix("plugins/alchemist/") for f in plugin} == KEPT, sorted(plugin)
        refused = [f for f in plugin if Path(f).suffix.lower() not in ALLOWED or (tmp / f).read_bytes()[:2] == b"#!"]
        assert not refused, f"the directory would refuse these; take them out in {WORKFLOW.name}: {refused}"
        words = {f: sorted({m.group() for m in DENIED.finditer((tmp / f).read_text())}) for f in plugin}
        words = {f: w for f, w in words.items() if w}
        assert not words, f"the directory's word check would likely refuse these; reword them: {words}"
        web = {f: sorted({m.group() for m in WEB.finditer((tmp / f).read_text())}) for f in plugin if "/skills/" in f}
        web = {f: w for f, w in web.items() if w}
        assert not web, f"the directory refuses a changed skill that holds a web address; reword them: {web}"
        assert "screens" not in (tmp / "plugins/alchemist/skills/alchemist/SKILL.md").read_text().lower()
        # The cut runs from the Screens heading to the end of the file, so that section has to stay the last one.
        # Value: protects=the build's skill is main's skill minus only its last section, Screens;
        # fails_when=a section is added after Screens on main, or the cut starts above its heading;
        # why_new=the "screens" assert above only proves that section is gone, not that nothing else went with it;
        # seam=none; no_claim=the lines the build rewrites (the word assert above covers those)
        built, source = ((d / "plugins/alchemist/skills/alchemist/SKILL.md").read_text().split("\n") for d in (tmp, ROOT))
        at = next(n for n, line in enumerate(source) if line.startswith("## ") and "Screens" in line)
        kept, cut = source[:at], source[at:]
        headings = [line for line in cut if line.startswith("## ")]
        last = [line for line in kept if line.strip()][-1]
        assert headings == cut[:1] and [line for line in built if line.startswith("## ")] == \
            [line for line in kept if line.startswith("## ")] and [line for line in built if line.strip()][-1] == last, \
            f"the build must cut the skill's Screens section and nothing else; main's cut takes {headings}"
        manifest = json.loads((tmp / "plugins/alchemist/.claude-plugin/plugin.json").read_text())
        assert "hooks" not in manifest and "icon" not in manifest, sorted(manifest)
        assert manifest["mcpServers"]["alchemist"]["url"], manifest
    print("directory branch ok")


if __name__ == "__main__":
    main()
