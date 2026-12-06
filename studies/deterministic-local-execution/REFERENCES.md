# References

The Stage 5 survey retrieved rolling documentation and public records on **2026-12-05 (Asia/Shanghai)**. Rolling pages describe that reading window. Release notes and commit-pinned links establish a specific version. Stage 6 checked availability and selected claim-bearing sections independently of local evidence. Community status below is the Stage 5 snapshot. Evidence classes and verification gaps are listed in the [capability matrix](CAPABILITY-MATRIX.md).

## Official documentation, releases and source

### S01 · CLI

Line-leading `!`, local execution, permission behavior and `/mcp` discovery are described under CLI commands. Historical output and context boundaries come from E06. [Developer commands, CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli)

### S02 · Hooks

See discovery and trust, matchers, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, and model-request diagnostics. [Hooks](https://learn.chatgpt.com/docs/hooks) · [PostToolUse](https://learn.chatgpt.com/docs/hooks#posttooluse)

### S03 · Desktop

See Local environments → Actions and the project/worktree Integrated terminal documentation. [Local environments](https://learn.chatgpt.com/docs/environments/local-environment) · [Integrated terminal](https://learn.chatgpt.com/docs/integrated-terminal)

### S04 · MCP

See server configuration, connection mechanisms, allowed tools and approval controls. [Model Context Protocol in Codex](https://learn.chatgpt.com/docs/extend/mcp)

### S05 · App Server

See lifecycle, supported methods, Turns and Command execution. Rolling documentation is complemented by pinned types and tests in S16. [Codex App Server](https://learn.chatgpt.com/docs/app-server)

### S06 · Skills

See discovery, explicit invocation and optional metadata for implicit invocation. [Build skills](https://learn.chatgpt.com/docs/build-skills)

### S07 · AGENTS.md

See instruction discovery, scope, override precedence and the configured byte limit. [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

### S08 · Plugin architecture

See components, directories, installation and surfaces. [Plugin architecture](https://developers.openai.com/plugins/concepts/plugins) · [S09 · Packaging](https://developers.openai.com/plugins/build/plugins)

### S10 · Configuration

See configuration scope, approval policy, approvals reviewer and permission profiles. [Configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)

### S11 · Security

See sandbox, approvals, protected paths and network restrictions. [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security)

### S12 · Desktop changelog

The Stage 5 survey did not locate a build-specific announcement confirming the reported Action entry. The exact build and observations come from C05. [Desktop changelog filter](https://learn.chatgpt.com/docs/changelog?type=chatgpt-desktop-app)

### S13 · Migration

The former `codex mcp-server` command was removed. The migration guidance treats App Server as experimental and unsupported for production use. No change to Codex's role as an MCP client follows from this removal. [2026-09-05 changelog](https://learn.chatgpt.com/docs/changelog?date=2026-09-05) · [MCP server migration guide](https://learn.chatgpt.com/docs/mcp-server)

### S14 · MCP result lifecycle extension

The 0.151.0 record and PR refer to a Rust tool lifecycle extension. The public JSON Hook contract is documented separately in S02. [2026-08-29 changelog](https://learn.chatgpt.com/docs/changelog?date=2026-08-29) · [CLI 0.151.0 release](https://github.com/openai/codex/releases/tag/rust-v0.151.0) · [PR #41202](https://github.com/openai/codex/pull/41202)

### S15 · Tested CLI releases

0.173.0 applies to the surveyed exports and N07. 0.174.0 applies to the completed T03 turns and later native failure observation. [CLI 0.173.0 release](https://github.com/openai/codex/releases/tag/rust-v0.173.0) · [CLI 0.174.0 release](https://github.com/openai/codex/releases/tag/rust-v0.174.0)

### S16 · Pinned 0.173.0 source

Commit `fcff6f6317b59220fa4a928b10c8f75cc706960d` resolves the `rust-v0.173.0` reference used in Stage 5. The pinned App Server README and rolling documentation have different coverage. Test source shows upstream assertions and was inspected without running the tests. [Pinned tree](https://github.com/openai/codex/tree/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs) · [Tagged App Server README](https://github.com/openai/codex/blob/rust-v0.173.0/codex-rs/app-server/README.md)

| Contract | Source |
| --- | --- |
| Hook event and result replacement behavior | [UserPromptSubmit matcher input](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/hooks/src/events/user_prompt_submit.rs#L51-L72) · [PostToolUse test](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/hooks/src/events/post_tool_use.rs#L436-L459) |
| App Server method mappings | [Protocol common definitions](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/common.rs) |
| Process execution and lifecycle | [CommandExecParams and controls](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/v2/command_exec.rs#L27-L128) |
| MCP explicit calls | [Parameters and response](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/v2/mcp.rs#L215-L247) · [Status mapping](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/common.rs#L1365-L1395) |
| History injection and turn start | [Method mapping](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/common.rs#L966-L971) · [Turn output and input types](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/v2/turn.rs#L164-L233) · [Experimental context](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/v2/turn.rs#L213-L233) |
| Tool-output content and retention | [Content types](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/protocol/src/models.rs#L2251-L2272) · [Mock-request retention test](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server/tests/suite/v2/thread_inject_items.rs#L743-L822) · [Test suite tree](https://github.com/openai/codex/tree/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server/tests/suite/v2) |

## Community records

| ID | Request or observation at Stage 5 | Public record |
| --- | --- | --- |
| C01 | Direct MCP tool choice. Closed, not planned. | [#7949](https://github.com/openai/codex/issues/7949) · [Closure](https://github.com/openai/codex/issues/7949#issuecomment-3827591029) · [Related exposure report #5917](https://github.com/openai/codex/issues/5917) |
| C02 | Named direct CLI actions. Closed, not planned. | [#18857](https://github.com/openai/codex/issues/18857) · [Closure](https://github.com/openai/codex/issues/18857#issuecomment-4290330745) · [Skill follow-up](https://github.com/openai/codex/issues/18857#issuecomment-4314348552) |
| C03 | Desktop Action parameters. Open. | [#47570](https://github.com/openai/codex/issues/47570) |
| C04 | External Desktop environment editing and refresh. Open. | [#41348](https://github.com/openai/codex/issues/41348) · [Configuration reproduction](https://github.com/openai/codex/issues/41348#issuecomment-5454424466) |
| C06 | First prompt and human-origin filtering. Both open. | [#22337](https://github.com/openai/codex/issues/22337) · [#29640](https://github.com/openai/codex/issues/29640) |
| C07 | Model-visible result replacement and separate display. Replacement request open. | [#63283](https://github.com/openai/codex/issues/63283) · [Display overlap #39010](https://github.com/openai/codex/issues/39010) |
| C08 | Hook configuration lifecycle. Open. | [#28596](https://github.com/openai/codex/issues/28596) · [Technical comment](https://github.com/openai/codex/issues/28596#issuecomment-4724645184) |
| C09 | Desktop composer extension. Open in the Stage 5 survey. | [#17341](https://github.com/openai/codex/issues/17341) · [Related request #21753](https://github.com/openai/codex/issues/21753) |

### C05 · Desktop Action discovery

The original report covered a missing macOS entry on 2026-09-29. The researcher’s public Windows follow-up from 2026-12-04 documents the command-menu path on Desktop 26.1123.101703. It supplements the frozen Stage 4E configuration and blocked invocation observation. The follow-up reports no additional model message and has no independent upstream-request verification. Its scope is the tested Windows build. 该 Windows 后续反馈由本研究的研究者发布，补充冻结的 Stage 4E 观察。 The issue was open in Stage 5. [#49272](https://github.com/openai/codex/issues/49272) · [Windows comment](https://github.com/openai/codex/issues/49272#issuecomment-7412157028)

## Internal evidence register

The IDs below point to the original evidence locations for local reviewers. The original archive is private. Readers of an eventual public package can inspect the projections linked below and use the reproduction procedure with separately approved inputs.

| ID | Internal record | What readers would receive with this candidate |
| --- | --- | --- |
| E01 | Stage 1 `results.json` and `REPORT.md` | Method and bounded observations |
| E02 | Stage 2 R01 initial/rerun and R02/R03 `results.json`, `RESEARCH-QUESTIONS.md` | Observations and reuse classifications |
| E03 | Stage 3 N01, N02/N03/N06, N07, and final-audit `historical-checks.json` | [N07 trigger projection](evidence/hook-observations.json), context observations and pinned public source |
| E04 | Stage 4B/4C `workflow.py`, `protocol_check.py`, `REPORT.md`, and `run-01/results.json` | Method and reliability observations |
| E05 | Stage 4D `measurements.csv`, `statistics.json`, `design-lock.json`, and `warm-shell/observations.json` | [50 local observations and summaries](data/local-timing.json) |
| E06 | Stage 4A before/after projections and final-audit `native-cli.json` | [CLI execution and context projections](evidence/native-cli-observations.json) |
| E07 | Final-audit `model-comparison.json`, `token-reconciliation.json` and `DEVIATIONS.md` | [Response, turn and thread data](data/model-usage.json) · [Recorded conditions](evidence/model-observations.json) |
| E08 | Final-audit `answer-quality.json`, `fixture-equivalence.json` and `B-final-submitted.json`, plus Stage 4D `T03-selected-facts.json` | [Scores in model data](data/model-usage.json) and [fixture-equivalence metadata](data/fixture-equivalence.json) · [Answer and tool observations](evidence/model-observations.json) |
| E09 | Final-audit `DESKTOP.md` and Stage 5 `DESKTOP-SUPPLEMENT.md` | Configuration and runtime evidence boundaries, C05 public researcher follow-up |
| E10 | Stage 5 `PROTOCOL-CONTRACTS.md`, `schema-checks.json`, `CAPABILITY-MATRIX.md`, `COMMUNITY-LANDSCAPE.md` and Stage 4A A03/R1 | Matrix, pinned source and limitations |
