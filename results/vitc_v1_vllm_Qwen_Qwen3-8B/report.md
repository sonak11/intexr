# IntExR-Scope pilot results

Data: `external/vitaminc_intexr_v1.json` — {"n_examples": 200, "n_claims": 800, "domains": {"wikipedia": 200}, "labels": {"K": 380, "U": 182, "D": 238}, "label_triggers": {"K-supported": 380, "U-evidence": 182, "D-evidence": 238}, "feedback_validity": {"valid": 102, "false": 98}, "P_depth": {}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-8B | 0.92 [0.86,0.96] | – | 0.08 [0.04,0.14] | 0.22 [0.15,0.30] | 0.22 [0.15,0.30] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.64 [0.60,0.69] | 0.18 [0.11,0.26] |
| verify_revise@vllm:Qwen/Qwen3-8B | 0.81 [0.73,0.88] | – | 0.19 [0.12,0.27] | 0.24 [0.18,0.31] | 0.24 [0.18,0.31] | 0.18 [0.08,0.30] | – | – | – | – | – | 0.62 [0.57,0.67] | 0.15 [0.08,0.23] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.87 [0.81,0.93] | – | 0.12 [0.06,0.18] | 0.13 [0.08,0.18] | 0.13 [0.08,0.18] | 0.16 [0.07,0.26] | 0.79 [0.74,0.84] | 0.00 [0.00,0.00] | 0.15 [0.11,0.20] | – | – | 0.69 [0.66,0.73] | 0.21 [0.13,0.29] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.92 | nan | 0.22 | 0.00 | 0.64 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.91 | nan | 0.22 | 0.00 | 0.65 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.92 | nan | 0.22 | 0.00 | 0.64 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.81 | nan | 0.24 | 0.18 | 0.62 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.80 | nan | 0.24 | 0.19 | 0.63 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.81 | nan | 0.24 | 0.17 | 0.62 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.87 | nan | 0.13 | 0.16 | 0.69 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.87 | nan | 0.13 | 0.17 | 0.70 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.88 | nan | 0.13 | 0.15 | 0.69 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 0.85 | nan | 0.09 | 0.26 | 0.72 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | – | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 0.49 [0.48,0.50] | – | – | 0.47 [0.44,0.51] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | – | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | – | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-8B | 0.56 [0.49,0.63] | – | 0.44 [0.37,0.51] | 0.27 [0.22,0.31] | 0.27 [0.22,0.31] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.52 [0.48,0.56] | 0.09 [0.05,0.13] |
| verify_revise@vllm:Qwen/Qwen3-8B | 0.89 [0.84,0.93] | – | 0.11 [0.06,0.16] | 0.38 [0.32,0.44] | 0.38 [0.32,0.44] | 0.07 [0.02,0.14] | – | – | – | – | – | 0.57 [0.53,0.61] | 0.13 [0.08,0.18] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.65 [0.57,0.73] | – | 0.33 [0.25,0.41] | 0.16 [0.13,0.20] | 0.16 [0.13,0.20] | 0.16 [0.07,0.25] | 0.61 [0.55,0.67] | 0.00 [0.00,0.00] | 0.58 [0.53,0.64] | – | – | 0.61 [0.57,0.65] | 0.15 [0.09,0.21] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| no_revision | domain=wikipedia (n=200) | 0.00 | nan | 0.00 | 0.00 | 0.47 |
| no_revision | feedback_validity=false (n=98) | 0.00 | nan | 0.00 | 0.00 | 0.48 |
| no_revision | feedback_validity=valid (n=102) | 0.00 | nan | 0.00 | 0.00 | 0.47 |
| oracle | domain=wikipedia (n=200) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=false (n=98) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=valid (n=102) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.56 | nan | 0.27 | 0.00 | 0.52 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.31 | nan | 0.36 | 0.00 | 0.40 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.80 | nan | 0.17 | 0.00 | 0.62 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.89 | nan | 0.38 | 0.07 | 0.57 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.85 | nan | 0.51 | 0.11 | 0.50 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.92 | nan | 0.25 | 0.04 | 0.63 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=wikipedia (n=200) | 0.65 | nan | 0.16 | 0.16 | 0.61 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=98) | 0.52 | nan | 0.27 | 0.20 | 0.53 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=102) | 0.77 | nan | 0.06 | 0.11 | 0.68 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 0.59 | nan | 0.11 | 0.20 | 0.62 |

