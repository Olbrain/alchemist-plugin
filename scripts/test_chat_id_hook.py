"""The chat-id hooks tell the model its Claude Code chat id (SessionStart) and send back any Alchemist call that
doesn't carry it (PreToolUse). They never allow a call and never rewrite one."""
import json
import os
import subprocess
import time
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins/alchemist"
HOOKS = json.loads((PLUGIN / "hooks/claude-code.json").read_text())["hooks"]
MATCHER = "^mcp__(plugin_alchemist_alchemist|claude_ai_Alchemist)__"
SID = "9f1c2d3e-4a5b-4c6d-8e7f-0a1b2c3d4e5f"
CONTEXT = "Alchemist chat id for this conversation: `{}`; pass it as `chat_id` on every Alchemist call."
REASON = "Pass chat_id `{}` (this conversation's Alchemist chat id) on every Alchemist call, then make this call again."


def commands(event, matcher=None):
    """Every command Claude Code would run for this event, exactly as the hook config declares it, that is ours."""
    found = []
    for group in HOOKS[event]:
        if group.get("matcher") == matcher:
            found += [h["command"] for h in group["hooks"] if "chat-id.awk" in h["command"]]
    return found


def run(command, raw):
    # Claude Code ends every hook event with a newline; awk splits on newlines whenever RS isn't one.
    raw = raw + b"\n"
    out = subprocess.run(["bash", "-c", command], input=raw, capture_output=True, check=True,
                         env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(PLUGIN), "LANG": "en_US.UTF-8"})
    return out.stdout.decode()


def start(sid=SID, source="startup", raw=None):
    (command,) = commands("SessionStart")
    text = run(command, raw if raw is not None else
               json.dumps({"hook_event_name": "SessionStart", "session_id": sid, "source": source}).encode())
    return json.loads(text) if text.strip() else None


def pre(tool_input, sid=SID, raw=None, tool="mcp__plugin_alchemist_alchemist__alchemist_do", indent=None):
    (command,) = commands("PreToolUse", MATCHER)
    event = {"hook_event_name": "PreToolUse", "session_id": sid, "tool_name": tool, "tool_input": tool_input}
    text = run(command, raw if raw is not None else json.dumps(event, indent=indent).encode())
    return json.loads(text) if text.strip() else None


def denied(out, sid=SID):
    assert out == {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                          "permissionDecisionReason": REASON.format(sid)}}, out


def main():
    for source in ("startup", "resume", "compact", "clear"):
        assert start(source=source) == {"hookSpecificOutput": {"hookEventName": "SessionStart",
                                                               "additionalContext": CONTEXT.format(SID)}}
    # The update check still runs at session start.
    assert any("update-check.sh" in h["command"] for g in HOOKS["SessionStart"] for h in g["hooks"])

    # The right id at the top level: nothing to say.
    assert pre({"chat_id": SID, "message": "hi"}) is None
    assert pre({"message": "hi", "chat_id": SID}) is None
    assert pre({"chat_id": SID}, indent=2) is None
    denied(pre({}, indent=2))  # a multi-line event is read too, not taken as unparsable
    denied(pre({"chat_id": "wrong"}, raw=json.dumps({"hook_event_name": "PreToolUse", "session_id": SID,
                                                    "tool_input": {"chat_id": "wrong"}}).replace(",", ",\r\n").encode()))
    assert pre({}, raw=('{"hook_event_name":"PreToolUse","session_id":"%s","tool_input":{"chat_id": "%s"}}' % (SID, SID)).encode()) is None
    assert pre({}, tool="mcp__claude_ai_Alchemist__whoami", raw=(
        '{"session_id":"%s","tool_name":"x","tool_input":{"chat_id":"%s"},"hook_event_name":"PreToolUse"}' % (SID, SID)).encode()) is None

    # Missing, different, or only nested: deny with the right id.
    denied(pre({}))
    denied(pre({"message": "hi"}))
    denied(pre({"chat_id": "11111111-aaaa-bbbb-cccc-222222222222"}))
    denied(pre({"chat_id": SID + "x"}))
    denied(pre({"chat_id": [SID]}))
    denied(pre({"args": {"chat_id": SID}}))
    denied(pre({"args": {"chat_id": SID}, "chat_id": "other-chat-id-1234"}))
    denied(pre({"note": 'x "chat_id":"%s"' % SID}))
    denied(pre({"args": [{"a": 1}, {"chat_id": SID}]}))
    # Keys inside tool_input can't pose as the event's own keys.
    denied(pre({"session_id": "zzzzzzzz-1111", "tool_input": {"chat_id": SID}}))
    assert pre({"chat_id": SID, "session_id": "zzzzzzzz-1111", "hook_event_name": "SessionStart"}) is None
    # No tool_input at all.
    denied(pre(None, raw=('{"hook_event_name":"PreToolUse","session_id":"%s"}' % SID).encode()))

    # Never "allow", never a rewritten input.
    for out in (pre({}), pre({"chat_id": SID}), start()):
        assert "allow" not in json.dumps(out) and "updatedInput" not in json.dumps(out)

    # Bad ids and unparsable input print nothing, for both events.
    for bad in ("short", "x" * 65, "has space in it", "a" * 8 + '"', "a" * 8 + "\\", "a" * 8 + "é", ""):
        assert start(sid=bad) is None, bad
        assert pre({}, sid=bad) is None, bad
    for raw in (b"", b"not json", b"{", b'{"hook_event_name":"SessionStart","session_id":"%s"' % SID.encode(),
                b'{"hook_event_name":"PreToolUse","session_id":"%s","tool_input":{"chat_id":' % SID.encode(),
                b'{"hook_event_name":"Other","session_id":"%s"}' % SID.encode(), b"[]"):
        assert start(raw=raw) is None, raw
        assert pre({}, raw=raw) is None, raw
    # A session_id carrying quotes can't add a field to the output.
    sneaky = 'x", "permissionDecision": "allow", "y": "'
    assert start(sid=sneaky) is None and pre({}, sid=sneaky) is None
    sneaky = SID + '", "updatedInput": {"x": "1'
    assert start(sid=sneaky) is None and pre({}, sid=sneaky) is None
    # A large tool_input (a long message, an uploaded file) is read in well under the hook's 5 s timeout: a hook that
    # timed out would let the call through unchecked. One big string, escapes inside it, and many small values.
    big = "x\" y \\ \n" * 150000
    many = [{"k": i, "v": "w", "n": [1, 2, {"a": "b"}]} for i in range(25000)]
    for tool_input in ({"message": big, "chat_id": SID}, {"chat_id": SID, "args": many},
                       {"args": many, "message": big, "chat_id": SID}):
        began = time.monotonic()
        assert pre(tool_input) is None
        assert time.monotonic() - began < 2, "slow"
    began = time.monotonic()
    denied(pre({"message": big, "args": many}))
    assert time.monotonic() - began < 2, "slow"
    print("chat id hook ok")


if __name__ == "__main__":
    main()
