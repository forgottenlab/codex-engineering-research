# Quantitative data dictionary

These are allowlisted projections of frozen research measurements. Local case and turn aliases are study labels. No real session or account identifiers, payload text, raw diagnostics or environment paths are included. The [evidence register](../REFERENCES.md#internal-evidence-register) maps them to internal records.

| File | Record units and interpretation |
| --- | --- |
| [model-usage.json](model-usage.json) | 11 distinct local response records, 5 observed turns (4 completed, 1 aborted), 4 thread totals, one missing observation and 3 signed B-minus-A comparisons. Cached input is included in input, reasoning in output, and full total is input plus output. Counts refer to logged responses, tool calls or command executions. Null means missing or not applicable, including unknown upstream requests and full workflow duration. The rubric item scores are ten ordered binary subitems, two per category. |
| [local-timing.json](local-timing.json) | 40 primary rows with source sample position, process exit, total, Git and residual milliseconds, nullable byte counts and microsecond probes. 10 persistent-shell rows record total milliseconds and exit code. Summary rows are grouped by task and method. PASS refers to a matched historical expectation, including planned failures. Blank source cells are projected as null, measured zero is kept as zero. |
| [fixture-equivalence.json](fixture-equivalence.json) | Semantic equality, sizes before and after newline normalization, prompt-length observations, 15-path fixture lock count and synthetic full-ID/prefix pairs. The file contains metadata, without the original prompt, diff, note, or serialized JSON payload. |

To verify the complete totals, calculate `input_tokens + output_tokens` and separately calculate `input_tokens - cached_input_tokens`. Group distinct response records by case and turn, then sum turns by case to recover thread accounting. Compute `(A.total_tokens - B.total_tokens) / A.total_tokens * 100` from completed turns only. Compare uncached inputs independently. For local timing, compute median, minimum and maximum over `total_ms` using the designated group of five. The persistent shell is a separate group. Both report languages render tables from these same projections. [Method and evidence limits](../REPRODUCTION.md)

Run `python scripts/verify_published_data.py` from the publication root to reconcile these projections and the report tables. [Verification scope](../REPRODUCTION.md) · [简体中文](../REPRODUCTION.zh-CN.md)
