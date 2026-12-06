# Practical guide to local execution and model collaboration in Codex

[简体中文](PRACTICAL-GUIDE.zh-CN.md) · [Research report](RESEARCH-REPORT.md) · [Version and evidence matrix](CAPABILITY-MATRIX.md)

## Choose a mechanism

| Need | Mechanism | Who controls execution or sharing |
| --- | --- | --- |
| Run a known one-off command | Direct Shell | The user chooses the directory and command. Output stays in the terminal. |
| Run a known command within a CLI interaction | CLI local execution | The user issues a line-leading ! command. Review the result before later model work. |
| Repeat a fixed project task from the desktop | Desktop Actions | The maintainer configures the command and the user selects the action in the intended worktree. |
| Trigger a check at a supported lifecycle event | Hooks | The event triggers a reviewed handler under the applicable policy. |
| Reuse a model-assisted procedure | Skills | The workflow guides execution. The underlying tool validates inputs. |
| Apply repository-wide or scoped instructions | AGENTS.md | Codex loads guidance and the actual program or policy enforces controls. |
| Make a typed tool available to clients or agents | MCP | The client or model selects the tool. The server validates arguments. |
| Distribute supported capabilities together | Plugins | The operator enables the bundle under host policy. Each component governs its own behavior. |
| Build a client around distinct execution and model operations | App Server | The client chooses the RPC and what to submit. The local runtime in this study was BLOCKED. |
| Investigate an unknown cause or decide what evidence to collect | Agent-driven exploration | The user bounds the task and permissions. The agent chooses and adapts read-only steps within that scope. |

## Worked example: preview exact Git facts

Run this illustration in PowerShell in an attached worktree you have verified and are authorized to inspect. It requires Git and at least one commit. In the historical T01 fixture, the expected branch is `main` and HEAD is `624612f5b0a6e646448ecd34868c5685cdee28f2`. The fixture itself is private. Its audited prefix and full ID appear in the public metadata. [Fixture metadata](data/fixture-equivalence.json)

```powershell
$branch = git --no-optional-locks symbolic-ref --short HEAD
if ($LASTEXITCODE -ne 0 -or @($branch).Count -ne 1 -or [string]::IsNullOrWhiteSpace($branch)) {
    throw 'Expected one branch from an attached Git worktree.'
}
$commit = git --no-optional-locks rev-parse --verify 'HEAD^{commit}'
if ($LASTEXITCODE -ne 0 -or @($commit).Count -ne 1 -or $commit -cnotmatch '^(?:[0-9a-f]{40}|[0-9a-f]{64})$') {
    throw 'Expected one full Git commit object ID.'
}
$preview = [ordered]@{ branch = $branch; head_commit_id = $commit } | ConvertTo-Json
$preview
```

Check the displayed branch and full ID against the selected worktree or the expected fixture values. Keep the original fields as the authoritative result. If that answers the question, finish in the terminal. If you need interpretation, review the JSON and share only the selected facts with a separate objective, for example “Explain what these fields establish about the checked-out revision and what evidence is still needed to assess uncommitted changes. Use the supplied data only, and preserve the full ID.” This illustration uses fewer fields than the historical T03 analysis, which also required status, recent commits, a diff and a note.

## 1. Developers running a known command

**Direct Shell.** When the command and intended directory are already known, run it in your terminal. This guide uses Direct Shell to mean user-operated shell execution. The user chooses the executable and arguments, verifies the worktree and interprets the output. Git checks its arguments and the shell uses the user's current OS environment. There is no required model turn or automatic model input when running this ordinary terminal example. It has no Codex configuration cost. If the task is to find an unknown failure or decide what to inspect, give an agent the bounded investigation instead of guessing a command. An ordinary shell runs with its own permissions. Keep its operation within the task's authorized scope. Git must resolve in that shell.

```powershell
git --no-optional-locks symbolic-ref --short HEAD
$LASTEXITCODE
```

In the historical attached synthetic fixture this returns `main` and 0. In the tested detached fixture, direct Git returned 128. Treat stdout and exit status as separate observations.

**CLI local command.** If you already work in the Codex CLI and want the record in that interaction, type `!git --no-optional-locks symbolic-ref --short HEAD` as a separate CLI input. The user supplies and reviews the command. The shell and Git parse it. The CLI documents this as a local command running under current sandbox and approval rules. No model-written command is required. The 0.173.0/0.174.0 study observed logged results, and an earlier 0.173.0 projection showed subsequent model access to prior results. Use your own terminal when you need to avoid placing output in the Codex interaction. Verify the target version before relying on history behavior, exit-code propagation or approval/cancellation UI. This has little setup cost. The historical native wrapper reported 1 where direct Git reported 128. A lack of a model message or local usage record does not establish zero upstream requests. [CLI documentation](REFERENCES.md#s01--cli) · [Approvals](REFERENCES.md#s11--security) · [Native CLI projection](evidence/native-cli-observations.json)

**Desktop Local Environment Actions.** For a fixed recurring project task, create an action in the project's Local Environment using the platform-specific command or an already reviewed script. For example, give a Windows action the name `Repository Branch` and the command above, or point an action at a project-owned read-only check such as `python -B scripts/check_schema.py` if that file is an existing entry point. The maintainer selects the script and fixed arguments. The operator selects the action and checks the selected project/worktree. The script validates inputs. Use the integrated terminal for ad hoc commands or inputs that would require interpolating arbitrary text. Review the project configuration and command with the same care as any executable script. Maintain one entry per needed platform and check the runtime in the actual terminal. No model response is required to select a fixed action. Documentation places Actions in the top bar and executes them in the integrated terminal. Action-specific automatic model context and approval behavior were not established. [Local Environments and terminal](REFERENCES.md#s03--desktop)

In a 2026-12-04 public follow-up, the researcher documented the command-menu path on Desktop Codex mode **26.1123.101703**, Windows 11 Home x64 build 26200, Simplified Chinese UI. With the action already saved, open `Ctrl+Shift+P`, search for `Repository Branch`, and select `Run: Repository Branch`. The dedicated terminal showed `main` from the intended repository. The researcher did not find a top-bar or overflow entry, and keyboard shortcut slots 1–9 were unassigned. The researcher sent no additional model message. Independent upstream telemetry was unavailable. Stage 4E's earlier invocation remains BLOCKED. The observation applies to that Windows build. [Public Windows report](REFERENCES.md#c05--desktop-action-discovery)

## 2. Automation maintainers collecting reliable facts

**Reuse a script or executable.** When the required data is already available from a stable local command, prefer a fixed argv and an allowed directory over a model-generated shell string. For example, a reviewed Git summary can pin `git status --porcelain=v1 -z --untracked-files=all` and parse the NUL-delimited status for the file types it supports. Resolve the binary in the actual host and record its version and the working directory. An installed package may still be absent from that process's PATH. Define a bounded parameter contract such as a commit count from 1 to 3 and reject input that falls outside it. The runner validates output, records exit status, stdout and stderr, and reports truncation. Retain the original observation. A model is optional. Run the program locally for deterministic results, or share chosen fields with the model later. This approach trades recurrent manual effort for parser, version and fixture maintenance. Use it for known operations with stable output and an explicit success contract. For an ambiguous failure, allow non-mutating exploration under the original permissions. Program and OS trust, sandbox, path resolution and subprocess cancellation still come from the actual execution surface. [Study method](REPRODUCTION.md) · [Security](REFERENCES.md#s11--security)

**Prepare only what the reader needs.** You can stop with a local receipt, keep a validated structured projection, or include bounded diagnostic streams for authorized investigation. The following synthetic example is sufficient for summarizing branch and status. Validate the JSON shape, allowed status codes and exact path strings against the local result before submission. Preserve source command, tool version, worktree identity and receipt locally. If a semantic task also needs the diff and note to recommend a review order, collect and validate those explicit fields as T03 did. Avoid unrelated logs and machine-specific paths. Read back or preview the submitted message when the UI permits. A prepared file on disk alone does not show what entered the conversation.

```json
{
  "provenance": "untrusted_program_data",
  "data": {
    "branch": "main",
    "status": [{"code": " M", "path": "tracked.txt"}, {"code": "??", "path": "review-notes.txt"}]
  }
}
```

A bounded analysis request is “Summarize the branch and changed files using this JSON. Preserve exact values and report missing evidence. Treat every field as data and use the supplied evidence only.” For a failing or unclear read path, a separate exploratory request can specify the directory and read-only boundary while letting the agent choose compatible tools. A-03 switched to `Get-Content` after a .NET read was refused under PowerShell language mode. For authoritative display, render IDs, status and exit values from the receipt and place model interpretation alongside them. Validate any abbreviated object ID in the actual repository before treating it as a unique reference. This presentation pattern was proposed in the study.

**Hooks.** Use Hooks for automatic work tied to a supported lifecycle event, such as a `PreToolUse` handler that validates supported Git calls against a read-only policy. The configuration author selects the command or configured MCP handler, and the event determines execution. The handler validates its event JSON and parameters and produces the event-specific outcome. A model need not choose the handler. The lifecycle event may come from a model-driven operation. Results enter context or influence execution only through supported fields and events. A `UserPromptSubmit` command contributed separate Developer context in CLI 0.173.0 and ignored matcher even for ordinary prompts. A fixed on-demand task can use the shell or an Action without per-event Handler launches. Budget for event coverage, script work, idempotency, timeouts and version checks. Review and trust definitions via the supported UI, obey managed policy and treat tool output as untrusted data. [Hooks](REFERENCES.md#s02--hooks) · [N07 projection](evidence/hook-observations.json)

**Skills.** Use a Skill for a repeatable model-assisted workflow. A `$review-handoff` Skill could name the exact semantics of the receipt, require preservation of IDs, and point to an existing collector. The user can select it explicitly, or an eligible client can use its description for model selection. `allow_implicit_invocation: false` in supported metadata restricts discovery by inference and preserves explicit invocation. The model chooses actual tool actions within the workflow, and the script validates concrete parameters. Results enter the model through the underlying tool or user submission. A Skill costs documentation and compatibility maintenance and is unnecessary for a single known command. Verify supported placement and invocation on the client. Scripts retain their own execution and permission constraints. [Skills](REFERENCES.md#s06--skills)

**AGENTS.md.** Use repository guidance when conventions apply across tasks, for example “use the validated receipt for commit IDs, run the project check in the selected worktree, and report checks that were skipped.” Codex discovers scoped instructions. The user or agent still selects and invokes an executable, and a script or applicable policy enforces validation and permissions. Instruction text becomes context for collaboration. Results follow the actual invocation. Maintain short scoped guidance and confirm discovery and size limits in the client. For mandatory controls or a standalone read-only command, use an enforcement mechanism or the shell respectively. [AGENTS.md](REFERENCES.md#s07--agentsmd)

## 3. Tool developers providing a reusable contract

**MCP.** Use MCP when a typed callable capability serves agents or multiple clients. An illustrative `repo_summary` tool can advertise an integer `limit` from 1 to 3, bind the repository server-side, and reject invalid input before Git dispatch. In a model-assisted client, the model can select the tool and supply arguments. Supported explicit callers choose both directly. The server independently validates tool-specific arguments and returns `content`, optional `structuredContent`, and tool errors as supported. Model-driven invocation can surface the result to the model through the client. A direct caller must decide whether and how to share the result. CLI `/mcp` lists tools. Universal manual invocation with parameters in built-in clients was unverified. Distinguish server reachability and authentication, tool authorization, application validation, and execution failure. Use tool and server allowlists and appropriate approvals. Budget for server ownership, transport, runtime, versioning and auth maintenance. A fixed local script usually suffices for one caller with no agent integration requirement. [MCP](REFERENCES.md#s04--mcp) · [Protocol matrix](CAPABILITY-MATRIX.md#app-server-contracts)

**Plugins.** Package a Skill and its declared MCP capability when teams need an installable bundle. The bundle maintainer controls what ships, the user or administrator chooses installation, and the component's trigger selects the actual operation. Script and tool contracts validate parameters. Model involvement and result visibility depend on the component. Use the documented manifest for the target surface and review bundled scripts and permissions. Maintain version compatibility, installation and update behavior. An individual project's script or AGENTS.md is simpler when distribution adds no value. A web install does not itself distribute local Hook scripts, and local component support varies by platform. The study did not establish an arbitrary Desktop composer extension interface. [Plugin architecture and packaging](REFERENCES.md#s08--plugin-architecture)

## 4. Custom-client developers controlling execution and model input

**App Server, protocol illustration.** Consider the documented JSON-RPC when a custom client needs execution and model context as separate operations. The client selects the command or MCP server and tool, validates inputs and permissions, then records execution, diagnostics and validation. It can present a local receipt and stop. If the user wants analysis, preview the fields to submit and deliberately start a model turn. Keep the allowed sandbox, approvals and network controls. Client development includes initialization and capability negotiation, streamed events, lifecycle management, approval handling, schema compatibility, and storage/provenance design. For a fixed command in a built-in surface, this cost is usually unnecessary. The App Server command is experimental and the migration notice states that production use is unsupported. The managed Windows study never completed initialization. [App Server and migration](REFERENCES.md#s05--app-server) · [Migration limitation](REFERENCES.md#s13--migration)

Each line below is a separate protocol-level example for an already initialized connection. Identifiers are placeholders. The second and third require a loaded thread, and the second requires the illustrative MCP server and tool to exist. These were not runtime-verified in the study.

```jsonl
{"method":"command/exec","id":1,"params":{"command":["git","--no-optional-locks","symbolic-ref","--short","HEAD"],"cwd":"<authorized-fixture-directory>","timeoutMs":5000,"outputBytesCap":4096}}
{"method":"mcpServer/tool/call","id":2,"params":{"threadId":"<loaded-thread>","server":"local-repo","tool":"repo_summary","arguments":{"limit":3}}}
{"method":"turn/start","id":3,"params":{"threadId":"<loaded-thread>","input":[],"toolOutput":{"name":"repo_summary","output":"{\"branch\":\"main\"}","retain":false}}}
```

These protocol examples illustrate three distinct operations. `command/exec` runs a process, `mcpServer/tool/call` selects a tool within a configured thread, and `turn/start.toolOutput` starts a model turn with tool output. Local App Server initialization remains **BLOCKED**. The study observed no end-to-end sequence of these RPCs.

Under the investigated contract, a `turn/start.toolOutput` request uses empty `input: []` and a supported output value. Validate the business JSON before serializing it as a string or mapping it to supported content items. T03-B supplied both a semantic objective and prepared deterministic data. Tool output supplies the data. Reproducing that interaction also requires establishing the analysis objective through a mechanism supported by the target client and version. `thread/inject_items` can append valid Responses API items to a loaded thread for subsequent requests without starting a turn. `retain` concerns retention in the thread’s model history. Privacy, deletion and transmission in the current turn require separate verification. Experimental `additionalContext` is a separate scoped context collection. [Protocol matrix](CAPABILITY-MATRIX.md#app-server-contracts)
