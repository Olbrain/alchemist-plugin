<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/olbrain-mark-light.png">
    <img src="assets/olbrain-mark-dark.png" alt="Olbrain" width="64">
  </picture>
</p>

<h1 align="center">Alchemist</h1>

<p align="center"><code>OLBRAIN · AGENT BUILDER</code></p>

<p align="center">
  <b>Describe an AI agent in plain words. Your coding agent builds it, tests it and puts it live.</b><br>
  Chat agents, automatic jobs and teams of agents on website chat, WhatsApp, Shopify, Microsoft Teams and your phone number,
  built from Claude Code, Codex, Grok Build (formerly Cursor), Antigravity, GitHub Copilot or claude.ai.
</p>

<p align="center">
  <a href="https://github.com/Olbrain/alchemist-plugin/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Olbrain/alchemist-plugin?style=flat-square&label=%E2%AD%90%20stars&color=000000"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-000000?style=flat-square"></a>
  <a href="#install"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-000000?style=flat-square"></a>
  <a href="#codex"><img alt="Codex" src="https://img.shields.io/badge/Codex-MCP-000000?style=flat-square"></a>
  <a href="#antigravity"><img alt="Antigravity plugin" src="https://img.shields.io/badge/Antigravity-plugin-000000?style=flat-square"></a>
  <a href="#cursor"><img alt="Grok Build plugin" src="https://img.shields.io/badge/Grok%20Build-plugin-000000?style=flat-square"></a>
  <a href="#github-copilot"><img alt="GitHub Copilot plugin" src="https://img.shields.io/badge/GitHub_Copilot-plugin-000000?style=flat-square"></a>
  <a href="#claudeai-and-claude-code-on-the-web"><img alt="claude.ai connector" src="https://img.shields.io/badge/claude.ai-connector-000000?style=flat-square"></a>
  <a href="https://alchemist.olbrain.com/mcp/"><img alt="MCP: streamable HTTP" src="https://img.shields.io/badge/MCP-streamable_HTTP-000000?style=flat-square"></a>
  <a href="https://mcptry.com/servers/com.olbrain/alchemist"><img alt="mcptry" src="https://mcptry.com/badge/com.olbrain/alchemist"></a>
  <a href="https://mcprush.com/to/olbrain-alchemist-mcp?ref=badge"><img alt="MCPRush" src="https://mcprush.com/badge/olbrain-alchemist-mcp/compact.svg"></a>
  <a href="https://www.tensorblock.co/mcp/servers/github-olbrain-alchemist-plugin-c696d974"><img alt="Indexed on TensorBlock MCP Index" src="https://mcp-index.tensorblock.co/v1/servers/github-olbrain-alchemist-plugin-c696d974/badge.svg"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#why-alchemist">Why</a> ·
  <a href="#install">Install</a> ·
  <a href="#how-a-build-works">How a build works</a> ·
  <a href="#capabilities">Capabilities</a> ·
  <a href="#commands-and-tools">Tools</a> ·
  <a href="#privacy-and-security">Privacy</a> ·
  <a href="https://docs.olbrain.com">Docs</a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="A real Claude Code session, sped up: the user asks for a website support agent; Claude reads the project, Alchemist asks to approve the brief and the plan, builds and tests the agent, asks before publishing, and the agent answers on the website chat and appears as a diagram" width="880">
  <br>
  <sub>A real session, sped up: from one sentence to a tested support agent live on a website.</sub>
</p>

---

## Quick start

In Claude Code:

```
/plugin marketplace add Olbrain/alchemist-plugin
/plugin install alchemist@alchemist
```

Run `/mcp`, pick **alchemist** and sign in (new to Olbrain? choose **Create account**). Then say
*"Get started with Alchemist"*: it shows what you can build and asks what you need. If you already
know, describe it:

```text
Use Alchemist to build a chat agent for our website that answers pricing questions
from our FAQ and hands refunds to support@acme.com.
```

Other apps: [Codex](#codex) · [Grok Build](#cursor) · [Antigravity](#antigravity) ·
[GitHub Copilot](#github-copilot) · [claude.ai](#claudeai-and-claude-code-on-the-web)

## Why Alchemist

- **Real agents, not demos.** Chat agents, jobs that run on a schedule, a webhook, an email or
  a new file, and teams of agents that hand each question to the right specialist. They answer
  on website chat, WhatsApp, Shopify storefront chat, Microsoft Teams and your phone number.
- **Built from your project.** Start your coding agent in the folder with your docs, site or
  code. It drafts the brief, plan and tests from what's there and asks only for what it can't find.
- **Tested before they ship.** Your coding agent writes the tests; Alchemist runs them on the
  draft and grades them. A job gets a live run on a real input before it publishes.
- **Checked at every step.** Brief, plan, build, test, publish: Alchemist hands out one stage
  at a time and refuses a step taken out of order.
- **You stay in charge.** Nothing goes live without an approval card. You decide which cards
  Claude answers for you; anything that can't be undone always needs your own yes.
- **Open plugin.** The skills, commands and the [agent canvas](#claude-code) in this repo are
  MIT licensed: read them, copy them, improve them.

Every agent runs on Olbrain and stays visible in [Noesis](https://noesis.olbrain.com),
Olbrain's console, where your team can open, review and change it.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-team-dark.png">
    <img src="assets/diagram-team-light.png" alt="Diagram of Olbrain's First Agent team: WhatsApp and website chat reach one front door, which asks four specialist agents: Pre-Sales, Investor Relations, Media Relations and Technical Support" width="880">
  </picture>
  <br>
  <sub>Olbrain's own front door, built with Alchemist: one team of agents on WhatsApp and website chat.</sub>
</p>

## Install

### Claude Code

```
/plugin marketplace add Olbrain/alchemist-plugin
/plugin install alchemist@alchemist
```

Then run `/mcp`, pick **alchemist** and sign in with your Olbrain account. New to Olbrain?
Choose **Create account** on the sign-in page.

Claude Code doesn't update plugins from a GitHub marketplace on its own. To get new versions
automatically, open `/plugin`, go to **Marketplaces**, pick **alchemist** and turn on
auto-update. Or update when you like with `claude plugin update alchemist@alchemist` in a
terminal, then `/reload-plugins`. Once a day, when a session starts, the plugin checks GitHub
for a newer version and tells you if there is one; it sends nothing about you. Set
`ALCHEMIST_NO_UPDATE_CHECK=1` to turn that off.

<details>
<summary>Stop Claude Code asking each time it checks on a build</summary>

Claude Code asks before every tool call. To stop it asking each time Claude checks on a
build, allow these five tools once under `/permissions` (they read; `alchemist_state` also
marks the build's news as seen, and Claude shows it to you):
`mcp__plugin_alchemist_alchemist__whoami`, `mcp__plugin_alchemist_alchemist__alchemist_builds`,
`mcp__plugin_alchemist_alchemist__alchemist_build`,
`mcp__plugin_alchemist_alchemist__alchemist_capabilities` and
`mcp__plugin_alchemist_alchemist__alchemist_state`. Leave the rest asking, including
`alchemist_do` and `alchemist_answer`: they take build steps, answer cards or change your
organisation.

</details>

To see an agent drawn in a pane beside the chat, also install the canvas:

```
/plugin install alchemist-canvas@alchemist
```

It draws the agent whenever Claude shows it, and redraws it when a publish or make-live
card arrives, with new, changed and removed parts marked. `/agent-canvas` opens the pane
when the terminal is too narrow for it to open by itself. It needs a Claude Code build
with plugin panes; older builds and Codex skip it.

### Codex

Install **Alchemist** (by Olbrain) from the OpenAI plugin directory, which serves Codex and ChatGPT:
[chatgpt.com/plugins/plugin_asdk_app_6ae0b1249a888191ac551144ac1819fb](https://chatgpt.com/plugins/plugin_asdk_app_6ae0b1249a888191ac551144ac1819fb).
It brings the Alchemist skills and connects the MCP server. Sign in with your Olbrain account
when asked. The directory can be a release behind this repository while OpenAI reviews one.

Or connect the server by hand:

```
codex mcp add alchemist --url https://alchemist.olbrain.com/mcp/
codex mcp login alchemist
```

With the server added by hand, you can copy the `plugins/alchemist/skills/alchemist` folder to
`~/.agents/skills/alchemist` so Codex follows the same workflow as Claude, including when to
continue a build and when to start a new one. Without it, the server's own instructions carry
the same rule. A copied skill does not update itself: copy it again after each release.

### Antigravity

```
agy plugin install https://github.com/Olbrain/alchemist-plugin/tree/main/plugins/alchemist
```

Or in the Antigravity app: **Customizations → Plugins → Install from URL** with the same URL.
This installs the Alchemist skills and connects the MCP server. Sign in with your Olbrain
account when Antigravity asks; if it doesn't, open `/plugin`, expand **alchemist** under
Installed and choose **Sign in**.
For headless runs (`agy -p`), allow Alchemist's tools under `permissions.allow` in
`~/.gemini/antigravity-cli/settings.json`. Antigravity names the server `alchemist_alchemist`, so
the rules read `mcp(alchemist_alchemist/alchemist_state)`, and the same for `alchemist`,
`alchemist_do` and `alchemist_build`. Leave out `alchemist_answer` so approval cards wait for you.
Walkthrough with a real session: [Build a customer-facing AI agent from Google Antigravity](https://olbrain.com/blog/build-a-customer-facing-ai-agent-from-google-antigravity/).
The canvas is Claude Code only.

<a id="cursor"></a>

### Grok Build (formerly Cursor)

Install **alchemist** from the Grok Build plugin directory:
[the Alchemist listing](https://cursor.directory/plugins/alchemist). Sign in with
your Olbrain account when Grok Build asks, or from the alchemist row in **Customize**.
A team admin can also add this repository in **Dashboard → Plugins & MCPs → Import from Repo**
(`https://github.com/Olbrain/alchemist-plugin`).
The canvas is Claude Code only.

### GitHub Copilot

```
copilot plugin marketplace add Olbrain/alchemist-plugin
copilot plugin install alchemist@alchemist
```

This installs the Alchemist skills and connects the MCP server in Copilot CLI. Ask Copilot to use
Alchemist and sign in with your Olbrain account when the browser opens.
The canvas is Claude Code only.

### claude.ai and Claude Code on the web

Add a custom connector with the URL `https://alchemist.olbrain.com/mcp/`
(Customize → Connectors → Add custom connector; on Team and Enterprise plans an owner adds it
under Organization settings → Connectors). Then click **Connect** and sign in.

> If Alchemist saves you time, [a ⭐ on this repo](https://github.com/Olbrain/alchemist-plugin/stargazers)
> helps other people find it.

## How a build works

| Stage | What happens | Your call |
| --- | --- | --- |
| `01`&nbsp;Brief | Your coding agent drafts what you asked for (who the agent serves, what it does, what it must not do) from your words and your project; Alchemist checks it. | Approve or change it |
| `02`&nbsp;Plan | Your coding agent drafts the agents, steps, channels and tools; Alchemist checks it. | Approve or change it |
| `03`&nbsp;Build | Alchemist builds the agent, connects its tools and knowledge, and reviews the setup for gaps and contradictions. | Sign in to tools or add keys when a card asks |
| `04`&nbsp;Test | Your coding agent writes the tests; Alchemist checks them, runs them on the draft and grades them. A job gets a live run on a real input first. | Run the live test, or not yet |
| `05`&nbsp;Publish | The tested version is published. In an enterprise organization a new agent starts a 30-day free trial; elsewhere it is pay as you go. | Publish, or not yet |
| `06`&nbsp;Go&nbsp;live | Embed code, API and SDK steps, or the channel it answers on. | You run the commands |

As it goes, Claude tells you which of the five phases the build is in (plan, build, review,
test, go live), what each phase will do, and each step before and after it runs. In Claude Code
the plugin also prints the phase itself when it changes, so you see it even when Claude doesn't say it.

Alchemist gives one stage at a time and refuses a step taken out of order. Builds started in
Noesis, and plugin builds while Olbrain moves accounts over, are still planned by Alchemist's
own model through the `alchemist` tool; the skill switches by itself.

On a build Claude plans, each agent has a budget: six passes per fix round, a stop after
three passes in a row without a gain, four failed compiles and 120 draft test runs. When a
build reaches one, Claude shows the best result so far and asks whether to continue (two
more passes). A stronger model usually gets a build through its tests first time.

Before Alchemist publishes an agent, makes it live, merges agents or changes how one behaves,
it stops and asks you. Claude tells you what it will build and asks *"Go ahead?"* on the brief
and the plan, in every mode. Fixes and new skills on a draft it does itself and tells you what
changed; to be asked about those too, say so in the chat or in your `CLAUDE.md`, `AGENTS.md` or
`GEMINI.md`. Everything else comes as an **approval card** that is yours to answer: anything that
publishes, makes a version live, runs a job test that really sends, connects a channel, account
or folder, sets who is told of a hand-off, starts builds, retires tests, changes or removes an
agent, or deletes.
Anything that reaches your customers (publishing, making a version
live, ending a trial, a lesson, a schedule change), removing an agent, forgetting a customer,
renaming or moving an agent, and changing a job's email address always need your own yes. Claude Code shows the card in its own dialog for you to confirm (type the agent's
name for anything that can't be undone); other apps give you a link to answer it in the
browser. If Claude Code gives you a link instead, run `/mcp` and reconnect Alchemist.
If Claude Code blocks an answer, answer the card on its build page, or allow the tool with
`/permissions`: `mcp__plugin_alchemist_alchemist__alchemist_answer` when installed as the plugin,
`mcp__claude_ai_Alchemist__alchemist_answer` when added as a claude.ai connector.

## Use it

- Ask in plain words: *"Use Alchemist to build an agent that answers questions about our
  pricing and hands refunds to a person."*
- `/alchemist:build <what the agent should do>` starts a build.
- `/alchemist:status` shows your account, organisation, builds and any cards waiting on you.
- *"Pick up my support agent build"*: Claude finds your build by name and carries on. Builds are
  private to you; a teammate changes your published agent in a new build of their own. Anything
  waiting on you comes first, and Claude doesn't start a duplicate.
- *"Put my support agent on my website"* or *"call my intake job when our signup form is
  sent"*: Claude adds the chat snippet, or a server route that calls the agent, to your
  project. It never puts your API key in browser code.
- *"Show me my support agent"*: Claude draws it as a read-only diagram (example below).
- *"What can Alchemist do?"* or *"Can it answer calls on our phone number?"*: Claude checks
  the live capability list before saying yes or no.
- *"Where is my ticket TKT-…?"* or *"Raise a ticket: our webhook job didn't run"*: Alchemist
  handles your Olbrain support tickets in the same session.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-chat-dark.png">
    <img src="assets/diagram-chat-light.png" alt="Diagram of the Myra chat agent: it hears from website chat, WhatsApp and Slack, checks its guardrails, consults its knowledge file and replies" width="880">
  </picture>
  <br>
  <sub>A chat agent's diagram: where it hears from, what it checks, what it consults and how it ends.</sub>
</p>

## Best practices

Also on [docs.olbrain.com](https://docs.olbrain.com/alchemist#best-practices).

- **Say who it serves and where it stops.** Name who the agent talks to, what it does, what it
  must never do and when it hands over to a person. Add a few questions real customers ask:
  they become its tests.

  ```text
  Use Alchemist to build a chat agent for our website visitors. It answers pricing and
  delivery questions from our FAQ, never promises discounts, and hands refunds to
  support@acme.com. Customers often ask: "Do you deliver on Sundays?" and
  "Can I change my order after paying?"
  ```

- **Build from your project.** Start Claude Code or Codex in the folder that holds your docs,
  site or code. Your coding agent drafts the brief, plan and tests from it, and asks you only
  for what it can't find.
- **Decide which cards Claude answers.** Put the rule in `CLAUDE.md`, `AGENTS.md` or
  `GEMINI.md` (see [How a build works](#how-a-build-works)). Removing an agent, forgetting a
  customer and publishing despite failing tests always need your own yes: in Claude Code's
  dialog, or in the browser.
- **Continue a build; don't start another.** Say *"pick up my support agent build"*; a card
  waiting on you comes first. `still_running` is not an error: don't send the request again.
  To change a published agent, ask for the change: customers keep the live version until the
  new one is tested and published.
- **Ask before ruling something out.** *"Can Alchemist …?"* checks the live capability list.
  Charts in the chat, PowerPoint, PDF, Word and Excel files, and a job's multi-sheet Excel
  workbook are built in. What really can't be built yet, Alchemist reports to the Olbrain
  team itself.
- **Give a job a real input.** Share one real example of what starts it (a webhook body, an
  email, a file): its live test runs on it before you publish. Say whether a list is one piece
  of work or many: a report or workbook from a whole list is one run, each invoice in an email
  is a run of its own. A job that does nothing with its input fails its test.
- **Let the tests drive fixes.** Fix what a failing test shows, then test again. Don't start a
  new build to reset a budget; a stronger model usually gets through first time.
- **Keep keys out of the chat.** Cards collect keys, passwords and signing secrets in the
  browser. If one is pasted into the chat, rotate it. Keep your Olbrain Access Key on your
  server, never in browser code.
- **Read errors by their code**, not their words ([Error codes](#error-codes)).
  `service_unavailable` is an outage on Olbrain's side: the build is kept, so wait, then say
  *"continue"*. `build_paused`: your organisation has to pay first; the
  message says where.
- **Review it once it's live.** *"Review how my support agent did this week"*: Alchemist reads
  real conversations, groups what went wrong, turns failures into tests and proves a fix on
  them before you publish it.

## Capabilities

Ask Claude *"What can Alchemist do?"* for the full, current list: it reads
`alchemist_capabilities` live, so it is never out of date.

You don't pick a type of agent. Describe the work; Alchemist decides.

| Agent | What it is |
| --- | --- |
| **Chat agent** | One person talks to it, turn by turn, in chat or by voice. |
| **Automatic job** | Runs by itself with nobody talking to it. Steps can wait hours or days, stop for a named person's approval (with reminders), call APIs and tools, and notify people. |
| **Team of agents** | One front door hands each question to the specialist that owns it, and can start automatic jobs. Customers reach it on website chat or WhatsApp. |
| **Research agent** | A person asks for a report in Noesis; it researches the sources and emails the report. A scheduled job can run it too. |

A job starts on a schedule, a webhook (Stripe, Shopify, GitHub and other signed senders), an
email, a team's front door, or a new file in a Google Drive, cloud storage bucket, Dropbox or
OneDrive folder. Agents answer on website chat, WhatsApp, Shopify storefront chat, your phone
number and Microsoft Teams. They use tools from Olbrain's connector catalog, any REST API or
your own MCP server, and answer from their knowledge files. Every agent gets a setup review
and tests before it publishes. Anything Alchemist can't build yet goes to the Olbrain team as
a request, with an id you can follow up on.

## Commands and tools

<details>
<summary>2 slash commands and 16 MCP tools</summary>

| Command | What it does |
| --- | --- |
| `/alchemist:build <description>` | Start a build |
| `/alchemist:status` | Your account, organisation, builds and waiting cards |

| Tool | What it does |
| --- | --- |
| `whoami` | Who you are signed in as, and your organisations. Sets up your first one by itself |
| `create_org` | Create another organisation and make it active |
| `select_org` | Switch the organisation this chat builds in (only this chat moves; new chats and tabs start there) |
| `list_members` | Who is in your organisation |
| `alchemist` | Start a build or add your words to one; on builds Alchemist's own model runs, one builder turn |
| `alchemist_state` | Where a build stands: its stage, the steps allowed next, waiting cards, budget and news. Marks the news it returns as seen |
| `alchemist_do` | Take one allowed build step (write the brief, build, write tests, run them, raise a card) |
| `alchemist_answer` | Send your choice on an approval card |
| `alchemist_builds` | List your builds, each with a state (running, needs you, stale, in progress, inactive, completed, published, archived, idle) and a readable label |
| `alchemist_build` | One build: its plan, agents, waiting cards and next step; with `wait`, follows a running turn and says what Alchemist, Cortex and Synapse did |
| `alchemist_edit_build` | Rename a build, or archive it (and bring it back), with an optional reason |
| `alchemist_rate_build` | Rate how a build session went (up or down, with an optional comment) |
| `alchemist_stop` | Stop the turn a build is running |
| `alchemist_connect` | Put a live agent on your website or call it from your code |
| `alchemist_capabilities` | What Alchemist can build and do, read live |
| `alchemist_show_agent` | One agent, or one of its published versions, as a read-only diagram |

Inviting people and joining an organisation happen in [Noesis](https://noesis.olbrain.com).
Every build can also be opened there.

</details>

## Error codes

<details>
<summary>For anyone calling the MCP server from their own client</summary>

A failed tool call has `isError` set. Its `structuredContent`, and its text as JSON, is one envelope:

```json
{"error": {"code": "service_unavailable", "message": "Alchemist is unavailable right now. …", "retryable": true, "reference": "ab12cd34"}}
```

Branch on `code`. Show `message` to the user. `reference` (on Olbrain failures) finds the call in our logs.

| Code | Meaning | What to do | Retryable |
| --- | --- | --- | --- |
| `invalid_input` | An argument is missing or malformed | Fix it; don't resend as is | no |
| `not_found` | No such build, agent, card or organisation for this user | Re-read the build or list | no |
| `conflict` | Clashes with the current state (an `op_id` reused, a name taken) | Re-read, then change the call | no |
| `forbidden` | The user's role doesn't allow it | An owner or admin changes it in Noesis | no |
| `no_organisation` | No organisation selected | `whoami`, then `select_org` if it shows any | no |
| `org_unavailable` | The chat's (or a build's) organisation can't be used any more | `whoami`, then `select_org` (for a build: pick another build) | no |
| `limit_reached` | An account limit (organisations per user) | Tell the user | no |
| `insufficient_credits` | No organisation of the user's pays for this build | Show the message, then stop | no |
| `session_ended` | The Olbrain sign-in ended | Sign in to Alchemist again | no |
| `unauthorized` | No signed-in user on the call | Sign in | no |
| `unknown_tool` | No tool by that name | Use a listed tool | no |
| `rate_limited` | Too many calls | Wait, then call once more | yes |
| `service_unavailable` | Olbrain or its model provider failed; nothing the user did | Tell the user; don't retry in a loop | yes, later |
| `internal_error` | A bug in Alchemist | Give the user the `reference` | no |

The same names are used inside results that succeed as calls:

- **A build's `errors[]`** (`{code, message}`): `service_unavailable`, `insufficient_credits` (with `topup_url`), `too_many_turns` (three builds already running), `stream_dropped` (follow the build with `alchemist_build`; the turn may still be running), `stream_failed`.
- **A step's `op`** (`alchemist_do`, `alchemist_answer`): `status` is `done`, `refused` or `busy`. A refused step was never run: `reason` is the code and `fix` says what to do first. A step that ran but failed is `done` with a `result` of `{ok: false, error, hint}`: `error` is the code and `hint` says what to fix. Either way, retry once after fixing it, never unchanged. `provider_unavailable` means the same as `service_unavailable`.
- **Statuses, not errors:** `still_running` and `queued` (follow with `alchemist_build` `wait`), `busy` (wait, then send the same call with the same `op_id`), `already_started` (that `request_id` already made the build).

</details>

## Privacy and security

- Every tool call goes to `https://alchemist.olbrain.com`, which acts as you in Olbrain. It
  keeps your Olbrain sign-in encrypted so you stay signed in; remove the connection to end it.
- Keys and passwords for tools never pass through the chat. Approval cards collect them into
  your organisation's vault.
- Nothing goes live or merges without an approval card. Publishing, making a version live and
  what can't be undone need your own yes in Claude Code's dialog or your browser: Alchemist
  refuses them from Claude alone. Claude does draft fixes and new skills itself (see
  [How a build works](#how-a-build-works)). Outside auto mode, Claude Code also asks your
  permission before sending each answer.
- When the platform can't do something you need, Claude shows you the feature request it would
  send the Olbrain team and sends it only on your yes.
- Draft test runs, probes and compiles are counted per person per day, to keep builds
  within their budget. Pricing does not change.
- Once an agent is live, its go-live steps call Olbrain's agent API at
  `https://webhook.olbrain.com` with your organisation's API key — to test it, upload a file
  for a job, start a job, or from the server route Claude adds to your app. You run those
  commands yourself, and the key stays in your own environment.

Olbrain's [privacy policy](https://olbrain.com/privacy.html) and
[terms](https://olbrain.com/terms.html).

## Contributing

Found a bug, or asked for an agent Alchemist couldn't build?
[Open an issue](https://github.com/Olbrain/alchemist-plugin/issues). Pull requests to the
skills, commands and canvas are welcome; `python3 scripts/check_manifests.py` must pass.

If this plugin is useful to you, [star the repo](https://github.com/Olbrain/alchemist-plugin/stargazers):
it's how other builders find it.

## Links

[olbrain.com](https://olbrain.com) · [Noesis](https://noesis.olbrain.com) ·
[Docs](https://docs.olbrain.com) · [For builders](https://olbrain.com/developers/) ·
[Support](https://olbrain.com/contact/)

## Licence

This plugin (its skills, commands and manifests) is [MIT licensed](LICENSE). The Alchemist service it connects to at alchemist.olbrain.com is not part of it: using the service is covered by Olbrain's [terms](https://olbrain.com/terms.html).
