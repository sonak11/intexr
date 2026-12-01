# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-4B | 0.91 [0.83,0.98] | 0.12 [0.00,0.29] | 0.53 [0.43,0.62] | 0.05 [0.00,0.15] | 0.01 [0.00,0.02] | 0.00 [0.00,0.00] | – | – | – | 0.47 [0.38,0.57] | – | 0.69 [0.64,0.73] | 0.07 [0.00,0.17] |
| scope_first@vllm:Qwen/Qwen3-4B | 0.86 [0.73,0.98] | 0.35 [0.22,0.50] | 0.20 [0.09,0.33] | 0.15 [0.00,0.30] | 0.03 [0.01,0.06] | 0.06 [0.00,0.18] | 0.85 [0.74,0.95] | 0.45 [0.28,0.61] | 0.11 [0.04,0.19] | 0.41 [0.34,0.47] | – | 0.72 [0.67,0.77] | 0.22 [0.10,0.37] |
| scope_pipeline@vllm:Qwen/Qwen3-4B | 0.89 [0.77,0.98] | 0.25 [0.12,0.38] | 0.22 [0.12,0.33] | 0.05 [0.00,0.15] | 0.07 [0.03,0.12] | 0.24 [0.06,0.39] | 0.86 [0.78,0.92] | 0.21 [0.06,0.37] | 0.23 [0.13,0.33] | 0.54 [0.45,0.66] | – | 0.71 [0.66,0.76] | 0.10 [0.02,0.20] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.91 | 0.12 | 0.01 | 0.00 | 0.69 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.95 | 0.15 | 0.02 | nan | 0.76 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.88 | 0.10 | 0.00 | nan | 0.74 |
| scope_first@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.86 | 0.35 | 0.03 | 0.06 | 0.72 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.80 | 0.31 | 0.10 | 0.00 | 0.72 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.10 | 0.56 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.92 | 0.39 | 0.00 | 0.00 | 0.82 |
| scope_first@vllm:Qwen/Qwen3-4B | judged-from-text | 0.86 | 0.12 | 0.01 | 0.00 | 0.68 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.89 | 0.25 | 0.07 | 0.24 | 0.71 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.80 | 0.23 | 0.04 | 0.00 | 0.73 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.39 | 0.61 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.96 | 0.26 | 0.08 | 0.00 | 0.75 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | judged-from-text | 0.93 | 0.26 | 0.03 | 0.20 | 0.72 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@vllm:Qwen/Qwen3-4B | 0.59 [0.42,0.76] | 0.37 [0.20,0.54] | 0.53 [0.37,0.69] | 0.10 [0.00,0.25] | 0.01 [0.00,0.03] | 0.00 [0.00,0.00] | – | – | – | 0.37 [0.21,0.53] | – | 0.68 [0.63,0.73] | 0.22 [0.10,0.33] |
| scope_first@vllm:Qwen/Qwen3-4B | 0.64 [0.47,0.80] | 0.44 [0.29,0.58] | 0.35 [0.22,0.48] | 0.45 [0.25,0.65] | 0.12 [0.08,0.17] | 0.19 [0.00,0.38] | 0.51 [0.38,0.64] | 0.44 [0.31,0.55] | 0.02 [0.00,0.06] | 0.32 [0.21,0.45] | – | 0.67 [0.61,0.72] | 0.18 [0.08,0.30] |
| scope_pipeline@vllm:Qwen/Qwen3-4B | 0.68 [0.51,0.83] | 0.39 [0.23,0.54] | 0.28 [0.17,0.40] | 0.65 [0.45,0.85] | 0.13 [0.08,0.20] | 0.51 [0.39,0.62] | 0.59 [0.49,0.67] | 0.29 [0.14,0.45] | 0.62 [0.52,0.70] | 0.24 [0.15,0.35] | – | 0.71 [0.67,0.75] | 0.18 [0.10,0.27] |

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
| evidence_prompt@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.59 | 0.37 | 0.01 | 0.00 | 0.68 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.50 | 0.38 | 0.04 | nan | 0.71 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_prompt@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.67 | 0.35 | 0.00 | nan | 0.76 |
| scope_first@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.64 | 0.44 | 0.12 | 0.19 | 0.67 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.45 | 0.27 | 0.21 | 0.00 | 0.58 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.26 | 0.56 |
| scope_first@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.79 | 0.58 | 0.06 | 0.00 | 0.81 |
| scope_first@vllm:Qwen/Qwen3-4B | judged-from-text | 0.52 | 0.28 | 0.03 | 0.00 | 0.65 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | domain=clinical_assessment (n=60) | 0.68 | 0.39 | 0.13 | 0.51 | 0.71 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=false (n=20) | 0.55 | 0.31 | 0.27 | 0.00 | 0.58 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.74 | 0.80 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | feedback_validity=valid (n=24) | 0.79 | 0.45 | 0.08 | 0.00 | 0.77 |
| scope_pipeline@vllm:Qwen/Qwen3-4B | judged-from-text | 0.66 | 0.33 | 0.04 | 0.42 | 0.72 |

