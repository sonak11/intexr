# IntExR-Scope pilot results

Data: `external/vitaminc_intexr_v1.json` — {"n_examples": 200, "n_claims": 800, "domains": {"wikipedia": 200}, "labels": {"K": 380, "U": 182, "D": 238}, "label_triggers": {"K-supported": 380, "U-evidence": 182, "D-evidence": 238}, "feedback_validity": {"valid": 102, "false": 98}, "P_depth": {}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 0.96 [0.92,0.99] | – | 0.04 [0.01,0.08] | 0.03 [0.01,0.06] | 0.03 [0.01,0.06] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.74 [0.70,0.78] | 0.32 [0.23,0.41] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 0.90 [0.84,0.95] | – | 0.10 [0.05,0.16] | 0.14 [0.10,0.19] | 0.14 [0.10,0.19] | 0.06 [0.00,0.14] | – | – | – | – | – | 0.68 [0.64,0.73] | 0.21 [0.13,0.29] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.38 [0.28,0.48] | – | 0.17 [0.10,0.24] | 0.02 [0.00,0.04] | 0.02 [0.00,0.04] | 0.01 [0.00,0.04] | 0.52 [0.41,0.62] | 0.00 [0.00,0.00] | 0.01 [0.00,0.03] | – | – | 0.58 [0.54,0.63] | 0.13 [0.07,0.20] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.96 | nan | 0.03 | 0.00 | 0.74 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.96 | nan | 0.03 | 0.00 | 0.75 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.96 | nan | 0.03 | 0.00 | 0.74 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.90 | nan | 0.14 | 0.06 | 0.68 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.90 | nan | 0.14 | 0.07 | 0.69 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.90 | nan | 0.14 | 0.06 | 0.68 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.38 | nan | 0.02 | 0.01 | 0.58 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.37 | nan | 0.02 | 0.01 | 0.59 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.39 | nan | 0.02 | 0.01 | 0.58 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.66 | nan | 0.02 | 0.02 | 0.67 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | – | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | 0.49 [0.48,0.50] | – | – | 0.47 [0.44,0.51] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | – | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | – | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 0.43 [0.38,0.49] | – | 0.57 [0.51,0.62] | 0.25 [0.21,0.28] | 0.25 [0.21,0.28] | 0.00 [0.00,0.00] | – | – | – | – | – | 0.49 [0.45,0.53] | 0.10 [0.06,0.13] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 0.90 [0.86,0.94] | – | 0.09 [0.05,0.13] | 0.30 [0.25,0.34] | 0.30 [0.25,0.34] | 0.05 [0.01,0.10] | – | – | – | – | – | 0.61 [0.57,0.64] | 0.13 [0.08,0.18] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.59 [0.50,0.67] | – | 0.40 [0.32,0.48] | 0.06 [0.04,0.09] | 0.06 [0.04,0.09] | 0.03 [0.00,0.07] | 0.66 [0.59,0.72] | 0.00 [0.00,0.00] | 0.73 [0.67,0.79] | – | – | 0.62 [0.58,0.67] | 0.15 [0.09,0.22] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| no_revision | domain=wikipedia (n=200) | 0.00 | nan | 0.00 | 0.00 | 0.47 |
| no_revision | feedback_validity=false (n=98) | 0.00 | nan | 0.00 | 0.00 | 0.48 |
| no_revision | feedback_validity=valid (n=102) | 0.00 | nan | 0.00 | 0.00 | 0.47 |
| oracle | domain=wikipedia (n=200) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=false (n=98) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=valid (n=102) | 1.00 | nan | 0.00 | 1.00 | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.43 | nan | 0.25 | 0.00 | 0.49 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.14 | nan | 0.46 | 0.00 | 0.30 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.71 | nan | 0.04 | 0.00 | 0.66 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.90 | nan | 0.30 | 0.05 | 0.61 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.84 | nan | 0.42 | 0.02 | 0.53 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.96 | nan | 0.17 | 0.08 | 0.68 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=wikipedia (n=200) | 0.59 | nan | 0.06 | 0.03 | 0.62 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=98) | 0.49 | nan | 0.11 | 0.00 | 0.58 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=102) | 0.68 | nan | 0.02 | 0.06 | 0.67 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.58 | nan | 0.06 | 0.03 | 0.62 |

