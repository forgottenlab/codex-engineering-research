# Source-bound verification in an engineering handoff

[简体中文](PRACTICAL-GUIDE.zh-CN.md) · [Overview](README.md) · [Methods and results](RESEARCH-REPORT.md)

Start with a question the reviewer can answer without trusting the wording of the handoff. **Which record authorizes this value for this field?** The following example uses only the synthetic study files.

## Follow one reference

[Answer 02](evidence/answers/02.json) refers to a measurement without repeating its digits.

```json
{"entity":"lumen","field":"elapsed_ms","source":"S68","fact":"F172"}
```

From this study directory, validate the **whole answer** against the build fixture.

```text
python -I -B -S scripts/fidelity.py build ref evidence/answers/02.json
```

In the returned `facts` array, the [source table](data/fixtures/truth.tsv) supplies this row.

```json
{"source":"S68","entity":"lumen","fact":"F172","field":"elapsed_ms","type":"decimal","value":"12.3400"}
```

The reference selects the record. The renderer copies the source spelling into a string for display. In the value contract a decimal is a JSON number. In that contract `12.34` and `12.3400` compare equal. Sending `0.10000000000000001` through a binary floating-point conversion can erase a distinction that matters.

## Apply the check

1. **Freeze the source.** Record the source version, ordered fields, units, exact text and a digest. Give each target a stable identity. Store the trusted digest independently when provenance matters. Keep private paths and credentials out of the input.
2. **Choose the obligation.** Use V to test copying or provide a self-contained value. Use C when the receiver can resolve complete references against the same source snapshot. The verifier chooses the fixture and contract independently of the answer.
3. **Preserve the first answer.** Retain the actual submitted text and the unedited response. Keep the expected answer and grading feedback out of the task. Record delivery mismatches and missing evidence separately from content errors.
4. **Check the binding before displaying anything.** Require one claim per target, correct source and fact identifiers, and no duplicate IDs or undeclared properties. Under V also check types and values. For example, both test totals equal 12. An answer assigning `unit.total` to `S95` must fail even with that value.
5. **Render from the source.** On success, show the full identifiers, units, paths and decimal spelling. On rejection, show the location and reason and withhold the fact block. The example validator returns 0 on success, 1 on a rejected answer and 2 when it cannot verify the input or arguments.
6. **Review the explanation separately.** Ask what evidence supports the proposed priority and what information is still missing. In the test fixture, a failed integration suite refutes the claim that all suites passed. The table alone cannot explain the cause.

The scripts cover the fixed study contracts. A real handoff also needs an authoritative source, freshness rules and a reviewer able to challenge the interpretation. [Verify the published evidence](REPRODUCTION.md).
