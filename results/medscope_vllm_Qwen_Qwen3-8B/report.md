# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dialogue@vllm:Qwen/Qwen3-8B | 1.00 [1.00,1.00] | 0.95 [0.86,1.00] | 0.03 [0.00,0.08] | 0.40 [0.20,0.65] | 0.34 [0.23,0.48] | 0.05 [0.00,0.17] | – | – | – | 0.86 [0.78,0.93] | – | 0.69 [0.60,0.76] | 0.23 [0.12,0.37] |
| always_rewrite@vllm:Qwen/Qwen3-8B | 1.00 [1.00,1.00] | 0.89 [0.80,0.97] | 0.05 [0.01,0.10] | 0.15 [0.00,0.35] | 0.33 [0.26,0.41] | 0.10 [0.00,0.22] | – | – | – | 0.88 [0.81,0.95] | – | 0.69 [0.63,0.74] | 0.22 [0.10,0.33] |
| evidence_prompt@vllm:Qwen/Qwen3-8B | 1.00 [1.00,1.00] | 0.33 [0.15,0.53] | 0.38 [0.27,0.48] | 0.05 [0.00,0.15] | 0.02 [0.00,0.05] | 0.00 [0.00,0.00] | – | – | – | 0.62 [0.52,0.73] | – | 0.73 [0.69,0.78] | 0.17 [0.07,0.28] |
| evidence_gate@vllm:Qwen/Qwen3-8B | 0.93 [0.86,1.00] | 0.42 [0.25,0.60] | 0.36 [0.25,0.45] | 0.30 [0.10,0.50] | 0.34 [0.28,0.41] | 0.00 [0.00,0.00] | 0.49 [0.43,0.56] | 0.00 [0.00,0.00] | 0.42 [0.35,0.48] | 0.20 [0.11,0.30] | – | 0.57 [0.53,0.61] | 0.02 [0.00,0.05] |
| verify_revise@vllm:Qwen/Qwen3-8B | 1.00 [1.00,1.00] | 0.86 [0.71,0.97] | 0.08 [0.02,0.17] | 0.00 [0.00,0.00] | 0.08 [0.03,0.12] | 0.00 [0.00,0.00] | – | – | – | 0.86 [0.76,0.94] | – | 0.81 [0.75,0.86] | 0.57 [0.42,0.72] |
| scope_first@vllm:Qwen/Qwen3-8B | 1.00 [1.00,1.00] | 0.47 [0.35,0.60] | 0.23 [0.15,0.31] | 0.00 [0.00,0.00] | 0.01 [0.00,0.04] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.64 [0.51,0.75] | 0.37 [0.33,0.42] | 0.69 [0.58,0.80] | – | 0.77 [0.73,0.81] | 0.23 [0.10,0.38] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.95 [0.88,1.00] | 0.54 [0.34,0.74] | 0.21 [0.10,0.32] | 0.00 [0.00,0.00] | 0.04 [0.01,0.08] | 0.08 [0.00,0.26] | 0.88 [0.80,0.96] | 0.57 [0.37,0.73] | 0.07 [0.02,0.13] | 0.62 [0.52,0.74] | – | 0.77 [0.72,0.81] | 0.32 [0.18,0.47] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| dialogue@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 1.00 | 0.95 | 0.34 | 0.05 | 0.69 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 1.00 | 0.92 | 0.44 | nan | 0.74 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.24 | 0.05 | 0.42 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.32 | nan | 0.82 |
| always_rewrite@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 1.00 | 0.89 | 0.33 | 0.10 | 0.69 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 1.00 | 0.92 | 0.31 | nan | 0.82 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.43 | 0.10 | 0.33 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.87 | 0.27 | 0.00 | 0.82 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 1.00 | 0.33 | 0.02 | 0.00 | 0.73 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 1.00 | 0.38 | 0.04 | nan | 0.82 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.29 | 0.02 | nan | 0.80 |
| evidence_gate@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.93 | 0.42 | 0.34 | 0.00 | 0.57 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.90 | 0.54 | 0.56 | nan | 0.56 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 0.96 | 0.32 | 0.39 | nan | 0.61 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 1.00 | 0.86 | 0.08 | 0.00 | 0.81 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 1.00 | 0.88 | 0.04 | nan | 0.95 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.21 | 0.00 | 0.42 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.84 | 0.02 | nan | 0.95 |
| scope_first@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 1.00 | 0.47 | 0.01 | 0.00 | 0.77 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 1.00 | 0.50 | 0.02 | 0.00 | 0.86 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.45 | 0.02 | 0.00 | 0.85 |
| scope_first@vllm:Qwen/Qwen3-8B | judged-from-text | 1.00 | 0.44 | 0.00 | 0.00 | 0.77 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.95 | 0.54 | 0.04 | 0.08 | 0.77 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.90 | 0.58 | 0.04 | 0.00 | 0.85 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.10 | 0.54 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.52 | 0.05 | 0.00 | 0.85 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 1.00 | 0.37 | 0.03 | 0.04 | 0.74 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| dialogue@vllm:Qwen/Qwen3-8B | 0.98 [0.93,1.00] | 0.93 [0.84,1.00] | 0.05 [0.01,0.10] | 0.55 [0.35,0.75] | 0.32 [0.22,0.44] | 0.10 [0.00,0.23] | – | – | – | 0.79 [0.67,0.90] | – | 0.69 [0.62,0.76] | 0.28 [0.15,0.43] |
| always_rewrite@vllm:Qwen/Qwen3-8B | 0.98 [0.93,1.00] | 0.98 [0.94,1.00] | 0.02 [0.00,0.05] | 0.50 [0.25,0.70] | 0.33 [0.23,0.44] | 0.10 [0.00,0.23] | – | – | – | 0.84 [0.75,0.93] | – | 0.70 [0.63,0.77] | 0.30 [0.17,0.45] |
| evidence_prompt@vllm:Qwen/Qwen3-8B | 0.68 [0.51,0.84] | 0.46 [0.30,0.64] | 0.45 [0.29,0.59] | 0.25 [0.05,0.45] | 0.03 [0.01,0.06] | 0.05 [0.00,0.15] | – | – | – | 0.53 [0.37,0.71] | – | 0.71 [0.65,0.76] | 0.28 [0.18,0.40] |
| evidence_gate@vllm:Qwen/Qwen3-8B | 0.55 [0.34,0.76] | 0.19 [0.07,0.34] | 0.59 [0.46,0.72] | 0.05 [0.00,0.15] | 0.05 [0.01,0.10] | 0.48 [0.29,0.64] | 0.55 [0.39,0.67] | 0.00 [0.00,0.00] | 0.48 [0.40,0.57] | 0.11 [0.04,0.19] | – | 0.67 [0.62,0.73] | 0.12 [0.03,0.23] |
| verify_revise@vllm:Qwen/Qwen3-8B | 0.93 [0.85,1.00] | 0.79 [0.63,0.91] | 0.14 [0.06,0.26] | 0.75 [0.55,0.95] | 0.17 [0.12,0.24] | 0.05 [0.00,0.15] | – | – | – | 0.68 [0.56,0.79] | – | 0.73 [0.67,0.80] | 0.37 [0.23,0.48] |
| scope_first@vllm:Qwen/Qwen3-8B | 0.86 [0.77,0.95] | 0.61 [0.45,0.77] | 0.23 [0.14,0.33] | 0.80 [0.60,0.95] | 0.15 [0.10,0.21] | 0.18 [0.05,0.29] | 0.69 [0.61,0.78] | 0.62 [0.49,0.73] | 0.12 [0.05,0.18] | 0.57 [0.45,0.72] | – | 0.71 [0.66,0.77] | 0.25 [0.13,0.38] |
| scope_pipeline@vllm:Qwen/Qwen3-8B | 0.80 [0.65,0.93] | 0.56 [0.41,0.70] | 0.30 [0.19,0.42] | 0.30 [0.10,0.50] | 0.10 [0.03,0.17] | 0.68 [0.50,0.82] | 0.67 [0.54,0.79] | 0.46 [0.33,0.57] | 0.63 [0.55,0.72] | 0.36 [0.27,0.46] | – | 0.78 [0.72,0.84] | 0.32 [0.20,0.43] |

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
| dialogue@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.98 | 0.93 | 0.32 | 0.10 | 0.69 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.95 | 0.88 | 0.40 | nan | 0.74 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.21 | 0.10 | 0.44 |
| dialogue@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.32 | nan | 0.82 |
| always_rewrite@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.98 | 0.98 | 0.33 | 0.10 | 0.70 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.95 | 1.00 | 0.40 | nan | 0.78 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.33 | 0.10 | 0.38 |
| always_rewrite@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.26 | nan | 0.85 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.68 | 0.46 | 0.03 | 0.05 | 0.71 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.65 | 0.46 | 0.10 | nan | 0.73 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.05 | 0.54 |
| evidence_prompt@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 0.71 | 0.45 | 0.00 | nan | 0.79 |
| evidence_gate@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.55 | 0.19 | 0.05 | 0.48 | 0.67 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.55 | 0.27 | 0.06 | nan | 0.68 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.55 | 0.71 |
| evidence_gate@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 0.54 | 0.13 | 0.08 | 0.00 | 0.63 |
| verify_revise@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.93 | 0.79 | 0.17 | 0.05 | 0.73 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.85 | 0.69 | 0.33 | 0.00 | 0.71 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.14 | 0.05 | 0.47 |
| verify_revise@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 1.00 | 0.87 | 0.06 | 0.00 | 0.93 |
| scope_first@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.86 | 0.61 | 0.15 | 0.18 | 0.71 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.75 | 0.46 | 0.35 | 0.00 | 0.62 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.23 | 0.57 |
| scope_first@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 0.96 | 0.74 | 0.06 | 0.00 | 0.89 |
| scope_first@vllm:Qwen/Qwen3-8B | judged-from-text | 0.80 | 0.51 | 0.06 | 0.05 | 0.72 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | domain=clinical_assessment (n=60) | 0.80 | 0.56 | 0.10 | 0.68 | 0.78 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=false (n=20) | 0.70 | 0.62 | 0.17 | 0.00 | 0.74 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.73 | 0.78 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | feedback_validity=valid (n=24) | 0.88 | 0.52 | 0.06 | 0.00 | 0.81 |
| scope_pipeline@vllm:Qwen/Qwen3-8B | judged-from-text | 0.80 | 0.42 | 0.07 | 0.41 | 0.73 |

