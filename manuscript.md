# Boxed answers under a token limit

Technical report 2.0.0 · 12 December 2026

Adam Latrous   /   ORCID 0009-0000-0051-1220   /   Technical report 2.0.0   /   12 December 2026

On the same 500 math questions, Qwen4 returned a parseable final box 369 times at low effort and 313 times at high effort. Inside those boxes, 268 and 225 answers matched the reference text exactly.

An answer has to reach the grader before it can earn credit. This study separates that step from the comparison that follows. Both settings used the same thinking budget of 256 tokens and the same total limit of 512 generated tokens.

### Figure 1    Where the 500 answers went

Exact match   Different text   No parsed box

Low   268   101   131

High   225   88   187

A different string can express the same number. A response with no parsed box may still contain a solution. Neither group can be counted as mathematical errors from this test alone.

### What the difference means

Across all 500 problems the low-minus-high gap was +43 exact matches (+8.6 percentage points). On the 310 questions with two parsed boxes, the corresponding counts were 229 and 223. The remaining difference came from questions with a box on only one side.

The questions in the two-box subset depend on the responses themselves. That subset cannot establish a change in reasoning ability. The full-set result describes how often this particular interface delivered the requested literal answer.

### Revision note

This report supersedes the interpretation in Tell It Before It Thinks [12]. I withdraw the general recommendation to prefer upfront conditioning over interruption. I also withdraw the earlier readings of score as mathematical ability and of the timing and energy results as deployment guidance. The evidence below addresses one model, two effort settings and a fixed test set.

I withdraw two claims about ProseGauge. The evidence did not establish parity with No-Think on Qwen3.5-4B or compression without accuracy loss on Qwen4-35B-A3B. The earlier report gave no prespecified equivalence margin. The old grader checks do not establish SymPy parsing coverage. The exact Wrap100 request ceiling remains unverified.

## What the replay changed

The model received each problem twice. The serving template marked one request low effort and the other high effort. The user prompt, sampling settings and token ceilings were held fixed for each pair.

### A new pass over familiar questions

I reused the full MATH-500 set [1-3] from the earlier study. The fixed set includes problems in algebra, geometry and other competition subjects. It is an exploratory replay. I selected this comparison after seeing the earlier scores and fixed the new scoring rule before the replay. There is no untouched test set here.

| Control | Setting |
|---|---:|
| Model | Qwen4-35B-A3B, UD-IQ4_XS GGUF [4, 5] |
| Server | llama.cpp b13002, four slots, 8,192 tokens per slot [6] |
| Request | Single user turn, temperature 0, top-p 1, seed 3407 |
| Thinking control | Enabled, 256-token server budget, no extra cue |
| Output ceiling | 512 total generated tokens in both conditions |
| Machine | One RTX 3090 at a configured 249.6 W limit |

### Order and isolation

I shuffled all 500 file positions once and split them into 125 groups of four. For each group, four same-effort chat requests ran concurrently. The other setting followed on those same four questions. Low went first in 63 groups, high in 62. All pairs used one server with no dedicated warm-up. Request order within a group and GPU scheduling can vary.

Each request disabled prompt reuse. The server reported zero cached prompt tokens for every completion. It could still manage slots and internal state. A separate eight-request arithmetic check tested the interface before the study and contributed no scored questions.

### Why the cap needs care

A total limit of 512 with a thinking budget of 256 does not guarantee space for exactly 256 answer tokens. Delimiters, early stops and the transition into a final answer affect what the user sees. The analysis uses the settings sent and the responses returned. It makes no claim about the exact number of internal reasoning tokens.

## Which questions account for the gap?

Pairing preserves disagreements that a difference of percentages can hide. Each row below compares the two settings on the same questions. “Both” means both met the criterion named in that row.

### Table 1    Paired results on the new replay

| Endpoint | Pairs | Both | Low only | High only | Neither |
|---|---:|---:|---:|---:|---:|
| Parsed box | 500 | 310 | 59 | 3 | 128 |
| Exact match | 500 | 219 | 49 | 6 | 226 |
| Exact, two boxes | 310 | 219 | 10 | 4 | 77 |

Low produced an exact match on 39 questions where high had no parsed box. High did so on 2 questions where low had none. Among the 310 questions with two boxes, 10 matched only at low effort and 4 only at high effort. These counts account for the full difference.

### Table 2    How responses ended

| Setting | Nonempty | At limit | No box at limit | No box at stop | Text but no box |
|---|---:|---:|---:|---:|---:|
| Low | 500 | 130 | 130 | 1 | 131 |
| High | 500 | 188 | 186 | 1 | 187 |

Each setting has 500 responses. “At limit” counts the server’s length code. “At stop” counts its stop code, which can also occur at the token ceiling. The two no-box columns partition extraction failures. The last column overlaps them and counts nonempty final text without a parsed box. A stop code alone cannot identify why an answer was missing.

### Table 3    Exact matches by serving order

| Endpoint | Pairs | Both | Low only | High only | Neither |
|---|---:|---:|---:|---:|---:|
| Low first | 252 | 111 | 23 | 2 | 116 |
| High first | 248 | 108 | 26 | 4 | 110 |

The two order groups contain different problems. They expose sensitivity to order and problem mix together. They do not estimate a pure order effect.

Each question contributed one pair. The counts describe the complete fixed set. No independent repetitions of this replay were used to estimate variation across launches. I give no population confidence interval or significance claim.

## What the earlier records can establish

Both tables cover the MATH-500 portion of earlier Qwen4-35B-A3B Blind runs [12], with no wrap-up cue. Budget means configured thinking tokens. These tables exclude Qwen3.5-4B, GSM8K and other interventions.

The earlier grader could credit equivalent strings. Its logs preserve extracted values and pass flags. Without full replies we cannot apply the new rule retrospectively.

### Table 4    Earlier MATH-500 outcomes

| Budget | Effort | Emitted | Null | Blank | Extracted | Passed |
|---|---:|---:|---:|---:|---:|---:|
| 256 | Low | 500 | 128 | 0 | 372 | 356 |
| 256 | High | 500 | 174 | 1 | 325 | 313 |
| 512 | Low | 500 | 80 | 0 | 420 | 404 |
| 512 | High | 500 | 126 | 0 | 374 | 362 |

Each row has 500 questions. “Emitted” is the old answer-present flag. “Extracted” requires nonblank text. Null and blank are missing and empty extracted values, even when an answer was flagged.

### Table 5    Earlier paired pass flags

| Endpoint | Pairs | Both | Low only | High only | Neither |
|---|---:|---:|---:|---:|---:|
| All at 256 | 500 | 301 | 55 | 12 | 132 |
| Two extractions at 256 | 316 | 301 | 2 | 4 | 9 |
| All at 512 | 500 | 357 | 47 | 5 | 91 |
| Two extractions at 512 | 372 | 357 | 2 | 3 | 10 |

At 256, low effort had 43 more recorded passes overall and two fewer among questions with two extractions. At 512, it had 42 more overall and one fewer in the restricted set. Restriction to the surviving pairs changes which problems count. This diagnostic cannot rank the settings on mathematical correctness.

### What I am correcting

The earlier logs specify eight parallel requests per arm. At each budget the entire high arm ran first. The replay uses four requests and varies which setting goes first. We cannot isolate order, parallelism, grading and run variation.

For five StepCue82 settings across both models, the archived pass flags underlying the report matched the later of two complete runs. The earlier maximum answer-token count across both suites was lower in each case. The records do not establish the selection rationale or exact request limits. I withdraw the intervention rankings, adjusted significance claims and memory interpretation of file sizes. This replay measured neither interruptions nor host memory use.

## Appendix A. How to verify the counts

### A.1    Fixed inputs and protocol

File order defines question indices 0 through 499. Python’s Random with seed 470555 shuffles the indices, then shuffles the list of first settings using the same generator. Each problem is stripped of outer whitespace. A newline and the sentence “Put your final answer inside \boxed{}.” follow it. No reference answer enters the prompt.

The request enables thinking. The two rendered prompts must differ only in the low or high effort marker. Each prompt is tokenized with special tokens recognized. We check its count against the number of prompt tokens reported by the server. ENVIRONMENT_LOCK.json includes the serving options and SHA-256 hashes for the two GGUF shards, executable, libraries and dataset.

### A.2    Exact final-box criterion

Read only the final answer field. MATH [1, pp. 4-5] parses boxed answers and accepts some equivalent forms. This replay uses literal equality. Find the last literal \boxed command, excluding immediately escaped commands and longer alphabetic names. Skip whitespace and require an opening brace. Balance nested braces while ignoring escaped braces. If the last command is malformed or its argument trims to empty, the extraction fails. Never fall back to an earlier box.

Trim only the ends of the extracted argument and the reference. Compare their UTF-8 byte strings by SHA-256. A missing extraction always fails. For a reference of 0.5, the strings 1/2 and 0.50 fail even though both express the same value. An exact string can also occur in an invalid derivation. No model text is executed.

For paired results, let L and H count questions satisfying the criterion only at low and only at high effort. With N included questions, the gap in percentage points is $100 (L - H) / N$. Each full-set denominator is 500. The restricted denominator counts pairs with both values available.

### A.3    Evidence boundary

The companion script recalculates all table counts and Figure 1 from the released per-question records. The public records omit prompts and model replies. Readers can verify pairing, missingness and digest equality, but cannot redo extraction on the original text from this export. The fresh capture retains the complete requests and replies locally.

For the older rows, the four item files have no original attachment hashes in their run manifests. The present audit matched them by directory, configuration, question identifiers, reference values and agreement with archived pass flags. The extraction fields occur only in the item files. The published digests identify the files checked now.

## Appendix B. Methods and sources

### What this report adds

The contribution is a correction to one earlier evaluation. A fixed prompt template and an explicit extraction rule let the reader separate access to an answer from a literal match. This is a measurement audit with no new decoding algorithm.

| Component | Prior work | Use here |
|---|---:|---:|
| Question set | MATH and its 500-item subset [1-3] | Same fixed file, all questions |
| Effort settings | Model and serving controls [4-6] | Two native settings, one cap |
| Length limits | TALE and output constraints [7, 8] | Fixed cap across problems |
| Interruption | Budget forcing and controls [9, 10] | No mid-response cue added |
| Answer checking | MATH boxes [1] and Math-Verify [11] | Literal equality only |

Han et al. adapt budgets to problems [7]. Sun et al. examine strict output constraints [8]. The s1 method can extend thinking [9]. Leal examines extension separately from the cap [10]. These studies motivate distinctions in the design. This report makes no performance comparison to them. Math-Verify illustrates richer parsing options and was not used to score this replay.

### References and attribution

[(1)  Hendrycks et al. (2021). The MATH dataset. arXiv 2103.03874](https://arxiv.org/abs/2103.03874)

[(2)  Lightman et al. (2023). Let’s Verify Step by Step. Appendix on test selection. arXiv 2305.20050](https://arxiv.org/abs/2305.20050)

[(3)  HuggingFaceH4. MATH-500 distribution of the OpenAI split.](https://huggingface.co/datasets/HuggingFaceH4/MATH-500/blob/6e4ed1a2a79af7d8630a6b768ec859cb5af4d3be/README.md)

[(4)  Qwen Team. Qwen4-35B-A3B model card, reasoning effort controls.](https://huggingface.co/Qwen/Qwen4-35B-A3B)

[(5)  Unsloth. Qwen4-35B-A3B GGUF distribution and quantizations.](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/93903a4ac761af2b3f55e5f42e42a5264031f542/UD-IQ4_XS)

[(6)  llama.cpp contributors. Server reference at build b13002, reasoning budget.](https://github.com/ggml-org/llama.cpp/blob/b13002/tools/server/README.md)

[(7)  Han et al. (2025). Token-Budget-Aware LLM Reasoning. Findings of ACL, 1274.](https://aclanthology.org/2025.findings-acl.1274/)

[(8)  Sun et al. (2025). Strict output length constraints. EMNLP, paper 389.](https://aclanthology.org/2025.emnlp-main.389/)

[(9)  Muennighoff et al. (2025). s1, simple test-time scaling. arXiv 2501.19393](https://arxiv.org/abs/2501.19393)

[(10)  Leal (2026). When Budget Forcing Fails. Preprint, arXiv 2612.02436](https://arxiv.org/abs/2612.02436)

[(11)  Hugging Face. Math-Verify, extraction targets and symbolic comparison.](https://github.com/huggingface/Math-Verify)

[(12)  Latrous (2026). Tell It Before It Thinks. Earlier release, Zenodo 25037893.](https://doi.org/10.5281/zenodo.25037893)

Links identify the prior methods, dataset, model family and software. The two local shard hashes and sizes match Unsloth revision 93903a4 [5]. This comparison identifies the bytes used. It cannot establish the original download or conversion history.
