# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-14B | 1.00 [1.00,1.00] | 0.28 [0.13,0.44] | 0.41 [0.31,0.49] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | – | – | 0.55 [0.48,0.65] | – | 0.73 [0.69,0.77] | 0.17 [0.07,0.28] |
| scope_first@vllm:Qwen/Qwen3-14B | 1.00 [1.00,1.00] | 0.21 [0.09,0.35] | 0.28 [0.18,0.39] | 0.15 [0.00,0.35] | 0.02 [0.00,0.04] | 0.00 [0.00,0.00] | 0.98 [0.93,1.00] | 0.29 [0.11,0.47] | 0.03 [0.00,0.08] | 0.54 [0.46,0.64] | – | 0.71 [0.67,0.75] | 0.12 [0.03,0.22] |
| scope_pipeline@vllm:Qwen/Qwen3-14B | 0.95 [0.86,1.00] | 0.68 [0.48,0.88] | 0.13 [0.05,0.24] | 0.00 [0.00,0.00] | 0.06 [0.02,0.10] | 0.38 [0.13,0.61] | 0.89 [0.80,0.97] | 0.69 [0.51,0.82] | 0.05 [0.00,0.10] | 0.70 [0.55,0.85] | – | 0.81 [0.76,0.87] | 0.43 [0.27,0.60] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 1.00 | 0.28 | 0.00 | 0.00 | 0.73 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 1.00 | 0.38 | 0.00 | nan | 0.84 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 1.00 | 0.19 | 0.00 | nan | 0.79 |
| scope_first@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 1.00 | 0.21 | 0.02 | 0.00 | 0.71 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 1.00 | 0.27 | 0.06 | 0.00 | 0.78 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 1.00 | 0.16 | 0.00 | 0.00 | 0.78 |
| scope_first@vllm:Qwen/Qwen3-14B | judged-from-text | 1.00 | 0.25 | 0.01 | 0.00 | 0.72 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 0.95 | 0.68 | 0.06 | 0.38 | 0.81 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 0.95 | 0.69 | 0.02 | 0.00 | 0.90 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.44 | 0.65 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 0.96 | 0.68 | 0.10 | 0.00 | 0.85 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | judged-from-text | 0.91 | 0.68 | 0.06 | 0.39 | 0.81 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-14B | 0.86 [0.74,0.96] | 0.72 [0.61,0.83] | 0.21 [0.11,0.32] | 0.30 [0.10,0.50] | 0.04 [0.02,0.07] | 0.14 [0.00,0.32] | – | – | – | 0.69 [0.54,0.83] | – | 0.79 [0.74,0.83] | 0.45 [0.33,0.57] |
| scope_first@vllm:Qwen/Qwen3-14B | 0.80 [0.68,0.90] | 0.44 [0.33,0.56] | 0.21 [0.14,0.28] | 0.75 [0.55,0.95] | 0.10 [0.07,0.12] | 0.35 [0.21,0.47] | 0.64 [0.57,0.72] | 0.44 [0.30,0.57] | 0.00 [0.00,0.00] | 0.47 [0.35,0.59] | – | 0.72 [0.68,0.77] | 0.15 [0.07,0.25] |
| scope_pipeline@vllm:Qwen/Qwen3-14B | 0.75 [0.57,0.90] | 0.51 [0.38,0.64] | 0.33 [0.21,0.47] | 0.15 [0.00,0.30] | 0.05 [0.02,0.09] | 0.75 [0.62,0.84] | 0.69 [0.59,0.79] | 0.43 [0.25,0.59] | 0.73 [0.63,0.83] | 0.29 [0.21,0.37] | – | 0.81 [0.75,0.86] | 0.40 [0.27,0.53] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| no_revision | domain=clinical_assessment (n=60) | 0.00 | 0.00 | 0.00 | 0.00 | 0.53 |
| no_revision | feedback_validity=false (n=20) | 0.00 | 0.00 | 0.00 | nan | 0.53 |
| no_revision | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| no_revision | feedback_validity=valid (n=24) | 0.00 | 0.00 | 0.00 | nan | 0.53 |
| oracle | domain=clinical_assessment (n=60) | 1.00 | 1.00 | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| oracle | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 1.00 | 1.00 |
| oracle | feedback_validity=valid (n=24) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 0.86 | 0.72 | 0.04 | 0.14 | 0.79 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 0.75 | 0.62 | 0.12 | 0.00 | 0.79 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.15 | 0.56 |
| evidence_prompt@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 0.96 | 0.81 | 0.00 | 0.00 | 0.94 |
| scope_first@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 0.80 | 0.44 | 0.10 | 0.35 | 0.72 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 0.65 | 0.42 | 0.29 | 0.00 | 0.62 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.49 | 0.68 |
| scope_first@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 0.92 | 0.45 | 0.00 | 0.00 | 0.84 |
| scope_first@vllm:Qwen/Qwen3-14B | judged-from-text | 0.82 | 0.47 | 0.07 | 0.10 | 0.71 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | domain=clinical_assessment (n=60) | 0.75 | 0.51 | 0.05 | 0.75 | 0.81 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=false (n=20) | 0.65 | 0.42 | 0.06 | 0.00 | 0.74 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.82 | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | feedback_validity=valid (n=24) | 0.83 | 0.58 | 0.02 | 0.00 | 0.85 |
| scope_pipeline@vllm:Qwen/Qwen3-14B | judged-from-text | 0.75 | 0.51 | 0.04 | 0.74 | 0.81 |

