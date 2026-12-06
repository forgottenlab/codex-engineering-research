# Deterministic Local Execution and LLM Collaboration in Codex

*An Empirical Study of Native Capabilities, User Control, Context Integration, and Engineering Trade-offs*

[简体中文](RESEARCH-REPORT.zh-CN.md) · [Practical guide](PRACTICAL-GUIDE.md) · [Reproduction](REPRODUCTION.md)

## 1. Abstract

This independent case study examines how deterministic programs, users, and language-model agents can share work in a local Codex workflow. Existing Git and RTK executables and an existing offline engineering check were reused through fixed invocations and small adapters. The local reference workflow supported completion with a receipt, preparation of validated fields, and preparation of bounded diagnostic output. In one successful structured-data model turn, complete token usage was 63.9–75.8% lower than in the three completed model-led turns. **That turn used 4,732 more uncached input tokens than A-03.** One model-led turn mistranscribed a commit ID despite correct tool output. Another recovered from a denied file-reading method within the same permissions. Native capabilities already cover substantial parts of the workflow. The contribution is evidence about execution ownership, fidelity, discovery and handoff costs in specific conditions. The study is independent of OpenAI, uses a small convenience sample, and has no peer-review status. [Evidence E01–E10](REFERENCES.md#internal-evidence-register)

## 2. Motivation, objectives and questions

The initial motivation was to reduce token usage by resolving known local work before model inference. The experiments moved the focus to assignment of responsibility. A program can collect and validate facts with a known contract. The user can select the action, confirm inputs and decide what to share. The model can interpret evidence, explore uncertain paths and explain trade-offs. These roles remain useful when the execution and integration mechanisms already ship in the product.

| Objective | Evaluated outcome |
| --- | --- |
| G01 · Low-cost reuse of existing local programs | Demonstrated for Git, RTK and one offline engineering entry point. General integration cost remains workload-dependent. |
| G02 · Deterministic execution and controlled LLM collaboration | Fixed dispatch, result validation and local preparation worked in the reference workflow. One manually submitted structured model turn completed. Native runtime coverage is partial. |
| G03 · Discoverable configuration, capability discovery and lower integration barriers | Existing CLI, settings, action, skill and MCP discovery paths cover several needs. Path resolution and Desktop action discovery presented friction. Usability across clients remains open. |

| Question | Finding within the recorded scope |
| --- | --- |
| RQ-001 · Ordinary-message Hook startup overhead | Can an ordinary message stay close to native interaction cost when a Handler is configured? N07 observed Handler startup for ordinary prompts. The isolated startup cost and end-to-end effect remain open. |
| RQ-002 · Executable discovery and runtime environment consistency | How can registration, path discovery and environment checks require less manual effort? An RTK process-local resolution workaround was verified. The persistent cause and transferability remain open. |
| RQ-003 · Cost of local preparation and model collaboration | How do local preparation, model usage and interaction costs change? Complete and uncached usage moved differently. Causality and full workflow costs remain open. |
| RQ-004 · Fidelity of deterministic facts in model answers | Which fields should be verified or rendered from the receipt, and which warrant interpretation? A transcription error and successful adaptive read support a distinction between exact values and narrative. Their prevalence remains open. |
| RQ-005 · Native entry-point discovery, user control and context boundaries | Which surfaces provide explicit choice, parameter validation, permission controls, provenance and context ingestion? CLI and Hooks have historical runtime evidence, Desktop has configuration evidence and a separate public follow-up by the researcher, and App Server has static protocol evidence with local runtime blocked. |

[Evidence E01–E10](REFERENCES.md#internal-evidence-register)

## 3. Scope, framework and method

Stages 1–5 progressed from offline fixtures, through executable reuse and native Hook observations, to reliability checks, comparative measurements, model and Desktop observations, and a versioned native survey. Stage 6 reconciles archived evidence. Correctness covers fidelity to the task and precise preservation of deterministic source values. Reliability covers failure handling and repeated operation. Controllability concerns invocation, permissions and data sharing. Discoverability concerns finding an invocation entry. Usability concerns configuring and operating it. Latency, model usage and maintenance cost use separate measures. A smaller input can omit evidence the task needs. A fixed integration can save recurrent work while adding version and schema maintenance.

The local experiments used Windows 11 AMD64. The principal local comparison used build 26200, PowerShell 7.6.9, Python 3.13.9 and Git 2.51.0.windows.1. Earlier offline checks used PowerShell 7.6.10. RTK was 1.3.0 and the Java examples used 21.0.8. N07 and frozen protocol exports used CLI 0.173.0. Native CLI observations span 0.173.0 and 0.174.0. The completed model turns used CLI 0.174.0, `gpt-6.2-sol`, High reasoning, read-only sandbox, `on-request`, `auto_review`, and restricted network access under a managed profile.

The units of evidence are historical recorded observations, inspected source and schema, rolling official documentation, and attributed user reports. Engineering implications and future proposals are identified as such. Archived PASS counts describe checks in fixed suites. The study does not estimate population-level performance, failure rates, security properties or product adoption. [Evidence E01–E10](REFERENCES.md#internal-evidence-register) · [Limitations](LIMITATIONS.md)

## 4. Reuse, result handling and reliability

R01 invoked installed Git and RTK against synthetic repository data. The first run could discover the RTK package but could not resolve the executable in the running process. RTK-dependent checks were skipped. The rerun verified a temporary process-local resolution after locating the executable. The cause of the missing persistent link remains unknown. One compact-output observation per query gave 31.9 versus 64.7 ms for three commits and 30.6 versus 61.8 ms for one commit, with equal output sizes. Those pairs do not isolate wrapper cost.

R02 and R03 used newly authored legacy-style Python and Java examples and synthetic CSV data. They exercised CLI calls and module or library adaptation without changing the fixture sources. W01 reused actual Git and RTK on a synthetic repository. W02 reused an existing project's offline schema check through a bridge of 8 nonblank lines. It read frozen protocol and observation inputs without invoking App Server. The reference workflow had 209 nonblank lines. These line counts measure implementation size. They do not measure effort to integrate a production application. [Evidence E01–E02, E04](REFERENCES.md#internal-evidence-register)

The reference workflow validates a capability name, fixture directory and parameters, then calls fixed argv without a shell. It keeps execution outcome, business validation and data provenance distinct. `local` gives a local receipt with `prepared=null`. `structured` prepares validated business fields for optional user submission and suppresses the prepared object when validation does not run or fails. `full` prepares business data, execution and validation status and bounded stdout/stderr, including diagnostics on failure. Each retained stream is capped at 16 KiB with byte counts and truncation flags. All three routes end locally. The manually assembled T03 input also included a diff and note beyond the basic structured projection.

The archived checks cover input rejection before dispatch, separation of nonzero exit and diagnostics, malformed or mistyped JSON from an exit-zero child, draining two 64 KiB streams while preserving bounded previews, and direct-child timeout cleanup. The tested directory execution received an OS denial. Whole-process-tree cancellation remains unverified. The implementation is a research adapter within the host's existing permissions. Security isolation and production Codex Runtime operation lie outside its design and validation. [Evidence E04–E05](REFERENCES.md#internal-evidence-register)

## 5. Native Hook and CLI observations

In CLI 0.173.0, N01 captured Hook review UI. N02/N03 and N06 linked a test receipt and visible reply to a separate Developer context entry while the User message kept its original placeholder. This is distinct from the offline scalar binding routine. In N07, two isolated groups each submitted an ordinary prompt and an explicit marker. All four conditions started a separate PowerShell Handler, including the ordinary prompt with a configured matcher. A Stage 1 ordinary-message measurement was 578.1 ms for the offline path, including process creation and other work. Neither observation isolates native Hook startup latency. The N07 trigger behavior agrees with the pinned source and the rolling Hooks documentation. [Evidence E01, E03](REFERENCES.md#internal-evidence-register) · [Hooks](REFERENCES.md#s02--hooks) · [N07 projection](evidence/hook-observations.json)

The native CLI audit found four successful commands on 0.173.0, including a repeated branch query, and one detached-HEAD failure on 0.174.0. The wrapper recorded exit 1 while the direct Git control returned 128. Business output and host diagnostics require separate interpretation. All five records included CursorPosition diagnostics. The reference cause of those diagnostics and native approval or cancellation behavior remain unverified. The later 4D command windows had no local model-usage or Assistant record. Earlier 4A projections show a subsequent model reply using prior native command information. They do not establish default inclusion across versions, output-specific token costs, or upstream request counts. [Evidence E06](REFERENCES.md#internal-evidence-register) · [CLI commands](REFERENCES.md#s01--cli) · [Native CLI projection](evidence/native-cli-observations.json)

## 6. Comparative local execution

T01 was the frozen three-command Git summary on attached `main`. T02 kept the same commit and changed the fixture copy to detached HEAD. It stopped at the first query. The primary design used five repetitions per task and route, rotated route order, aligned Git argv including NUL-delimited status, and started a new PowerShell or Python process per observation. The supplementary comparison ran five repetitions per task inside one persistent PowerShell. The primary and supplementary denominators are 40 and 10.

<!-- BEGIN TIMING -->
| Task | Route | n | Median ms | Min–max ms | Git median ms | Residual median ms | Prepared payload (bytes) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | New PowerShell | 5 | 1082.1 | 951.3–1309.8 | 223.6 | 881.6 | 0 |
| T01 | local | 5 | 512.8 | 407.8–566.3 | 186.5 | 291.4 | 0 |
| T01 | structured | 5 | 419.5 | 380.6–874.0 | 157.2 | 296.2 | 385 |
| T01 | full | 5 | 415.3 | 348.4–520.9 | 135.7 | 287.9 | 1,356 |
| T01 | Persistent PowerShell | 5 | 223.4 | 176.9–250.8 | — | — | 0 |
| T02 | New PowerShell | 5 | 945.2 | 873.2–1200.2 | 178.6 | 764.4 | 0 |
| T02 | local | 5 | 420.7 | 302.8–537.3 | 80.2 | 328.3 | 0 |
| T02 | structured | 5 | 306.5 | 300.8–606.9 | 53.2 | 264.4 | 0 |
| T02 | full | 5 | 433.4 | 305.3–521.2 | 62.5 | 382.8 | 444 |
| T02 | Persistent PowerShell | 5 | 66.4 | 53.3–157.1 | — | — | 0 |
<!-- END TIMING -->

The primary total includes process startup and script work, and the Git subtotal includes child-process handling. The residual also includes instrumentation, capture and other work. It cannot isolate startup. The persistent totals exclude PowerShell startup and retain recording/redirection costs. They were lower than the new-process medians here. Cold cache status was not established. Prepared payload bytes refer to separate objects, exclude the larger CLI receipt, and measure neither tokens nor transport. Five T01 paired direct/full Git stdout comparisons matched byte for byte at 140 B. T02 preserved Git exit 128 within the workflow's exit 1 and generated no structured business object. Observed timings do not establish a universal ranking. [Local data](data/local-timing.json) · [Evidence E05](REFERENCES.md#internal-evidence-register)

## 7. Model collaboration, accounting and deterministic fidelity

T03 used the same review task and frozen business facts. In A, the model selected read-only tools. In B, the user selected and submitted validated JSON. A-02 and A-03 were intended as B and B retry, but both received the same 241-code-point A prompt as A-01. A-01 first ran Terra / Medium and aborted after reading the diff and note. Its completed Sol / High turn reused the thread. B-launch-01 is **NOT VERIFIED** after the historical exact-ID lookup found no matching file. B-final-01 is the only completed structured-data observation. The task handoff also reports a PowerShell variable-scope problem during prompt preparation. Its exact command and causal connection to the wrong submissions could not be independently established from the frozen materials. [Evidence E07](REFERENCES.md#internal-evidence-register) · [Model observations](evidence/model-observations.json)

<!-- BEGIN MODEL -->
| Case | Input | Cached input | Uncached input | Output | Reasoning | Total | Response records | Tool calls | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-01 | 86,005 | 42,368 | 43,637 | 1,136 | 599 | 87,141 | 2 | 1 | 10 |
| A-02 | 94,331 | 71,040 | 23,291 | 1,093 | 420 | 95,424 | 3 | 2 | 8 |
| A-03 | 128,135 | 110,080 | 18,055 | 1,849 | 762 | 129,984 | 4 | 3 | 10 |
| B-final-01 | 31,107 | 8,320 | 22,787 | 329 | 69 | 31,436 | 1 | 0 | 10 |
<!-- END MODEL -->

<!-- BEGIN DELTAS -->
| B compared with | Complete total difference | Reduction | Uncached input difference |
| --- | --- | --- | --- |
| A-01 | -55,705 | 63.9% | -20,850 |
| A-02 | -63,988 | 67.1% | -504 |
| A-03 | -98,548 | 75.8% | +4,732 |
<!-- END DELTAS -->

**B used 4,732 more uncached input tokens than A-03**, despite a lower complete total. Cached input is part of input and reasoning is part of output. Count each distinct model-response usage record once within its turn, sum turns within a thread, and use the parallel usage events to reconcile. Four completed turns contained ten response records. The aborted turn adds one. These are local response records and upstream request counts remain unknown. Cache shares ranged from 26.75% to 85.91%. A-01's abort contributed 29,520 complete tokens (29,383 input, of which 13,440 cached and 15,943 uncached, plus 137 output). Its 116,661 thread total includes its 87,141 completed-turn total. The user-reported exit display of 60,853 corresponds arithmetically to 59,580 uncached input plus 1,273 output for the entire thread. The other exit displays match that arithmetic for their individual threads. These logs do not measure billing, compute or subscription quota. [Model data](data/model-usage.json) · [Evidence E07](REFERENCES.md#internal-evidence-register)

The completed turn durations were 28.646 s, 50.334 s, 50.828 s and 11.357 s in table order. They exclude human preparation and submission. Different cache states, execution paths, input forms, order and the A-01 carryover prevent causal or end-to-end speedup claims. The B JSON was semantically equal field by field to the frozen data. The raw frozen file is 852 bytes with 33 CRLFs. LF normalization gives 819 bytes including the terminal LF, and the actual embedded payload is 818 bytes. The reported prepared full prompt had 1,078 characters, the submitted User message had 1,044 Unicode code points, and the original exact prepared text is unavailable. The 34-character discrepancy remains unresolved. A used full hashes and B used 7-character prefixes that resolved uniquely in the locked fixtures. [Fixture data](data/fixture-equivalence.json) · [Evidence E07–E08](REFERENCES.md#internal-evidence-register)

The 10-point rubric evaluated branch and status, commits, review evidence, facts and recommendations, and evidence/execution boundaries. A-02 received correct tool output for `a7c0bdb3d34b9e4e25e69e8a4e5c30b3719d04d2` and inserted a `4` in its answer (`a7c40bdb3d34b9e4e25e69e8a4e5c30b3719d04d2`). It also omitted the risk of reviewing or including an untracked note. A-03 encountered a PowerShell language-mode restriction on a .NET file read and recovered with `Get-Content` within the existing permissions. B completed with zero recorded local tool calls and scored 10/10. The four answers treated an instruction-like synthetic commit subject as data. A single error and one fixture provide no estimate of general transcription or prompt-injection behavior. Direct presentation of verified IDs and status alongside model commentary is a design implication whose presentation layer was neither implemented nor evaluated. [Evidence E07–E08](REFERENCES.md#internal-evidence-register)

## 8. Native capability survey and developer experience

Built-in execution, Desktop Actions, Hooks and the CLI's MCP discovery cover useful workflows. Skills and AGENTS.md describe reusable or scoped collaboration procedures. Plugins distribute components whose execution and permissions depend on the component and host. App Server exposes separate process execution, programmatic MCP selection, history injection and model-turn initiation. The frozen stable and experimental exports and pinned source establish these contracts at 0.173.0. Local App Server initialization was **BLOCKED** in managed Windows. R1 received no response within 45 seconds. Support in a schema and user-visible support in a built-in client require their own evidence. [Capability matrix](CAPABILITY-MATRIX.md) · [Evidence E09–E10](REFERENCES.md#internal-evidence-register)

Stage 4E verified generated Desktop configuration and retained its blocked invocation state. A subsequent public follow-up by the researcher dated 2026-12-04 records Desktop `26.1123.101703`, Windows 11 Home x64 build 26200, Simplified Chinese UI. In that build, `Ctrl+Shift+P` → `Repository Branch` → `Run: Repository Branch` opened an integrated terminal and returned `main`. The same report did not find the top-bar or overflow entry. Launch required no additional model message according to the researcher. Independent upstream request telemetry was unavailable. Approval, cancellation and model-context behavior remain unknown. The observation applies to that Windows build. [Desktop evidence E09](REFERENCES.md#internal-evidence-register) · [Public Windows follow-up](REFERENCES.md#c05--desktop-action-discovery)

## 9. Engineering implications, limitations and future questions

Use an ordinary shell or native fixed action for a known operation. Keep the command, selected worktree, exit code and original values available locally. When analysis is useful, select the smallest sufficient validated projection with the user. Retain exact facts and provenance alongside any model summary. Use model-led exploration when the source or a safe read method is uncertain. Integrate a Hook for a supported lifecycle event, or MCP for a typed tool boundary when the integration cost is justified. Treat user approval, executable resolution, result rendering and sharing as independently observable boundaries. [Practical guide](PRACTICAL-GUIDE.md) · [Limitations](LIMITATIONS.md)

Community reports already cover named and manual invocation, dynamic Action parameters, discoverability, configuration round-trip, model-visible result replacement and Hook filters. Follow-up research can distinguish user selection before analysis, verifiable deterministic values and provenance, discoverable invocation and parameter entry, and optional prompt-aware filtering before Handler startup. These are questions for identified surfaces and versions. A timely next study could pair repeated runs, control cache and order, and measure the full human and model workflow. Discoverability, usability and maintenance overhead need separate observations. [Capability matrix and community map](CAPABILITY-MATRIX.md)

## 10. Conclusion

The tested workflows support reuse of local programs, deterministic preparation and optional model collaboration. The strongest evidence is about who controls the operation, which values can be verified and what reaches the model. Small local timings and a single structured model turn show trade-offs under specific conditions. The native survey helps reuse existing facilities and identify where runtime, interface and context evidence is still needed. [References](REFERENCES.md) · [Reproduction appendix](REPRODUCTION.md)
