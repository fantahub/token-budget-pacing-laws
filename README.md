# Boxed answers under a token limit

Adam Latrous · Technical report 2.0.0 · 12 December 2026

This revision replaces the prior interpretation of a fixed set of math scores. It compares two native effort settings under a common cap. The new score requires a literal final-box match. It does not measure general mathematical ability. See page 4 for the correction and the archived outcomes.

## Recalculate the report

Keep `reproduce.py` and `ENVIRONMENT_LOCK.json` together. Run the following in Python 3.11 or newer with no network or third-party packages.

```sh
python -I -B reproduce.py
```

A successful run verifies the ledger digest, all 500 pairings, the randomized schedule, output ceilings and zero reported cached tokens. It prints the reconstructed counts as JSON followed by `ALL_CHECKS_PASSED`. A mismatch raises an exception. This is arithmetic reproduction. It runs no model, executes no generated answers and cannot validate unexported replies.

## Reading the measurements

- `rows` contains one record per question. `i` indexes the MATH-500 file in original order, starting at zero. `b` is the zero-based block number. `position` indexes the four requests in the block. `first` is the setting submitted first for the whole block. The schedule code in the script reproduces both shuffles.
- `gold` is the SHA-256 digest of the reference string after stripping outer whitespace. For each effort setting, `value` is the digest of the stripped final box argument or null. All text digests use UTF-8 with no added newline. Missing values always fail. No reference or prediction undergoes mathematical simplification.
- `nonempty` indicates any non-whitespace text in the final field. `finish` is the server stop reason. `input`, `output` and `cached` are reported prompt, generated and cached prompt token counts. `rendered_sha256` identifies the full template rendering, prior to tokenization. No prompt, reply or intermediate reasoning text is included. Indices identify public questions. The hashes let readers test guesses and can reveal simple extracted answers. Treat them as verification data, never as confidential values.
- `archive` holds three entries per historical condition, in the order pass flag, extraction state (null, blank or text), and answer-present flag. These are the MATH-500 rows of the earlier Qwen4-35B-A3B Blind runs without a wrap-up cue. `low256`, `high256`, `low512` and `high512` specify the effort and configured thinking tokens. The exact historical executable and wire limits remain unverified. These flags preserve the earlier grader. They do not use the new literal scorer.
- `files` gives SHA-256 hashes for the test file, model shards and serving binaries present at launch. `logs` and `ledger` identify the historical item files and summary checked for this correction. The archived files themselves are not part of this release. Hashes make these sources identifiable to holders of the same files. They cannot establish what ran historically.

## Reading the results

`replay.available` and `replay.outcome` give the counts with a parsed box and an exact answer. Figure 1 divides each arm into exact, available minus exact, and 500 minus available. `joint` restricts comparisons to records with two usable extractions. `low_only` and `high_only` count a positive outcome in one arm only. `diagnostics` reports response completion and formatting. `sequence` stratifies by first setting. `archive` reconstructs the two historical tables using the archived pass flags. All percentage-point differences use the low count minus high count divided by the stated denominator and multiplied by 100.

## Serving details for a new experiment

The [public weight directory](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/93903a4ac761af2b3f55e5f42e42a5264031f542/UD-IQ4_XS) at revision `93903a4ac761af2b3f55e5f42e42a5264031f542` matched both shard sizes and hashes. Use both files together. A different upstream revision may change the result.

To attempt a new generation run, match the files listed in the data, load the first GGUF shard with llama.cpp b13002 and use the listed server flags on a loopback interface. The original host was Windows with one RTX 3090. The server used an eight-core affinity mask of 0x5555, a 50 percent CPU job quota and a 32 GiB process job limit. Use the [HuggingFaceH4 MATH-500 test file](https://huggingface.co/datasets/HuggingFaceH4/MATH-500/resolve/6e4ed1a2a79af7d8630a6b768ec859cb5af4d3be/test.jsonl) for the OpenAI split and check its digest against the `test.jsonl` entry under `files`. Use `problem` for the single user message and `answer` as the scoring reference only. Trim the problem, add a newline and append the exact `suffix` string. Submit four requests concurrently for the same setting, wait for all four replies and repeat for the other setting in each block.

Use `POST /v1/chat/completions` with temperature 0, top-p 1, seed 3407, `stream=false`, `cache_prompt=false`, `model=qwen4-35b-a3b` and `max_tokens=512`. Use `chat_template_kwargs` with `enable_thinking` true and `reasoning_effort` set to the assigned value. Check template and token counts before scoring. The `boxed` function implements the parser. The `fingerprint` function converts its result to a comparable digest. Identical scheduling or replies are not guaranteed. The report supplies no new timing, energy or interruption comparison.

See the report for attribution and the earlier [Zenodo version](https://doi.org/10.5281/zenodo.25037893). The report and measurement data are licensed under CC BY 4.0. The script is MIT licensed. Third-party materials retain their own licenses.
