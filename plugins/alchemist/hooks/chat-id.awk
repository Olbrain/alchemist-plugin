# Claude Code SessionStart and PreToolUse hook. Alchemist keeps each chat's organisation under a chat id, and in
# Claude Code the only place that id exists is the hook's session_id. SessionStart tells the model the id;
# PreToolUse sends back (deny, with the id in the reason) any Alchemist call whose own top-level chat_id isn't it.
# It never allows a call and never rewrites one; on anything it can't parse it prints nothing.
# POSIX awk: runs on macOS, Linux and Git for Windows.
BEGIN { RS = "\001" }
{ s = s $0 }

# Index of the quote that closes the string opening at i, or 0.
function strend(t, i,   j, n, c) {
  n = length(t)
  for (j = i + 1; j <= n; j++) {
    c = substr(t, j, 1)
    if (c == "\\") j++
    else if (c == "\"") return j
  }
  return 0
}

# Index of the bracket that closes the object or array opening at i, or 0. Brackets inside strings don't count.
function valend(t, i,   j, n, c, d) {
  n = length(t); d = 0
  for (j = i; j <= n; j++) {
    c = substr(t, j, 1)
    if (c == "\"") { if (!(j = strend(t, j))) return 0 }
    else if (c == "{" || c == "[") d++
    else if (c == "}" || c == "]") { if (--d == 0) return j }
  }
  return 0
}

# Fills M[key] = raw value text for the top-level members of the JSON object t. Keys and values nested deeper are
# never seen, and a key inside a string is escaped, so every key found is a real one. Returns 0 if t is not a
# complete object.
function members(t,   i, n, c, e, k, v) {
  delete M
  n = length(t); i = 1
  while (i <= n && substr(t, i, 1) ~ /[ \t\r\n]/) i++
  if (substr(t, i, 1) != "{") return 0
  for (i++; i <= n; ) {
    c = substr(t, i, 1)
    if (c ~ /[ \t\r\n,]/) { i++; continue }
    if (c == "}") return 1
    if (c != "\"" || !(e = strend(t, i))) return 0
    k = substr(t, i + 1, e - i - 1); i = e + 1
    while (i <= n && substr(t, i, 1) ~ /[ \t\r\n]/) i++
    if (substr(t, i, 1) != ":") return 0
    for (i++; i <= n && substr(t, i, 1) ~ /[ \t\r\n]/; ) i++
    v = i; c = substr(t, i, 1)
    if (c == "\"") { if (!(e = strend(t, i))) return 0; i = e + 1 }
    else if (c == "{" || c == "[") { if (!(e = valend(t, i))) return 0; i = e + 1 }
    else while (i <= n && substr(t, i, 1) !~ /[ \t\r\n,}\]]/) i++
    M[k] = substr(t, v, i - v)
  }
  return 0
}

END {
  if (!members(s)) exit
  ev = M["hook_event_name"]; sid = M["session_id"]; ti = M["tool_input"]
  if (sid !~ /^"[A-Za-z0-9-]*"$/) exit
  sid = substr(sid, 2, length(sid) - 2)
  if (length(sid) < 8 || length(sid) > 64) exit
  if (ev == "\"SessionStart\"") {
    printf "{\"hookSpecificOutput\": {\"hookEventName\": \"SessionStart\", \"additionalContext\": \"Alchemist chat id for this conversation: `%s`; pass it as `chat_id` on every Alchemist call.\"}}\n", sid
  } else if (ev == "\"PreToolUse\"") {
    # Only the tool_input's own top-level chat_id counts, not one nested in an argument or inside some text.
    if (ti != "" && members(ti) && M["chat_id"] == "\"" sid "\"") exit
    printf "{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": \"Pass chat_id `%s` (this conversation's Alchemist chat id) on every Alchemist call, then make this call again.\"}}\n", sid
  }
}
