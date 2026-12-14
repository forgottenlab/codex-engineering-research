# Numerical reproduction and verification

[简体中文](REPRODUCTION.zh-CN.md) · [Overview](README.md) · [Report](RESEARCH-REPORT.md)

From the directory containing this file, use a local Python 3 interpreter. The checked version was 3.13.9. All required inputs are inside the study directory.

```text
python -I -B -S scripts/verify_published_data.py
```

A successful run exits 0 and prints the case counts, eligible sessions, field scores, complete pairs and `PASS`. A missing file, mismatch or invalid record returns a nonzero exit status. The [entry point](scripts/verify_published_data.py) resolves paths relative to itself, uses the standard library and writes only to the console. It needs no service, account, credentials, Git checkout or installation of Codex. Keep original UTF-8 bytes and line endings. Open TSVs as text to preserve decimal spelling.

## What the files establish

1. **Integrity and input equivalence.** [SHA256SUMS](SHA256SUMS) covers the study files except itself. The original [fixture manifest](data/fixtures/SHA256SUMS) covers the [truth table](data/fixtures/truth.tsv) and the text and JSON views of Git, build and test data. The parser preserves numeric tokens and compares all ordered fields. A target is keyed by `fixture + entity + field`. The same target may be evaluated in several sessions.
2. **Stage 1.** The [case registry](scripts/registered_cases.py) retains the original input parser, answer constructors, mutations and expected errors. The historical process runner is omitted. The [validation records](evidence/validation.tsv) give the observed decisions, number of rows displayed and diagnostic kinds and locations. Join on `group + fixture + mode + case`. Check decisions and compare all diagnostics, preserving duplicates. Count each rejected negative case once. Count diagnostics separately. This reconciles observed results without repeating the historical black-box runs.
3. **Stage 2.** The [design](data/design.json) preserves the task template, order, conditions and prompt digests. The [observation file](evidence/observations.json) contains only selected settings, delivery records, status and hashes. Each `answer_sha256` identifies the original bytes in `evidence/answers/NN.json`. These 12 files preserve the original Chinese explanations and numeric tokens. The original task instructions and answers were not translated. Slot numbers are study labels.
4. **Scoring and display.** [The validator](scripts/fidelity.py) retains the original contract and source-table digest with a study-relative data path. It reads the sealed answers. The verifier checks the rendered rows against the independent source parser, then joins the original claims to their targets and compares each [field record](evidence/fields.tsv). `NA` means inapplicable. Under V, `spelling_match` additionally checks the numeric token or decoded string against the source spelling. The decimal contract itself checks exact numerical equality.
5. **Pairing and reporting.** Reconstruct [pairs](evidence/pairs.tsv) from the design. Hold the fixture and one axis constant. Require two eligible observations in the same delivery class. Compare the pass flags and binding counts. An excluded side remains `NA`. The verifier also compares all numerical table bodies in the English and Chinese overviews and reports to the derived figures.

## Delivery

The original template is in Simplified Chinese. Assemble `opening`, a single LF, the V or C instruction, `separator`, the exact fixture bytes including their final LF, and `closing`. There is no LF after the closing tag. Hash UTF-8 bytes without a byte-order mark. For example, [the build JSON](data/fixtures/build.json) contains intentional backslashes. Preserve them.

**01.** Only the recorded manual Desktop text and the original answer are available for comparison with the plan. The exact-text rule failed. The later rule never applies retroactively.

**02–12.** Compare the request digest and the unedited recorded text with the plan. The direct route supplied a preview and an inbound XML field. The projection retains the full preview and the digest of the untruncated field’s inner XML text. Serialize the preview forward as XML text, escaping `&`, `<` and `>`, to check that digest. This is a corroboration of the recorded view, independent of classifying its content.

Use strict equality first. The only secondary candidate inserts one backslash immediately before each existing LF, prefixes the opening and closing evidence tags with one backslash each, then appends one bare LF. Compare the generated candidate exactly. Never strip characters from observed messages. Report this class separately. Any other mismatch is a deviation. The verifier reconciles the observed cohort and expects this publication’s inclusion decisions.

## Limits of verification

Recalculation can expose inconsistencies in these files. It cannot confirm private capture completeness, prove a model received particular backend bytes, independently repeat a session, establish human judgments or infer usage. Hash lists shipped with the data are consistency aids. They require an independently trusted copy to establish provenance.

The authors report a successful independent review of the internal evidence. The review decision and version metadata are provenance statements. The public verifier checks the numerical findings. It contains no private archive, client logs, host paths, account information or session identifiers. [References and rights](REFERENCES.md).
