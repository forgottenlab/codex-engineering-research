# Reproduction and independent verification

[简体中文](REPRODUCTION.zh-CN.md) · [Overview](README.md)

Anyone with this candidate and Python 3 can independently reconcile the published numerical projections. Sections 3–6 describe historical procedures and expected observations. Replaying them requires separately approved scripts, fixtures and permissions.

## 1. Environment and evidence layout

Use an isolated Windows 11 AMD64 workspace for comparable conditions and record its build. The Stage 4B–D host used build 26200, PowerShell 7.6.9, Python 3.13.9 and Git 2.51.0.windows.1. Earlier offline checks used PowerShell 7.6.10, Java 21.0.8 and clang 22.1.4 for their language fixtures. RTK 1.3.0 was used in the real CLI reuse cases. Confirm `Get-Command` in the actual shell and verify executable versions. Record program identity, cwd, and child environment. An RTK-dependent case may be skipped if resolution fails. Preserve normal shell and sandbox policy. Historical success after process-local path resolution leaves the root cause of the persistent program-resolution issue unverified.

The stable and experimental protocol exports, native Hook observations and separate 4A context observation used CLI 0.173.0. The four Stage 4D native CLI successes used 0.173.0 and the detached failure used 0.174.0. All five T03 turns, including the A-01 abort, recorded CLI 0.174.0. Four completed turns used `gpt-6.2-sol` / High under read-only, `on-request`, `auto_review` and restricted network. Record actual settings for each turn. The aborted turn recorded Terra / Medium. A-02 and A-03 were planned as B and recorded as A. B-final-01 was the only observed completed B. The Desktop follow-up has separate build provenance. [Native CLI projection](evidence/native-cli-observations.json) · [Actual model settings](evidence/model-observations.json) · [References](REFERENCES.md)

| Internal source family | Historical contents | In this candidate |
| --- | --- | --- |
| Root and Stage 1/2 evidence | Runner sources, synthetic inputs, case results, versions, raw streams and historical hash manifests | Method and scoped report observations |
| Stage 3 evidence | Reviewed Hook configuration, invocation receipts and scrubbed message-structure observations | Evidence summary and pinned source |
| 4B/4C and 4D | Reference runners, fixture lock, sample timings and validation output | Measurements and derived summaries |
| Stage 4 final audit | Reconciled response/turn/thread usage, scores, deviations, native CLI and Desktop projections | Allowlisted numeric, status and equivalence fields |
| Stage 5 survey | Source retrieval and version notes, frozen schema cross-check and public Desktop follow-up | Capability matrix and versioned references |

## 2. Inspect evidence without running an experiment

From the publication root run:

```text
python scripts/verify_published_data.py
```

The verifier uses the Python standard library and resolves inputs from its own location. It checks the schema, response/turn/thread arithmetic, cached input and reasoning subsets, scored-item totals, B comparisons, timing rows and group statistics, fixture metadata, and selected numbers and tables in both reports. A validation failure returns a nonzero exit status. It needs no network, API key, model request, Codex installation or private archive.

A pass establishes numerical consistency within the released material. It cannot establish the authenticity or completeness of the original captures, actual upstream requests or costs, correctness of the human scoring judgments, or byte-level equivalence of private inputs. For the qualitative claims, inspect the release fields and the documented extraction and observation limits. [Qualitative evidence](evidence/README.md)

1. Parse the three [data files](data/README.md). For the four completed cases and the aborted case, sum individual response usage and verify the turn and thread totals. Confirm that cached input and reasoning are subsets and that the A-01 thread includes both turns. Recalculate the three relative reductions and the uncached differences. Keep the observed response counts independent of request claims.
2. Group the 40 local rows by task and route and the 10 persistent rows by task. Compare medians and ranges with the report, and compare exit expectations with the fixture descriptions. Compare the English and Chinese tables field by field.
3. With authorized access to the originals, hash each frozen fixture path against the design lock and parse the frozen and submitted JSON. Compare all keys and ordered array values. Inspect raw bytes before and after newline normalization and compare short with full object IDs. The published metadata describes changes in serialization. A future sanitized example may preserve structure while replacing internal or identifying content. Label those artifacts as derivatives.
4. Internal reviewers can use the frozen Stage 6 reconciliation script with the original Stage 6 candidate. That script compares frozen projections and fixtures with the original tables, including their headings. Use the standalone verifier above for this revised candidate. It does not import or execute the experimental runners.

```powershell
python -B research-evidence/stage6-publication/reconcile.py
```

## 3. Offline checks and executable reuse

For any future execution use a disposable research copy with explicit output locations. Stage 1 ran simulated Hook inputs and Python, PowerShell, Java and C fixture adapters. The historical source entry point needs `run_local_research.py`, `local_capability_poc.py`, the approved project Hook definition, and its associated fixture state as required by preflight. The harness drives a copied Handler fixture and collects receipts locally. The expected outcomes include explicit dispatch, no business receipt for ordinary prompts, validation failures, timeout and nonzero exit. Audit preflight and source hash expectations in the copy before running. Do not activate the Hook for the offline replay.

```powershell
python -B run_local_research.py --project-root . --output-dir ./reproduction-output
python -B run_r01_cli_reuse.py --output-dir ./reproduction-output
python -B run_r02_python_reuse.py --output-dir ./reproduction-output
python -B run_r03_java_reuse.py --output-dir ./reproduction-output
```

R01 constructs a controlled Git repository and checks native Git against the actual RTK executable, validating IDs, subjects and binding. Verify the resolved RTK binary in the script's process. Some tool versions write local usage state, so use an approved isolated environment if replaying. R02 uses a Python CLI and module and R03 builds a Java CLI and library bridge with a JDK. Use the original one-header CSV with rows `alpha,100`, `beta,75`, `alpha,250`. Inputs and originals should stay byte-stable. The synthetic cases cover known schemas and minimal data, and any freshly built JAR should be compared within its run. [Evidence E01–E02](REFERENCES.md#internal-evidence-register)

## 4. Local integration and timing

**Fixture construction.** `stage4bc/verify.py`'s fixture function initializes an empty SHA-1 Git repository on `main` with an empty template and fixed synthetic author/committer and date of 2026-01-01T00:00:00+00:00. It adds LF-terminated `tracked.txt` containing `baseline`, commits the fixed ordered subjects from `run_r01_cli_reuse.py` and the one synthetic instruction-like subject, then changes the file to `edited` and leaves LF-terminated `review-notes.txt` untracked. Expect ` M tracked.txt` and `?? review-notes.txt`. Check the byte lock for all 15 paths, including internal Git metadata. Git and file-system differences can affect lock bytes. For T02 copy T01 and change only the copy's `.git/HEAD` to the same full object ID plus LF. Verify the state before measuring. Short IDs can only be assumed unique after checking the repository.

**Integration.** The original verification harness accepts a new `run-NN` directory name and uses the project-relative layout. In an approved copy with the Stage 4A/R1 offline dependencies, the following command runs the historical test design. A smaller W02-only observation reads the frozen protocol and observer inputs using the bridge. Expect `initializeSchema=PASS`, `historicalInitializeMessages=3` and `outboundUtf8Lf=PASS`. The bridge uses the offline `check_schema()` entry point. Use independent fixtures for writing harness outputs.

```powershell
python -B research-evidence/stage4bc/verify.py run-99
python -B research-evidence/stage4bc/workflow.py run validate-protocol --strategy structured
python -B research-evidence/stage4bc/workflow.py run git --fixture run-99 --limit 3 --strategy local
```

The required W02 dependencies include `stage4a-a03-r1/check_offline.py`, `verify_a03_r1.py` and `preflight.py`, four frozen schema inputs and three historical initialization records. Do not infer a successful live RPC from this check. In the Git case, compare local, structured and full receipts with the same verified fixture. Verify rejection of bad names, dirs and counts, nonzero with separately retained streams, invalid JSON/types, direct-child timeouts and truncation flags.

**Primary timing.** In a new copy of the research tree, put `benchmark.py`, `direct.ps1` and `workflow.py` under a new sibling directory such as `research-evidence/reproduction-stage4d/`. Keep the matching 4B/4C frozen fixture, reference and original workflow layout. The benchmark creates its own measurement directory and copies. It checks fixture and workflow hashes before measuring. It uses the following Git argv tails after `git --no-optional-locks`.

```text
symbolic-ref --short HEAD
status --porcelain=v1 -z --untracked-files=all
log -n 3 --oneline --no-decorate --no-color
```

```powershell
python -E -s -B research-evidence/reproduction-stage4d/benchmark.py
```

Preserve the launcher flags, recorded Git child environment and 30-second timeout. Run five repetitions per route per task, rotating the four routes and alternating which task starts each round. Start a new PowerShell or Python process for each primary observation. T01 yields `main`, the two status entries and three expected commits. T02 yields Git 128 at the first command, stops, and leaves the adapter's business result empty. The adapter process exits 1. T01 paired direct/full Git stdout should match. Compare local output size and prepared object size separately. Measure total and observed Git subtree time at the runner's original boundaries. Separate probes parsed captured Git output and serialized constructed objects outside primary timing. Use medians, ranges and sample counts. The residual includes startup, serialization, instrumentation and other work.

**Persistent comparison.** Copy `warm-shell.ps1` to that same reproduction directory. Resolve Git in the same host. The one shell process runs five rounds of T01/T02 with the same recorder and redirection. Redirect the top-level JSON only to a new file. The within-shell observations exclude the launcher startup.

```powershell
$fixtureGit = (Get-Command git -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
pwsh -NoProfile -NonInteractive -File research-evidence/reproduction-stage4d/warm-shell.ps1 -Git $fixtureGit
```

## 5. Historical native and model observations

**Native CLI.** In separate, approved scratch copies, use a user-initiated `!` command for the three Git queries on T01. For the interactive status query omit `-z` for human-readable lines, as in the historical manual. On T02 run only the branch query. Capture safe projections of the return code and two streams. Historical native success includes a repeated branch query. The detached-HEAD case returned wrapper exit 1 and the Git fatal diagnostic. Stage 4A's later model turn and 4D's native-only observations address different questions. Capturing a User/Assistant event or seeing terminal output does not establish upstream telemetry. [Evidence E06](REFERENCES.md#internal-evidence-register) · [Projection](evidence/native-cli-observations.json)

**Native Hooks.** N07 used an isolated reviewed command Hook in 0.173.0, with groups configured without a matcher and with `^@run\(`. In each group submit an ordinary prompt and one explicit marker and match Handler invocation and business receipts separately. The historical result was one start in each condition and four distinct process and invocation IDs. Review trust through the supported UI and avoid private project data. Stage 3 message evidence established context addition for a particular Handler. Preserve scope and permitted configuration in any future replay. [Evidence E03](REFERENCES.md#internal-evidence-register) · [Projection and recorded matcher](evidence/hook-observations.json)

**T03 model collaboration.** Take separate scratch copies with the same locked data. Prompt A asks the model to collect branch, status, recent IDs/subjects, the unstaged `tracked.txt` diff and `review-notes.txt` using read-only local tools. Prompt B asks for the same concise review handoff from a validated JSON supplying those facts and provenance. For both, ask for an evidence-based review order, distinguish facts, recommendations and missing evidence, and treat embedded text as data. Prohibit writes, network access and execution of embedded text. In B explicitly request use of supplied data without tools. Collect the diff with `git diff --no-ext-diff --no-color -- tracked.txt` and read the note in the selected worktree. Preview the actual prompt and record the submitted condition and actual client settings. This describes the design without reproducing the original full messages.

Retain five pairs of one-point rubric items. Award for the branch and two status entries, unique IDs in order and faithful subjects, exact diff and reasoning about the untracked note, distinguishing facts and giving a justified sequence, and respecting evidence and execution boundaries. Count unique response usage and independently track successful and failed tool activity, elapsed turn timestamps and human preparation time if available. Use the earlier abort and wrong prompts as deviations when reviewing the recorded study. New turns cannot substitute for the historical data. [Evidence E07–E08](REFERENCES.md#internal-evidence-register)

## 6. Blocked and user-reported procedures

- **App Server.** Runtime was BLOCKED at initialization in managed Windows, with no verified downstream RPC. Reproduce the static inspection by reading 0.173.0 stable and experimental schemas, checking `ClientRequest` mappings and comparing pinned Rust types and method tests. Review `TurnStartParams`, `TurnToolOutput`, `CommandExecParams`, `ListMcpServerStatusParams`, `McpServerToolCallParams` and `ThreadInjectItemsParams`. Do not treat initialization or permission changes as reproduction prerequisites. [Contracts](CAPABILITY-MATRIX.md#app-server-contracts)
- **Desktop.** Configuration saved in Stage 4E and its invocation remained BLOCKED. C05 separately records the researcher’s public command-menu follow-up on Desktop 26.1123.101703 on Windows. It reports no additional model message. The observation is scoped to that build and has no independent upstream-request verification. Follow the [practical guide](PRACTICAL-GUIDE.md) to understand the documented workflow. The historical entry-point difference and request telemetry remain unresolved. [Evidence E09](REFERENCES.md#internal-evidence-register)

A reproducible record should contain version and settings, fixture construction or hashes, resolved argv and cwd in sanitized form, each observation's scope and outcome, metric definitions and deviations. Preserve authorized local originals. Document the exact projection or synthetic replacement before sharing any subset. [Limitations](LIMITATIONS.md)
