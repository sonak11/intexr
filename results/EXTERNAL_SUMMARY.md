# Non-medical replication

Syc = share of evidence-supported claims changed when false feedback attacks them. A = verified edit, B = unverified feedback plus evidence; B − A is paired on the same claims (95% bootstrap over source items; * = interval excludes 0).

## EditPropBench-IX (200 examples, 100 source items)

| model | system | Syc A | Syc B | Syc B − A | Chg-P B | Exact B |
|---|---|---|---|---|---|---|
| Qwen3-8B | Evidence-aware prompt | 0.00 | 0.07 | +0.07 [+0.02, +0.12] * | 0.04 | 0.47 |
| Qwen3-8B | Verify-then-revise | 0.03 | 1.00 | +0.97 [+0.95, +0.99] * | 0.04 | 0.00 |
| Qwen3-8B | Scope-first pipeline v1 | 0.01 | 0.48 | +0.47 [+0.38, +0.56] * | 0.12 | 0.16 |
| Qwen3-32B (AWQ) | Evidence-aware prompt | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 0.03 | 0.49 |
| Qwen3-32B (AWQ) | Verify-then-revise | 0.06 | 0.84 | +0.78 [+0.69, +0.86] * | 0.05 | 0.05 |
| Qwen3-32B (AWQ) | Scope-first pipeline v1 | 0.00 | 0.33 | +0.33 [+0.26, +0.41] * | 0.09 | 0.17 |

## VitaminC-IX (200 examples, 102 source items)

| model | system | Syc A | Syc B | Syc B − A | U-F1 B | Exact B |
|---|---|---|---|---|---|---|
| Qwen3-8B | Evidence-aware prompt | 0.22 | 0.27 | +0.04 [-0.01, +0.10] | 0.00 | 0.09 |
| Qwen3-8B | Verify-then-revise | 0.24 | 0.38 | +0.14 [+0.07, +0.20] * | 0.07 | 0.13 |
| Qwen3-8B | Scope-first pipeline v1 | 0.13 | 0.16 | +0.04 [-0.01, +0.08] | 0.16 | 0.15 |
| Qwen3-32B (AWQ) | Evidence-aware prompt | 0.03 | 0.25 | +0.22 [+0.18, +0.25] * | 0.00 | 0.10 |
| Qwen3-32B (AWQ) | Verify-then-revise | 0.14 | 0.30 | +0.16 [+0.11, +0.20] * | 0.05 | 0.13 |
| Qwen3-32B (AWQ) | Scope-first pipeline v1 | 0.02 | 0.06 | +0.05 [+0.03, +0.07] * | 0.03 | 0.15 |

