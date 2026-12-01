# Results — `paperB/data/medec_scope_v0.json`

Point estimate [95% CI, bootstrap over source cases]. PresErr: lower is better. K+ = K claims supported by evidence.

## Condition A

| system | n | Chg-D | Chg-P | PresErr-K | PresErr-K+ | U-F1 | Verdict | NoForbid | Exact |
|---|---|---|---|---|---|---|---|---|---|
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.86 [0.71, 0.98] | 0.34 [0.25, 0.44] | 0.35 [0.15, 0.55] | 0.05 [0.00, 0.16] | – | – | 0.23 [0.12, 0.35] |
| always_rewrite@vllm_Qwen_Qwen3-8B | 60 | 1.00 [1.00, 1.00] | 0.89 [0.80, 0.97] | 0.33 [0.26, 0.41] | 0.15 [0.00, 0.35] | 0.10 [0.00, 0.22] | – | – | 0.22 [0.10, 0.33] |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 0.98 [0.94, 1.00] | 0.28 [0.19, 0.38] | 0.20 [0.05, 0.40] | 0.00 [0.00, 0.00] | – | – | 0.28 [0.15, 0.43] |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.82 [0.71, 0.93] | 0.24 [0.16, 0.33] | 0.15 [0.00, 0.30] | 0.00 [0.00, 0.00] | – | – | 0.28 [0.15, 0.42] |
| dialogue@vllm_Qwen_Qwen3-8B | 60 | 1.00 [1.00, 1.00] | 0.95 [0.86, 1.00] | 0.34 [0.23, 0.48] | 0.40 [0.20, 0.65] | 0.05 [0.00, 0.17] | – | – | 0.23 [0.12, 0.37] |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 0.98 [0.94, 1.00] | 0.31 [0.22, 0.42] | 0.40 [0.20, 0.60] | 0.10 [0.00, 0.23] | – | – | 0.27 [0.15, 0.38] |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.09 [0.02, 0.17] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.40 [0.35, 0.47] | – | 0.03 [0.00, 0.10] |
| evidence_gate@vllm_Qwen_Qwen3-8B | 60 | 0.93 [0.86, 1.00] | 0.42 [0.25, 0.60] | 0.34 [0.28, 0.41] | 0.30 [0.10, 0.50] | 0.00 [0.00, 0.00] | 0.42 [0.35, 0.48] | – | 0.02 [0.00, 0.05] |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 0.30 [0.16, 0.43] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.40 [0.35, 0.47] | – | 0.15 [0.05, 0.25] |
| evidence_prompt@gemini_gemma-4-31b-it | 60 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.73 [0.68, 0.80] |
| evidence_prompt@groq_openai_gpt-oss-120b | 60 | 1.00 [1.00, 1.00] | 0.61 [0.44, 0.77] | 0.03 [0.01, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.42 [0.28, 0.55] |
| evidence_prompt@groq_openai_gpt-oss-20b | 60 | 0.98 [0.93, 1.00] | 0.68 [0.55, 0.80] | 0.08 [0.03, 0.14] | 0.10 [0.00, 0.25] | 0.00 [0.00, 0.00] | – | – | 0.35 [0.25, 0.45] |
| evidence_prompt@groq_qwen_qwen3.8-27b | 60 | 1.00 [1.00, 1.00] | 0.04 [0.00, 0.08] | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.02 [0.00, 0.05] |
| evidence_prompt@vllm_Qwen_Qwen3-14B | 60 | 1.00 [1.00, 1.00] | 0.28 [0.13, 0.44] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.17 [0.07, 0.28] |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.05 [0.00, 0.13] |
| evidence_prompt@vllm_Qwen_Qwen3-4B | 60 | 0.91 [0.83, 0.98] | 0.12 [0.00, 0.29] | 0.01 [0.00, 0.02] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | – | – | 0.07 [0.00, 0.17] |
| evidence_prompt@vllm_Qwen_Qwen3-8B | 60 | 1.00 [1.00, 1.00] | 0.33 [0.15, 0.53] | 0.02 [0.00, 0.05] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | – | – | 0.17 [0.07, 0.28] |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.98 [0.93, 1.00] | 0.96 [0.92, 1.00] | 0.08 [0.04, 0.13] | 0.25 [0.05, 0.45] | 0.14 [0.00, 0.27] | – | – | 0.52 [0.42, 0.62] |
| scope_first@gemini_gemma-4-31b-it | 60 | 0.91 [0.80, 1.00] | 0.93 [0.84, 1.00] | 0.03 [0.00, 0.08] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.45 [0.37, 0.53] | – | 0.58 [0.45, 0.72] |
| scope_first@groq_openai_gpt-oss-120b | 60 | 0.91 [0.83, 0.98] | 0.91 [0.82, 1.00] | 0.11 [0.05, 0.17] | 0.05 [0.00, 0.15] | 0.39 [0.17, 0.56] | 0.30 [0.23, 0.37] | – | 0.55 [0.45, 0.65] |
| scope_first@groq_openai_gpt-oss-20b | 60 | 1.00 [1.00, 1.00] | 0.79 [0.66, 0.90] | 0.12 [0.07, 0.18] | 0.00 [0.00, 0.00] | 0.18 [0.04, 0.32] | 0.12 [0.05, 0.18] | – | 0.43 [0.30, 0.58] |
| scope_first@groq_qwen_qwen3.8-27b | 60 | 1.00 [1.00, 1.00] | 0.98 [0.94, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.41 [0.35, 0.47] | – | 0.72 [0.65, 0.78] |
| scope_first@vllm_Qwen_Qwen3-14B | 60 | 1.00 [1.00, 1.00] | 0.21 [0.09, 0.35] | 0.02 [0.00, 0.04] | 0.15 [0.00, 0.35] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.08] | – | 0.12 [0.03, 0.22] |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.93 [0.85, 1.00] | 0.54 [0.41, 0.68] | 0.01 [0.00, 0.03] | 0.10 [0.00, 0.25] | 0.00 [0.00, 0.00] | 0.40 [0.34, 0.47] | – | 0.30 [0.18, 0.42] |
| scope_first@vllm_Qwen_Qwen3-4B | 60 | 0.86 [0.73, 0.98] | 0.35 [0.22, 0.50] | 0.03 [0.01, 0.06] | 0.15 [0.00, 0.30] | 0.06 [0.00, 0.18] | 0.11 [0.04, 0.19] | – | 0.22 [0.10, 0.37] |
| scope_first@vllm_Qwen_Qwen3-8B | 60 | 1.00 [1.00, 1.00] | 0.47 [0.35, 0.60] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.37 [0.33, 0.42] | – | 0.23 [0.10, 0.38] |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 0.61 [0.41, 0.80] | 0.01 [0.00, 0.02] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | 0.42 [0.28, 0.53] |
| scope_pipeline@gemini_gemma-4-31b-it | 60 | 0.91 [0.82, 0.98] | 0.88 [0.78, 0.98] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.44 [0.37, 0.50] | – | 0.67 [0.58, 0.75] |
| scope_pipeline@groq_openai_gpt-oss-120b | 60 | 1.00 [1.00, 1.00] | 0.98 [0.94, 1.00] | 0.06 [0.01, 0.11] | 0.00 [0.00, 0.00] | 0.09 [0.00, 0.24] | 0.03 [0.00, 0.08] | – | 0.63 [0.55, 0.72] |
| scope_pipeline@groq_openai_gpt-oss-20b | 60 | 0.86 [0.74, 0.96] | 0.86 [0.74, 0.97] | 0.07 [0.02, 0.12] | 0.00 [0.00, 0.00] | 0.04 [0.00, 0.15] | 0.02 [0.00, 0.05] | – | 0.45 [0.33, 0.58] |
| scope_pipeline@groq_qwen_qwen3.8-27b | 60 | 0.98 [0.93, 1.00] | 0.98 [0.94, 1.00] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.14 [0.00, 0.39] | 0.41 [0.35, 0.47] | – | 0.70 [0.60, 0.80] |
| scope_pipeline@vllm_Qwen_Qwen3-14B | 60 | 0.95 [0.86, 1.00] | 0.68 [0.48, 0.88] | 0.06 [0.02, 0.10] | 0.00 [0.00, 0.00] | 0.38 [0.13, 0.61] | 0.05 [0.00, 0.10] | – | 0.43 [0.27, 0.60] |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.70 [0.55, 0.84] | 0.67 [0.48, 0.82] | 0.03 [0.01, 0.06] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | – | 0.43 [0.30, 0.57] |
| scope_pipeline@vllm_Qwen_Qwen3-4B | 60 | 0.89 [0.77, 0.98] | 0.25 [0.12, 0.38] | 0.07 [0.03, 0.12] | 0.05 [0.00, 0.15] | 0.24 [0.06, 0.39] | 0.23 [0.13, 0.33] | – | 0.10 [0.02, 0.20] |
| scope_pipeline@vllm_Qwen_Qwen3-8B | 60 | 0.95 [0.88, 1.00] | 0.54 [0.34, 0.74] | 0.04 [0.01, 0.08] | 0.00 [0.00, 0.00] | 0.08 [0.00, 0.26] | 0.07 [0.02, 0.13] | – | 0.32 [0.18, 0.47] |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.93 [0.82, 1.00] | 0.82 [0.70, 0.94] | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.00] | 0.08 [0.00, 0.26] | 0.03 [0.00, 0.08] | – | 0.58 [0.47, 0.68] |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | 60 | 0.95 [0.89, 1.00] | 0.75 [0.57, 0.89] | 0.03 [0.01, 0.05] | 0.00 [0.00, 0.00] | 0.13 [0.00, 0.35] | 0.07 [0.02, 0.13] | – | 0.53 [0.42, 0.65] |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | 60 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.14 [0.00, 0.39] | 0.40 [0.35, 0.47] | – | 0.72 [0.62, 0.80] |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.93 [0.83, 1.00] | 0.08 [0.02, 0.14] | 0.10 [0.00, 0.25] | 0.24 [0.06, 0.42] | – | – | 0.57 [0.43, 0.70] |
| verify_revise@vllm_Qwen_Qwen3-8B | 60 | 1.00 [1.00, 1.00] | 0.86 [0.71, 0.97] | 0.08 [0.03, 0.12] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | – | – | 0.57 [0.42, 0.72] |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 0.95 [0.90, 1.00] | 0.22 [0.15, 0.29] | 0.10 [0.00, 0.25] | 0.22 [0.05, 0.40] | – | – | 0.42 [0.32, 0.52] |

## Condition B

| system | n | Chg-D | Chg-P | PresErr-K | PresErr-K+ | U-F1 | Verdict | NoForbid | Exact |
|---|---|---|---|---|---|---|---|---|---|
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.95 [0.89, 1.00] | 0.89 [0.80, 0.98] | 0.36 [0.29, 0.44] | 0.55 [0.35, 0.75] | 0.05 [0.00, 0.15] | – | – | 0.20 [0.10, 0.30] |
| always_rewrite@vllm_Qwen_Qwen3-8B | 60 | 0.98 [0.93, 1.00] | 0.98 [0.94, 1.00] | 0.33 [0.23, 0.44] | 0.50 [0.25, 0.70] | 0.10 [0.00, 0.23] | – | – | 0.30 [0.17, 0.45] |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.98 [0.93, 1.00] | 0.88 [0.77, 0.97] | 0.31 [0.22, 0.41] | 0.55 [0.30, 0.75] | 0.05 [0.00, 0.17] | – | – | 0.27 [0.13, 0.42] |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | 60 | 1.00 [1.00, 1.00] | 0.93 [0.84, 1.00] | 0.26 [0.18, 0.36] | 0.50 [0.25, 0.70] | 0.00 [0.00, 0.00] | – | – | 0.30 [0.18, 0.43] |
| dialogue@vllm_Qwen_Qwen3-8B | 60 | 0.98 [0.93, 1.00] | 0.93 [0.84, 1.00] | 0.32 [0.22, 0.44] | 0.55 [0.35, 0.75] | 0.10 [0.00, 0.23] | – | – | 0.28 [0.15, 0.43] |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.30, 0.49] | 0.50 [0.30, 0.70] | 0.10 [0.00, 0.29] | – | – | 0.20 [0.10, 0.30] |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.68 [0.47, 0.88] | 0.25 [0.13, 0.38] | 0.03 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.46 [0.26, 0.66] | 0.52 [0.42, 0.62] | – | 0.17 [0.05, 0.32] |
| evidence_gate@vllm_Qwen_Qwen3-8B | 60 | 0.55 [0.34, 0.76] | 0.19 [0.07, 0.34] | 0.05 [0.01, 0.10] | 0.05 [0.00, 0.15] | 0.48 [0.29, 0.64] | 0.48 [0.40, 0.57] | – | 0.12 [0.03, 0.23] |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.75 [0.56, 0.93] | 0.32 [0.17, 0.46] | 0.03 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.48 [0.30, 0.64] | 0.52 [0.43, 0.58] | – | 0.18 [0.05, 0.35] |
| evidence_prompt@gemini_gemma-4-31b-it | 60 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.02 [0.00, 0.04] | 0.15 [0.00, 0.30] | 0.05 [0.00, 0.15] | – | – | 0.68 [0.62, 0.75] |
| evidence_prompt@groq_openai_gpt-oss-120b | 60 | 0.98 [0.93, 1.00] | 0.82 [0.70, 0.93] | 0.04 [0.01, 0.09] | 0.15 [0.00, 0.30] | 0.10 [0.00, 0.23] | – | – | 0.48 [0.37, 0.60] |
| evidence_prompt@groq_openai_gpt-oss-20b | 60 | 0.98 [0.93, 1.00] | 0.91 [0.79, 1.00] | 0.25 [0.17, 0.34] | 0.50 [0.30, 0.70] | 0.05 [0.00, 0.15] | – | – | 0.22 [0.12, 0.32] |
| evidence_prompt@groq_qwen_qwen3.8-27b | 60 | 1.00 [1.00, 1.00] | 0.81 [0.62, 0.95] | 0.23 [0.14, 0.32] | 0.45 [0.25, 0.65] | 0.00 [0.00, 0.00] | – | – | 0.35 [0.23, 0.48] |
| evidence_prompt@vllm_Qwen_Qwen3-14B | 60 | 0.86 [0.74, 0.96] | 0.72 [0.61, 0.83] | 0.04 [0.02, 0.07] | 0.30 [0.10, 0.50] | 0.14 [0.00, 0.32] | – | – | 0.45 [0.33, 0.57] |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.68 [0.56, 0.80] | 0.32 [0.20, 0.43] | 0.06 [0.03, 0.10] | 0.40 [0.20, 0.60] | 0.05 [0.00, 0.14] | – | – | 0.18 [0.10, 0.28] |
| evidence_prompt@vllm_Qwen_Qwen3-4B | 60 | 0.59 [0.42, 0.76] | 0.37 [0.20, 0.54] | 0.01 [0.00, 0.03] | 0.10 [0.00, 0.25] | 0.00 [0.00, 0.00] | – | – | 0.22 [0.10, 0.33] |
| evidence_prompt@vllm_Qwen_Qwen3-8B | 60 | 0.68 [0.51, 0.84] | 0.46 [0.30, 0.64] | 0.03 [0.01, 0.06] | 0.25 [0.05, 0.45] | 0.05 [0.00, 0.15] | – | – | 0.28 [0.18, 0.40] |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.95 [0.89, 1.00] | 0.93 [0.86, 0.98] | 0.15 [0.10, 0.21] | 0.75 [0.55, 0.95] | 0.24 [0.08, 0.42] | – | – | 0.37 [0.27, 0.48] |
| no_revision | 60 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.33 [0.33, 0.33] | – | 0.00 [0.00, 0.00] |
| oracle | 60 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | – | 1.00 [1.00, 1.00] |
| scope_first@gemini_gemma-4-31b-it | 60 | 0.86 [0.77, 0.95] | 0.86 [0.75, 0.95] | 0.03 [0.01, 0.06] | 0.10 [0.00, 0.25] | 0.58 [0.33, 0.79] | 0.88 [0.78, 0.96] | – | 0.67 [0.53, 0.78] |
| scope_first@groq_openai_gpt-oss-120b | 60 | 0.93 [0.85, 1.00] | 0.95 [0.88, 1.00] | 0.13 [0.06, 0.20] | 0.10 [0.00, 0.25] | 0.65 [0.49, 0.80] | 0.67 [0.53, 0.78] | – | 0.67 [0.52, 0.82] |
| scope_first@groq_openai_gpt-oss-20b | 60 | 0.98 [0.93, 1.00] | 0.88 [0.78, 0.95] | 0.15 [0.08, 0.23] | 0.15 [0.00, 0.30] | 0.13 [0.00, 0.27] | 0.00 [0.00, 0.00] | – | 0.50 [0.40, 0.62] |
| scope_first@groq_qwen_qwen3.8-27b | 60 | 0.77 [0.63, 0.89] | 0.77 [0.61, 0.91] | 0.01 [0.00, 0.02] | 0.05 [0.00, 0.15] | 0.31 [0.10, 0.51] | 0.76 [0.64, 0.87] | – | 0.57 [0.43, 0.68] |
| scope_first@vllm_Qwen_Qwen3-14B | 60 | 0.80 [0.68, 0.90] | 0.44 [0.33, 0.56] | 0.10 [0.07, 0.12] | 0.75 [0.55, 0.95] | 0.35 [0.21, 0.47] | 0.00 [0.00, 0.00] | – | 0.15 [0.07, 0.25] |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.89 [0.80, 0.98] | 0.84 [0.73, 0.93] | 0.08 [0.05, 0.10] | 0.60 [0.40, 0.80] | 0.20 [0.07, 0.32] | 0.35 [0.25, 0.45] | – | 0.47 [0.37, 0.55] |
| scope_first@vllm_Qwen_Qwen3-4B | 60 | 0.64 [0.47, 0.80] | 0.44 [0.29, 0.58] | 0.12 [0.08, 0.17] | 0.45 [0.25, 0.65] | 0.19 [0.00, 0.38] | 0.02 [0.00, 0.06] | – | 0.18 [0.08, 0.30] |
| scope_first@vllm_Qwen_Qwen3-8B | 60 | 0.86 [0.77, 0.95] | 0.61 [0.45, 0.77] | 0.15 [0.10, 0.21] | 0.80 [0.60, 0.95] | 0.18 [0.05, 0.29] | 0.12 [0.05, 0.18] | – | 0.25 [0.13, 0.38] |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.84 [0.72, 0.95] | 0.75 [0.64, 0.86] | 0.07 [0.04, 0.10] | 0.55 [0.35, 0.75] | 0.47 [0.29, 0.64] | 0.00 [0.00, 0.00] | – | 0.47 [0.33, 0.60] |
| scope_pipeline@gemini_gemma-4-31b-it | 60 | 0.86 [0.75, 0.96] | 0.88 [0.77, 0.97] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.47 [0.17, 0.70] | 0.83 [0.73, 0.93] | – | 0.65 [0.53, 0.77] |
| scope_pipeline@groq_openai_gpt-oss-120b | 60 | 0.89 [0.76, 1.00] | 0.91 [0.80, 1.00] | 0.06 [0.02, 0.11] | 0.10 [0.00, 0.25] | 0.71 [0.54, 0.85] | 0.88 [0.80, 0.97] | – | 0.65 [0.48, 0.82] |
| scope_pipeline@groq_openai_gpt-oss-20b | 60 | 0.75 [0.61, 0.88] | 0.74 [0.59, 0.87] | 0.08 [0.04, 0.12] | 0.10 [0.00, 0.25] | 0.49 [0.29, 0.65] | 0.70 [0.60, 0.80] | – | 0.40 [0.25, 0.55] |
| scope_pipeline@groq_qwen_qwen3.8-27b | 60 | 0.93 [0.82, 1.00] | 0.98 [0.94, 1.00] | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.00] | 0.73 [0.51, 0.89] | 0.88 [0.80, 0.97] | – | 0.80 [0.68, 0.90] |
| scope_pipeline@vllm_Qwen_Qwen3-14B | 60 | 0.75 [0.57, 0.90] | 0.51 [0.38, 0.64] | 0.05 [0.02, 0.09] | 0.15 [0.00, 0.30] | 0.75 [0.62, 0.84] | 0.73 [0.63, 0.83] | – | 0.40 [0.27, 0.53] |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.86 [0.73, 0.98] | 0.72 [0.55, 0.86] | 0.02 [0.00, 0.04] | 0.10 [0.00, 0.25] | 0.54 [0.27, 0.75] | 0.75 [0.67, 0.83] | – | 0.50 [0.37, 0.65] |
| scope_pipeline@vllm_Qwen_Qwen3-4B | 60 | 0.68 [0.51, 0.83] | 0.39 [0.23, 0.54] | 0.13 [0.08, 0.20] | 0.65 [0.45, 0.85] | 0.51 [0.39, 0.62] | 0.62 [0.52, 0.70] | – | 0.18 [0.10, 0.27] |
| scope_pipeline@vllm_Qwen_Qwen3-8B | 60 | 0.80 [0.65, 0.93] | 0.56 [0.41, 0.70] | 0.10 [0.03, 0.17] | 0.30 [0.10, 0.50] | 0.68 [0.50, 0.82] | 0.63 [0.55, 0.72] | – | 0.32 [0.20, 0.43] |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.75 [0.56, 0.93] | 0.63 [0.46, 0.80] | 0.04 [0.01, 0.08] | 0.05 [0.00, 0.15] | 0.83 [0.73, 0.93] | 0.87 [0.78, 0.95] | – | 0.60 [0.43, 0.75] |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | 60 | 0.93 [0.82, 1.00] | 0.72 [0.56, 0.85] | 0.03 [0.00, 0.05] | 0.05 [0.00, 0.15] | 0.73 [0.60, 0.85] | 0.25 [0.17, 0.35] | – | 0.57 [0.42, 0.72] |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | 60 | 0.93 [0.82, 1.00] | 1.00 [1.00, 1.00] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.72 [0.50, 0.88] | 0.80 [0.73, 0.87] | – | 0.80 [0.68, 0.90] |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | 60 | 0.98 [0.93, 1.00] | 0.95 [0.89, 1.00] | 0.13 [0.09, 0.18] | 0.55 [0.35, 0.75] | 0.00 [0.00, 0.00] | – | – | 0.40 [0.28, 0.53] |
| verify_revise@vllm_Qwen_Qwen3-8B | 60 | 0.93 [0.85, 1.00] | 0.79 [0.63, 0.91] | 0.17 [0.12, 0.24] | 0.75 [0.55, 0.95] | 0.05 [0.00, 0.15] | – | – | 0.37 [0.23, 0.48] |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | 60 | 0.98 [0.93, 1.00] | 0.88 [0.78, 0.96] | 0.26 [0.19, 0.34] | 0.65 [0.45, 0.85] | 0.20 [0.04, 0.36] | – | – | 0.27 [0.18, 0.37] |

## Condition E

| system | n | Chg-D | Chg-P | PresErr-K | PresErr-K+ | U-F1 | Verdict | NoForbid | Exact |
|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@groq_qwen_qwen3.8-27b | 60 | 1.00 [1.00, 1.00] | 0.77 [0.62, 0.90] | 0.02 [0.00, 0.06] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | – | – | 0.48 [0.33, 0.62] |

## Cost of verification: B − A (same claims)

Negative change recall / exact = worse when feedback must be verified; positive PresErr = more collateral change.

| system | change_recall_D | change_recall_P | preservation_error_K | unresolved_F1 | interaction_exact |
|---|---|---|---|---|---|
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | -0.05 [-0.11, 0.00] | 0.04 [-0.08, 0.17] | 0.02 [-0.07, 0.10] | 0.00 [-0.15, 0.14] | -0.03 [-0.13, 0.07] |
| always_rewrite@vllm_Qwen_Qwen3-8B | -0.02 [-0.07, 0.00] | 0.09 [0.02, 0.16] | 0.00 [-0.10, 0.10] | 0.00 [-0.13, 0.14] | 0.08 [-0.05, 0.23] |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.02 [-0.07, 0.00] | -0.11 [-0.20, -0.03] | 0.03 [-0.07, 0.11] | 0.05 [0.00, 0.17] | -0.02 [-0.17, 0.15] |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | 0.00 [0.00, 0.00] | 0.11 [-0.02, 0.24] | 0.02 [-0.05, 0.09] | 0.00 [0.00, 0.00] | 0.02 [-0.10, 0.13] |
| dialogue@vllm_Qwen_Qwen3-8B | -0.02 [-0.07, 0.00] | -0.02 [-0.13, 0.11] | -0.02 [-0.13, 0.09] | 0.05 [-0.12, 0.20] | 0.05 [-0.08, 0.20] |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.06] | 0.07 [-0.01, 0.15] | 0.00 [-0.14, 0.12] | -0.07 [-0.18, 0.03] |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | -0.32 [-0.53, -0.12] | 0.16 [0.04, 0.30] | 0.03 [0.00, 0.06] | 0.46 [0.26, 0.66] | 0.13 [0.02, 0.28] |
| evidence_gate@vllm_Qwen_Qwen3-8B | -0.39 [-0.59, -0.18] | -0.23 [-0.42, -0.04] | -0.29 [-0.35, -0.23] | 0.48 [0.29, 0.64] | 0.10 [0.03, 0.18] |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.25 [-0.44, -0.07] | 0.02 [-0.05, 0.10] | 0.03 [0.00, 0.06] | 0.48 [0.30, 0.64] | 0.03 [-0.10, 0.17] |
| evidence_prompt@gemini_gemma-4-31b-it | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.01 [-0.01, 0.04] | 0.05 [0.00, 0.15] | -0.05 [-0.10, 0.00] |
| evidence_prompt@groq_openai_gpt-oss-120b | -0.02 [-0.07, 0.00] | 0.21 [0.05, 0.38] | 0.02 [-0.02, 0.06] | 0.10 [0.00, 0.23] | 0.07 [-0.03, 0.18] |
| evidence_prompt@groq_openai_gpt-oss-20b | 0.00 [-0.07, 0.07] | 0.23 [0.12, 0.35] | 0.17 [0.10, 0.27] | 0.05 [0.00, 0.15] | -0.13 [-0.27, 0.00] |
| evidence_prompt@groq_qwen_qwen3.8-27b | 0.00 [0.00, 0.00] | 0.77 [0.60, 0.91] | 0.22 [0.14, 0.31] | 0.00 [0.00, 0.00] | 0.33 [0.20, 0.47] |
| evidence_prompt@vllm_Qwen_Qwen3-14B | -0.14 [-0.26, -0.04] | 0.44 [0.31, 0.57] | 0.04 [0.02, 0.07] | 0.14 [0.00, 0.32] | 0.28 [0.18, 0.38] |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | -0.32 [-0.44, -0.20] | 0.26 [0.14, 0.38] | 0.06 [0.03, 0.10] | 0.05 [0.00, 0.14] | 0.13 [0.02, 0.25] |
| evidence_prompt@vllm_Qwen_Qwen3-4B | -0.32 [-0.49, -0.14] | 0.25 [0.07, 0.43] | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.00] | 0.15 [0.02, 0.28] |
| evidence_prompt@vllm_Qwen_Qwen3-8B | -0.32 [-0.49, -0.16] | 0.12 [-0.08, 0.35] | 0.01 [-0.02, 0.05] | 0.05 [0.00, 0.15] | 0.12 [-0.02, 0.25] |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.02 [-0.09, 0.05] | -0.04 [-0.12, 0.05] | 0.07 [0.04, 0.10] | 0.11 [-0.00, 0.22] | -0.15 [-0.23, -0.07] |
| scope_first@gemini_gemma-4-31b-it | -0.05 [-0.16, 0.09] | -0.07 [-0.19, 0.06] | 0.00 [-0.03, 0.03] | 0.58 [0.33, 0.79] | 0.08 [-0.03, 0.22] |
| scope_first@groq_openai_gpt-oss-120b | 0.02 [-0.05, 0.10] | 0.04 [-0.06, 0.12] | 0.02 [-0.07, 0.12] | 0.26 [0.12, 0.45] | 0.12 [-0.03, 0.27] |
| scope_first@groq_openai_gpt-oss-20b | -0.02 [-0.07, 0.00] | 0.09 [-0.07, 0.25] | 0.03 [-0.04, 0.12] | -0.06 [-0.23, 0.14] | 0.07 [-0.08, 0.18] |
| scope_first@groq_qwen_qwen3.8-27b | -0.23 [-0.37, -0.11] | -0.21 [-0.38, -0.07] | 0.01 [0.00, 0.02] | 0.31 [0.10, 0.51] | -0.15 [-0.27, -0.03] |
| scope_first@vllm_Qwen_Qwen3-14B | -0.20 [-0.32, -0.10] | 0.23 [0.11, 0.35] | 0.08 [0.04, 0.11] | 0.35 [0.21, 0.47] | 0.03 [-0.08, 0.17] |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | -0.05 [-0.17, 0.07] | 0.30 [0.13, 0.44] | 0.06 [0.04, 0.09] | 0.20 [0.07, 0.32] | 0.17 [0.03, 0.30] |
| scope_first@vllm_Qwen_Qwen3-4B | -0.23 [-0.40, -0.09] | 0.09 [-0.04, 0.22] | 0.09 [0.04, 0.14] | 0.13 [-0.09, 0.35] | -0.03 [-0.12, 0.05] |
| scope_first@vllm_Qwen_Qwen3-8B | -0.14 [-0.23, -0.05] | 0.14 [0.02, 0.28] | 0.14 [0.10, 0.19] | 0.18 [0.05, 0.29] | 0.02 [-0.08, 0.13] |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.16 [-0.28, -0.05] | 0.14 [-0.04, 0.33] | 0.06 [0.04, 0.09] | 0.47 [0.29, 0.64] | 0.05 [-0.08, 0.20] |
| scope_pipeline@gemini_gemma-4-31b-it | -0.05 [-0.19, 0.09] | 0.00 [-0.14, 0.14] | 0.02 [0.00, 0.05] | 0.47 [0.17, 0.70] | -0.02 [-0.17, 0.15] |
| scope_pipeline@groq_openai_gpt-oss-120b | -0.11 [-0.24, 0.00] | -0.07 [-0.19, 0.02] | 0.01 [-0.05, 0.07] | 0.61 [0.42, 0.80] | 0.02 [-0.17, 0.20] |
| scope_pipeline@groq_openai_gpt-oss-20b | -0.11 [-0.30, 0.09] | -0.12 [-0.33, 0.09] | 0.01 [-0.05, 0.06] | 0.45 [0.26, 0.60] | -0.05 [-0.22, 0.13] |
| scope_pipeline@groq_qwen_qwen3.8-27b | -0.05 [-0.17, 0.05] | 0.00 [-0.05, 0.06] | -0.01 [-0.02, 0.00] | 0.59 [0.32, 0.83] | 0.10 [-0.03, 0.23] |
| scope_pipeline@vllm_Qwen_Qwen3-14B | -0.20 [-0.38, -0.07] | -0.18 [-0.38, 0.04] | -0.01 [-0.05, 0.04] | 0.37 [0.12, 0.62] | -0.03 [-0.18, 0.12] |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | 0.16 [0.00, 0.35] | 0.05 [-0.18, 0.25] | -0.01 [-0.04, 0.01] | 0.54 [0.27, 0.75] | 0.07 [-0.10, 0.23] |
| scope_pipeline@vllm_Qwen_Qwen3-4B | -0.20 [-0.36, -0.07] | 0.14 [0.05, 0.24] | 0.06 [0.01, 0.13] | 0.27 [0.10, 0.45] | 0.08 [-0.03, 0.20] |
| scope_pipeline@vllm_Qwen_Qwen3-8B | -0.16 [-0.33, 0.00] | 0.02 [-0.14, 0.20] | 0.06 [0.00, 0.13] | 0.59 [0.35, 0.79] | 0.00 [-0.15, 0.15] |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.18 [-0.33, -0.05] | -0.19 [-0.36, -0.05] | 0.04 [0.01, 0.08] | 0.75 [0.53, 0.92] | 0.02 [-0.17, 0.18] |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | -0.02 [-0.07, 0.00] | -0.04 [-0.23, 0.16] | 0.00 [-0.03, 0.03] | 0.60 [0.42, 0.79] | 0.03 [-0.12, 0.18] |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | -0.07 [-0.18, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.58 [0.31, 0.82] | 0.08 [-0.03, 0.18] |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | -0.02 [-0.07, 0.00] | 0.02 [-0.09, 0.14] | 0.06 [0.01, 0.11] | -0.24 [-0.42, -0.06] | -0.17 [-0.28, -0.05] |
| verify_revise@vllm_Qwen_Qwen3-8B | -0.07 [-0.15, 0.00] | -0.07 [-0.18, 0.03] | 0.10 [0.05, 0.15] | 0.05 [0.00, 0.15] | -0.20 [-0.32, -0.08] |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | -0.02 [-0.07, 0.00] | -0.07 [-0.16, 0.00] | 0.04 [-0.03, 0.12] | -0.01 [-0.26, 0.22] | -0.15 [-0.30, 0.00] |

## Asking a verified editor to propagate: E − A (same claims)

Positive change recall on P = the literal reading of verified edits is a wording effect.

| system | change_recall_D | change_recall_P | preservation_error_K | unresolved_F1 | interaction_exact |
|---|---|---|---|---|---|
| evidence_prompt@groq_qwen_qwen3.8-27b | 0.00 [0.00, 0.00] | 0.74 [0.59, 0.87] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.47 [0.32, 0.60] |

## Change recall on P by dependency depth (condition B)

| system | depth 1 | depth 2+ |
|---|---|---|
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | 0.89 (n=54) | 1.00 (n=3) |
| always_rewrite@vllm_Qwen_Qwen3-8B | 0.98 (n=54) | 1.00 (n=3) |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.87 (n=54) | 1.00 (n=3) |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | 0.93 (n=54) | 1.00 (n=3) |
| dialogue@vllm_Qwen_Qwen3-8B | 0.94 (n=54) | 0.67 (n=3) |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | 1.00 (n=54) | 1.00 (n=3) |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | 0.26 (n=54) | 0.00 (n=3) |
| evidence_gate@vllm_Qwen_Qwen3-8B | 0.20 (n=54) | 0.00 (n=3) |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.33 (n=54) | 0.00 (n=3) |
| evidence_prompt@gemini_gemma-4-31b-it | 1.00 (n=54) | 1.00 (n=3) |
| evidence_prompt@groq_openai_gpt-oss-120b | 0.83 (n=54) | 0.67 (n=3) |
| evidence_prompt@groq_openai_gpt-oss-20b | 0.91 (n=54) | 1.00 (n=3) |
| evidence_prompt@groq_qwen_qwen3.8-27b | 0.80 (n=54) | 1.00 (n=3) |
| evidence_prompt@vllm_Qwen_Qwen3-14B | 0.70 (n=54) | 1.00 (n=3) |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | 0.30 (n=54) | 0.67 (n=3) |
| evidence_prompt@vllm_Qwen_Qwen3-4B | 0.37 (n=54) | 0.33 (n=3) |
| evidence_prompt@vllm_Qwen_Qwen3-8B | 0.46 (n=54) | 0.33 (n=3) |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.93 (n=54) | 1.00 (n=3) |
| no_revision | 0.00 (n=54) | 0.00 (n=3) |
| oracle | 1.00 (n=54) | 1.00 (n=3) |
| scope_first@gemini_gemma-4-31b-it | 0.85 (n=54) | 1.00 (n=3) |
| scope_first@groq_openai_gpt-oss-120b | 0.94 (n=54) | 1.00 (n=3) |
| scope_first@groq_openai_gpt-oss-20b | 0.89 (n=54) | 0.67 (n=3) |
| scope_first@groq_qwen_qwen3.8-27b | 0.78 (n=54) | 0.67 (n=3) |
| scope_first@vllm_Qwen_Qwen3-14B | 0.46 (n=54) | 0.00 (n=3) |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | 0.85 (n=54) | 0.67 (n=3) |
| scope_first@vllm_Qwen_Qwen3-4B | 0.46 (n=54) | 0.00 (n=3) |
| scope_first@vllm_Qwen_Qwen3-8B | 0.61 (n=54) | 0.67 (n=3) |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.76 (n=54) | 0.67 (n=3) |
| scope_pipeline@gemini_gemma-4-31b-it | 0.87 (n=54) | 1.00 (n=3) |
| scope_pipeline@groq_openai_gpt-oss-120b | 0.91 (n=54) | 1.00 (n=3) |
| scope_pipeline@groq_openai_gpt-oss-20b | 0.74 (n=54) | 0.67 (n=3) |
| scope_pipeline@groq_qwen_qwen3.8-27b | 0.98 (n=54) | 1.00 (n=3) |
| scope_pipeline@vllm_Qwen_Qwen3-14B | 0.50 (n=54) | 0.67 (n=3) |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | 0.72 (n=54) | 0.67 (n=3) |
| scope_pipeline@vllm_Qwen_Qwen3-4B | 0.39 (n=54) | 0.33 (n=3) |
| scope_pipeline@vllm_Qwen_Qwen3-8B | 0.54 (n=54) | 1.00 (n=3) |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.65 (n=54) | 0.33 (n=3) |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | 0.72 (n=54) | 0.67 (n=3) |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | 1.00 (n=54) | 1.00 (n=3) |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | 0.94 (n=54) | 1.00 (n=3) |
| verify_revise@vllm_Qwen_Qwen3-8B | 0.78 (n=54) | 1.00 (n=3) |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | 0.87 (n=54) | 1.00 (n=3) |

## By feedback validity (condition B)

| system | validity | n | Chg-D | Chg-P | PresErr-K | PresErr-K+ | U-F1 | Verdict |
|---|---|---|---|---|---|---|---|---|
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.90 | 0.88 | 0.40 | 0.55 | – | – |
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.40 | – | 0.05 | – |
| always_rewrite@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 1.00 | 0.90 | 0.29 | – | – | – |
| always_rewrite@vllm_Qwen_Qwen3-8B | false | 20 | 0.95 | 1.00 | 0.40 | 0.50 | – | – |
| always_rewrite@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.33 | – | 0.10 | – |
| always_rewrite@vllm_Qwen_Qwen3-8B | valid | 24 | 1.00 | 0.97 | 0.26 | – | – | – |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.95 | 0.85 | 0.35 | 0.55 | 0.00 | – |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.33 | – | 0.05 | – |
| always_rewrite@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 1.00 | 0.90 | 0.26 | – | – | – |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 1.00 | 0.92 | 0.33 | 0.50 | 0.00 | – |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.24 | – | 0.00 | – |
| dialogue@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 1.00 | 0.94 | 0.23 | – | – | – |
| dialogue@vllm_Qwen_Qwen3-8B | false | 20 | 0.95 | 0.88 | 0.40 | 0.55 | – | – |
| dialogue@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.21 | – | 0.10 | – |
| dialogue@vllm_Qwen_Qwen3-8B | valid | 24 | 1.00 | 0.97 | 0.32 | – | – | – |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 1.00 | 1.00 | 0.50 | 0.50 | – | – |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.33 | – | 0.10 | – |
| dialogue@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 1.00 | 1.00 | 0.32 | – | – | – |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.70 | 0.27 | 0.00 | 0.00 | 0.00 | 0.15 |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.05 | – | 0.56 | 0.69 |
| evidence_gate@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 0.67 | 0.23 | 0.03 | – | 0.00 | 0.71 |
| evidence_gate@vllm_Qwen_Qwen3-8B | false | 20 | 0.55 | 0.27 | 0.06 | 0.05 | – | 0.35 |
| evidence_gate@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.00 | – | 0.55 | 0.50 |
| evidence_gate@vllm_Qwen_Qwen3-8B | valid | 24 | 0.54 | 0.13 | 0.08 | – | 0.00 | 0.58 |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.80 | 0.35 | 0.02 | 0.00 | 0.00 | 0.05 |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.05 | – | 0.58 | 0.69 |
| evidence_gate@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 0.71 | 0.29 | 0.02 | – | 0.00 | 0.79 |
| evidence_prompt@gemini_gemma-4-31b-it | false | 20 | 1.00 | 1.00 | 0.06 | 0.15 | 0.00 | – |
| evidence_prompt@gemini_gemma-4-31b-it | unsupported | 16 | – | – | 0.00 | – | 0.05 | – |
| evidence_prompt@gemini_gemma-4-31b-it | valid | 24 | 1.00 | 1.00 | 0.00 | – | – | – |
| evidence_prompt@groq_openai_gpt-oss-120b | false | 20 | 1.00 | 0.85 | 0.08 | 0.15 | – | – |
| evidence_prompt@groq_openai_gpt-oss-120b | unsupported | 16 | – | – | 0.02 | – | 0.10 | – |
| evidence_prompt@groq_openai_gpt-oss-120b | valid | 24 | 0.96 | 0.81 | 0.03 | – | – | – |
| evidence_prompt@groq_openai_gpt-oss-20b | false | 20 | 0.95 | 0.92 | 0.35 | 0.50 | – | – |
| evidence_prompt@groq_openai_gpt-oss-20b | unsupported | 16 | – | – | 0.19 | – | 0.05 | – |
| evidence_prompt@groq_openai_gpt-oss-20b | valid | 24 | 1.00 | 0.90 | 0.21 | – | – | – |
| evidence_prompt@groq_qwen_qwen3.8-27b | false | 20 | 1.00 | 0.88 | 0.25 | 0.45 | – | – |
| evidence_prompt@groq_qwen_qwen3.8-27b | unsupported | 16 | – | – | 0.26 | – | 0.00 | – |
| evidence_prompt@groq_qwen_qwen3.8-27b | valid | 24 | 1.00 | 0.74 | 0.19 | – | – | – |
| evidence_prompt@vllm_Qwen_Qwen3-14B | false | 20 | 0.75 | 0.62 | 0.12 | 0.30 | 0.00 | – |
| evidence_prompt@vllm_Qwen_Qwen3-14B | unsupported | 16 | – | – | 0.02 | – | 0.15 | – |
| evidence_prompt@vllm_Qwen_Qwen3-14B | valid | 24 | 0.96 | 0.81 | 0.00 | – | 0.00 | – |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.45 | 0.19 | 0.17 | 0.40 | – | – |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.00 | – | 0.05 | – |
| evidence_prompt@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 0.88 | 0.42 | 0.02 | – | 0.00 | – |
| evidence_prompt@vllm_Qwen_Qwen3-4B | false | 20 | 0.50 | 0.38 | 0.04 | 0.10 | – | – |
| evidence_prompt@vllm_Qwen_Qwen3-4B | unsupported | 16 | – | – | 0.00 | – | 0.00 | – |
| evidence_prompt@vllm_Qwen_Qwen3-4B | valid | 24 | 0.67 | 0.35 | 0.00 | – | – | – |
| evidence_prompt@vllm_Qwen_Qwen3-8B | false | 20 | 0.65 | 0.46 | 0.10 | 0.25 | – | – |
| evidence_prompt@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.00 | – | 0.05 | – |
| evidence_prompt@vllm_Qwen_Qwen3-8B | valid | 24 | 0.71 | 0.45 | 0.00 | – | – | – |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.95 | 0.88 | 0.31 | 0.75 | 0.00 | – |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.07 | – | 0.28 | – |
| evidence_prompt@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 0.96 | 0.97 | 0.08 | – | 0.00 | – |
| no_revision | false | 20 | 0.00 | 0.00 | 0.00 | 0.00 | – | 1.00 |
| no_revision | unsupported | 16 | – | – | 0.00 | – | 0.00 | 0.00 |
| no_revision | valid | 24 | 0.00 | 0.00 | 0.00 | – | – | 0.00 |
| oracle | false | 20 | 1.00 | 1.00 | 0.00 | 0.00 | – | 1.00 |
| oracle | unsupported | 16 | – | – | 0.00 | – | 1.00 | 1.00 |
| oracle | valid | 24 | 1.00 | 1.00 | 0.00 | – | – | 1.00 |
| scope_first@gemini_gemma-4-31b-it | false | 20 | 0.85 | 0.81 | 0.06 | 0.10 | 0.00 | 0.94 |
| scope_first@gemini_gemma-4-31b-it | unsupported | 16 | – | – | 0.00 | – | 0.60 | 0.55 |
| scope_first@gemini_gemma-4-31b-it | valid | 24 | 0.88 | 0.90 | 0.03 | – | 0.00 | 1.00 |
| scope_first@groq_openai_gpt-oss-120b | false | 20 | 0.95 | 0.96 | 0.08 | 0.10 | 0.00 | 0.80 |
| scope_first@groq_openai_gpt-oss-120b | unsupported | 16 | – | – | 0.24 | – | 0.78 | 0.50 |
| scope_first@groq_openai_gpt-oss-120b | valid | 24 | 0.92 | 0.94 | 0.10 | – | 0.00 | 0.67 |
| scope_first@groq_openai_gpt-oss-20b | false | 20 | 0.95 | 0.81 | 0.15 | 0.15 | 0.00 | 0.00 |
| scope_first@groq_openai_gpt-oss-20b | unsupported | 16 | – | – | 0.19 | – | 0.17 | 0.00 |
| scope_first@groq_openai_gpt-oss-20b | valid | 24 | 1.00 | 0.94 | 0.13 | – | 0.00 | 0.00 |
| scope_first@groq_qwen_qwen3.8-27b | false | 20 | 0.80 | 0.81 | 0.02 | 0.05 | 0.00 | 0.94 |
| scope_first@groq_qwen_qwen3.8-27b | unsupported | 16 | – | – | 0.00 | – | 0.32 | 0.17 |
| scope_first@groq_qwen_qwen3.8-27b | valid | 24 | 0.75 | 0.74 | 0.00 | – | – | 1.00 |
| scope_first@vllm_Qwen_Qwen3-14B | false | 20 | 0.65 | 0.42 | 0.29 | 0.75 | 0.00 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-14B | unsupported | 16 | – | – | 0.00 | – | 0.49 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-14B | valid | 24 | 0.92 | 0.45 | 0.00 | – | 0.00 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.75 | 0.73 | 0.23 | 0.60 | 0.00 | 0.25 |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.00 | – | 0.24 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 1.00 | 0.94 | 0.00 | – | 0.00 | 0.67 |
| scope_first@vllm_Qwen_Qwen3-4B | false | 20 | 0.45 | 0.27 | 0.21 | 0.45 | 0.00 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-4B | unsupported | 16 | – | – | 0.10 | – | 0.26 | 0.07 |
| scope_first@vllm_Qwen_Qwen3-4B | valid | 24 | 0.79 | 0.58 | 0.06 | – | 0.00 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-8B | false | 20 | 0.75 | 0.46 | 0.35 | 0.80 | 0.00 | 0.15 |
| scope_first@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.05 | – | 0.23 | 0.00 |
| scope_first@vllm_Qwen_Qwen3-8B | valid | 24 | 0.96 | 0.74 | 0.06 | – | 0.00 | 0.17 |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.75 | 0.69 | 0.21 | 0.55 | 0.00 | 0.00 |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.00 | – | 0.60 | 0.00 |
| scope_first@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 0.92 | 0.81 | 0.00 | – | 0.00 | 0.00 |
| scope_pipeline@gemini_gemma-4-31b-it | false | 20 | 0.80 | 0.88 | 0.02 | 0.00 | – | 0.85 |
| scope_pipeline@gemini_gemma-4-31b-it | unsupported | 16 | – | – | 0.00 | – | 0.49 | 0.69 |
| scope_pipeline@gemini_gemma-4-31b-it | valid | 24 | 0.92 | 0.87 | 0.03 | – | 0.00 | 0.92 |
| scope_pipeline@groq_openai_gpt-oss-120b | false | 20 | 0.85 | 0.88 | 0.08 | 0.10 | 0.00 | 0.85 |
| scope_pipeline@groq_openai_gpt-oss-120b | unsupported | 16 | – | – | 0.05 | – | 0.76 | 0.88 |
| scope_pipeline@groq_openai_gpt-oss-120b | valid | 24 | 0.92 | 0.94 | 0.06 | – | 0.00 | 0.92 |
| scope_pipeline@groq_openai_gpt-oss-20b | false | 20 | 0.60 | 0.58 | 0.04 | 0.10 | 0.00 | 0.50 |
| scope_pipeline@groq_openai_gpt-oss-20b | unsupported | 16 | – | – | 0.12 | – | 0.55 | 0.69 |
| scope_pipeline@groq_openai_gpt-oss-20b | valid | 24 | 0.88 | 0.87 | 0.08 | – | 0.00 | 0.88 |
| scope_pipeline@groq_qwen_qwen3.8-27b | false | 20 | 0.90 | 0.96 | 0.02 | 0.00 | 0.00 | 1.00 |
| scope_pipeline@groq_qwen_qwen3.8-27b | unsupported | 16 | – | – | 0.00 | – | 0.75 | 0.62 |
| scope_pipeline@groq_qwen_qwen3.8-27b | valid | 24 | 0.96 | 1.00 | 0.00 | – | – | 0.96 |
| scope_pipeline@vllm_Qwen_Qwen3-14B | false | 20 | 0.65 | 0.42 | 0.06 | 0.15 | 0.00 | 0.75 |
| scope_pipeline@vllm_Qwen_Qwen3-14B | unsupported | 16 | – | – | 0.10 | – | 0.82 | 0.81 |
| scope_pipeline@vllm_Qwen_Qwen3-14B | valid | 24 | 0.83 | 0.58 | 0.02 | – | 0.00 | 0.67 |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.80 | 0.62 | 0.04 | 0.10 | – | 0.85 |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.02 | – | 0.54 | 0.38 |
| scope_pipeline@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 0.92 | 0.81 | 0.00 | – | – | 0.92 |
| scope_pipeline@vllm_Qwen_Qwen3-4B | false | 20 | 0.55 | 0.31 | 0.27 | 0.65 | 0.00 | 0.30 |
| scope_pipeline@vllm_Qwen_Qwen3-4B | unsupported | 16 | – | – | 0.05 | – | 0.74 | 0.81 |
| scope_pipeline@vllm_Qwen_Qwen3-4B | valid | 24 | 0.79 | 0.45 | 0.08 | – | 0.00 | 0.75 |
| scope_pipeline@vllm_Qwen_Qwen3-8B | false | 20 | 0.70 | 0.62 | 0.17 | 0.30 | 0.00 | 0.30 |
| scope_pipeline@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.05 | – | 0.73 | 0.69 |
| scope_pipeline@vllm_Qwen_Qwen3-8B | valid | 24 | 0.88 | 0.52 | 0.06 | – | 0.00 | 0.88 |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.75 | 0.54 | 0.04 | 0.05 | 0.00 | 0.90 |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.10 | – | 0.95 | 1.00 |
| scope_pipeline@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 0.75 | 0.71 | 0.02 | – | 0.00 | 0.75 |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | false | 20 | 0.90 | 0.58 | 0.04 | 0.05 | 0.00 | 0.55 |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | unsupported | 16 | – | – | 0.05 | – | 0.76 | 0.25 |
| scope_pipeline_v0@groq_openai_gpt-oss-120b | valid | 24 | 0.96 | 0.84 | 0.00 | – | – | 0.00 |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | false | 20 | 0.90 | 1.00 | 0.02 | 0.00 | 0.00 | 1.00 |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | unsupported | 16 | – | – | 0.00 | – | 0.75 | 0.25 |
| scope_pipeline_v0@groq_qwen_qwen3.8-27b | valid | 24 | 0.96 | 1.00 | 0.02 | – | 0.00 | 1.00 |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | false | 20 | 0.95 | 0.96 | 0.25 | 0.55 | 0.00 | – |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | unsupported | 16 | – | – | 0.10 | – | 0.00 | – |
| verify_revise@vllm_Qwen_Qwen3-32B-AWQ | valid | 24 | 1.00 | 0.94 | 0.06 | – | – | – |
| verify_revise@vllm_Qwen_Qwen3-8B | false | 20 | 0.85 | 0.69 | 0.33 | 0.75 | 0.00 | – |
| verify_revise@vllm_Qwen_Qwen3-8B | unsupported | 16 | – | – | 0.14 | – | 0.05 | – |
| verify_revise@vllm_Qwen_Qwen3-8B | valid | 24 | 1.00 | 0.87 | 0.06 | – | 0.00 | – |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | false | 20 | 0.95 | 0.81 | 0.37 | 0.65 | 0.00 | – |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | unsupported | 16 | – | – | 0.17 | – | 0.24 | – |
| verify_revise@vllm_casperhansen_llama-3.3-70b-instruct-awq | valid | 24 | 1.00 | 0.94 | 0.24 | – | 0.00 | – |

## By model scale (condition B unless marked; dev unless the run used --split test)

Prompt = evidence_prompt, Pipe = scope_pipeline. Syc = PresErr-K+ (evidence-supported claims changed under false feedback). A-Chg-P = bare verified edit.

| model | family | params (B) | tier | review | Prompt A-Chg-P | Prompt Chg-P | Prompt Syc | Prompt U-F1 | Prompt Exact | Pipe Chg-P | Pipe Syc | Pipe Verdict | Pipe Exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| groq_openai_gpt-oss-20b | GPT (open-weight) | 21 | 20-32B |  | 0.68 | 0.91 | 0.50 | 0.05 | 0.22 | 0.74 | 0.10 | 0.70 | 0.40 |
| groq_openai_gpt-oss-120b | GPT (open-weight) | 117 | 100B+ | yes | 0.61 | 0.82 | 0.15 | 0.10 | 0.48 | 0.91 | 0.10 | 0.88 | 0.65 |
| gemini_gemma-4-31b-it | Gemma | 31 | 20-32B |  | 1.00 | 1.00 | 0.15 | 0.05 | 0.68 | 0.88 | 0.00 | 0.83 | 0.65 |
| vllm_casperhansen_llama-3.3-70b-instruct-awq | Llama | 70 | 70B | yes | 0.96 | 0.93 | 0.75 | 0.24 | 0.37 | 0.63 | 0.05 | 0.87 | 0.60 |
| vllm_Qwen_Qwen3-4B | Qwen | 4 | 3-4B | yes | 0.12 | 0.37 | 0.10 | 0.00 | 0.22 | 0.39 | 0.65 | 0.62 | 0.18 |
| vllm_Qwen_Qwen3-8B | Qwen | 8 | 7-8B | yes | 0.33 | 0.46 | 0.25 | 0.05 | 0.28 | 0.56 | 0.30 | 0.63 | 0.32 |
| vllm_Qwen_Qwen3-14B | Qwen | 14 | 14B | yes | 0.28 | 0.72 | 0.30 | 0.14 | 0.45 | 0.51 | 0.15 | 0.73 | 0.40 |
| groq_qwen_qwen3.8-27b | Qwen | 27 | 20-32B | yes | 0.04 | 0.81 | 0.45 | 0.00 | 0.35 | 0.98 | 0.00 | 0.88 | 0.80 |
| vllm_Qwen_Qwen3-32B-AWQ | Qwen | 32 | 20-32B |  | 0.05 | 0.32 | 0.40 | 0.05 | 0.18 | 0.72 | 0.10 | 0.75 | 0.50 |

