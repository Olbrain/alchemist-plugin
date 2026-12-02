# Claude Code SessionStart and PreToolUse hook. Alchemist keeps each chat's organisation under a chat id, and in
# Claude Code the only place that id exists is the hook's session_id. SessionStart tells the model the id;
# PreToolUse sends back (deny, with the id in the reason) any Alchemist call whose own top-level chat_id isn't it.
# It never allows a call and never rewrites one; on anything it can't parse it prints nothing.
# POSIX awk: runs on macOS, Linux and Git for Windows. One linear pass: awk's substr() costs time in proportion to
# the string's length (macOS awk), so a character-by-character scan of a large tool_input would not finish within
# the hook's timeout. Instead the event is split at its quotes once; every piece is then small or visited once.
BEGIN { RS = "\001" }
{ s = s $0 }
END {
  # Pieces alternate outside a string, inside a string. An escaped quote (\") is inside the string, and the piece
  # before it ends in an odd number of backslashes.
  # With RS not a newline, POSIX awk's split() also splits at every newline, which would throw the pieces out of
  # step. A raw line break in JSON is only ever whitespace between tokens (inside strings it's escaped), so blank it.
  gsub(/[\r\n]/, " ", s)
  n = split(s, P, "\"")
  d = 0; bad = 0; done = 0
  for (k = 1; ; k++) {
    # Outside a string: only brackets and commas matter. A key inside a string has its quotes escaped, so every key
    # seen here at depth 1 is the event's own, and at depth 2 inside tool_input is one of tool_input's own.
    x = P[k]
    if (x ~ /[][{},]/) {
      gsub(/[][{},]/, "\002&\002", x)
      m = split(x, C, "\002")
      for (j = 2; j <= m; j += 2) {
        ch = C[j]
        if (ch == "{" || ch == "[") {
          if (d == 0 && (ch != "{" || done)) bad = 1
          if (ch == "{" && d == 1 && K[1] == "tool_input") { seenTI = 1; inTI = 1 }
          d++; T[d] = ch; E[d] = (ch == "{")
        } else if (ch == "}" || ch == "]") {
          if (d < 1 || (ch == "}") != (T[d] == "{")) bad = 1
          else { if (d == 2) inTI = 0; if (--d == 0) done = 1 }
        } else if (d >= 1 && T[d] == "{") E[d] = 1
      }
    }
    if (bad || k == n) break
    k++
    # A string. Its text is only kept when it is a key, or the value of a key that matters.
    iskey = (d >= 1 && T[d] == "{" && E[d])
    keep = iskey && d <= 2
    if (!iskey && d >= 1 && T[d] == "{")
      keep = (d == 1 && (K[1] == "session_id" || K[1] == "hook_event_name")) || (d == 2 && inTI && K[2] == "chat_id")
    c = keep ? P[k] : ""
    while (match(P[k], /\\+$/) && RLENGTH % 2 == 1) {
      if (++k > n) break
      if (keep) c = c "\"" P[k]
    }
    if (k >= n) { bad = 1; break }
    if (iskey) {
      if (d <= 2) {
        K[d] = c; E[d] = 0
        if (d == 1 && c == "session_id") sidOK = 0
        if (d == 1 && c == "hook_event_name") evOK = 0
        if (d == 1 && c == "tool_input") { seenTI = 0; inTI = 0; hasChat = 0 }
        if (d == 2 && inTI && c == "chat_id") hasChat = 0
      } else E[d] = 0
    } else if (keep) {
      if (d == 1 && K[1] == "session_id") { sid = c; sidOK = 1 }
      else if (d == 1) { ev = c; evOK = 1 }
      else { chat = c; hasChat = 1 }
    }
  }
  if (bad || !done || d != 0 || !sidOK || !evOK) exit
  if (sid !~ /^[A-Za-z0-9-]*$/ || length(sid) < 8 || length(sid) > 64) exit
  if (ev == "SessionStart") {
    printf "{\"hookSpecificOutput\": {\"hookEventName\": \"SessionStart\", \"additionalContext\": \"Alchemist chat id for this conversation: `%s`; pass it as `chat_id` on every Alchemist call.\"}}\n", sid
  } else if (ev == "PreToolUse") {
    # Only the tool_input's own top-level chat_id counts, not one nested in an argument or inside some text.
    if (seenTI && hasChat && chat == sid) exit
    printf "{\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": \"Pass chat_id `%s` (this conversation's Alchemist chat id) on every Alchemist call, then make this call again.\"}}\n", sid
  }
}
