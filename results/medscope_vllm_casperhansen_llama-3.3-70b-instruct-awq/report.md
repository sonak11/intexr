# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 0.98 [0.94,1.00] | 0.01 [0.00,0.03] | 0.40 [0.20,0.60] | 0.31 [0.22,0.42] | 0.10 [0.00,0.23] | – | – | – | 0.96 [0.90,1.00] | – | 0.71 [0.65,0.77] | 0.27 [0.15,0.38] |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 0.98 [0.94,1.00] | 0.01 [0.00,0.03] | 0.20 [0.05,0.40] | 0.28 [0.19,0.38] | 0.00 [0.00,0.00] | – | – | – | 0.95 [0.89,1.00] | – | 0.72 [0.66,0.78] | 0.28 [0.15,0.43] |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.98 [0.93,1.00] | 0.96 [0.92,1.00] | 0.01 [0.00,0.03] | 0.25 [0.05,0.45] | 0.08 [0.04,0.13] | 0.14 [0.00,0.27] | – | – | – | 0.84 [0.76,0.92] | – | 0.83 [0.80,0.86] | 0.52 [0.42,0.62] |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 0.30 [0.16,0.43] | 0.40 [0.31,0.47] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.83 [0.76,0.91] | 0.00 [0.00,0.00] | 0.40 [0.35,0.47] | 0.14 [0.06,0.22] | – | 0.74 [0.69,0.78] | 0.15 [0.05,0.25] |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 0.95 [0.90,1.00] | 0.00 [0.00,0.00] | 0.10 [0.00,0.25] | 0.22 [0.15,0.29] | 0.22 [0.05,0.40] | – | – | – | 0.89 [0.82,0.95] | – | 0.77 [0.71,0.82] | 0.42 [0.32,0.52] |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 0.61 [0.41,0.80] | 0.04 [0.00,0.10] | 0.05 [0.00,0.15] | 0.01 [0.00,0.02] | 0.00 [0.00,0.00] | 0.95 [0.90,0.99] | 0.70 [0.51,0.85] | 0.00 [0.00,0.00] | 0.82 [0.71,0.92] | – | 0.80 [0.76,0.83] | 0.42 [0.28,0.53] |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.93 [0.82,1.00] | 0.82 [0.70,0.94] | 0.04 [0.00,0.09] | 0.00 [0.00,0.00] | 0.01 [0.00,0.02] | 0.08 [0.00,0.26] | 0.82 [0.74,0.90] | 0.72 [0.55,0.85] | 0.03 [0.00,0.08] | 0.87 [0.79,0.94] | – | 0.83 [0.79,0.87] | 0.58 [0.47,0.68] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 0.98 | 0.31 | 0.10 | 0.71 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.33 | nan | 0.83 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.38 | 0.10 | 0.35 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.26 | nan | 0.85 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 0.98 | 0.28 | 0.00 | 0.72 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.27 | nan | 0.86 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.33 | 0.00 | 0.35 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.24 | nan | 0.86 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.98 | 0.96 | 0.08 | 0.14 | 0.83 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.13 | nan | 0.93 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.15 | 0.54 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.96 | 0.94 | 0.06 | 0.00 | 0.94 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 0.30 | 0.00 | 0.00 | 0.74 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 0.27 | 0.00 | nan | 0.81 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.32 | 0.00 | nan | 0.82 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 0.95 | 0.22 | 0.22 | 0.77 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 0.96 | 0.12 | 0.00 | 0.93 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.33 | 0.24 | 0.42 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.94 | 0.23 | 0.00 | 0.86 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 0.61 | 0.01 | 0.00 | 0.80 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 0.65 | 0.02 | 0.00 | 0.90 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.58 | 0.00 | 0.00 | 0.89 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | judged-from-text | 1.00 | 0.84 | 0.01 | 0.00 | 0.84 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.93 | 0.82 | 0.01 | 0.08 | 0.83 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.90 | 0.92 | 0.00 | 0.00 | 0.96 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.10 | 0.56 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.96 | 0.74 | 0.02 | 0.00 | 0.91 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | judged-from-text | 1.00 | 0.89 | 0.00 | 0.10 | 0.86 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.50 [0.30,0.70] | 0.38 [0.30,0.49] | 0.10 [0.00,0.29] | – | – | – | 0.93 [0.87,0.98] | – | 0.68 [0.61,0.74] | 0.20 [0.10,0.30] |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.98 [0.93,1.00] | 0.88 [0.77,0.97] | 0.08 [0.03,0.14] | 0.55 [0.30,0.75] | 0.31 [0.22,0.41] | 0.05 [0.00,0.17] | – | – | – | 0.85 [0.78,0.92] | – | 0.69 [0.62,0.76] | 0.27 [0.13,0.42] |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.95 [0.89,1.00] | 0.93 [0.86,0.98] | 0.03 [0.00,0.07] | 0.75 [0.55,0.95] | 0.15 [0.10,0.21] | 0.24 [0.08,0.42] | – | – | – | 0.76 [0.64,0.87] | – | 0.79 [0.75,0.84] | 0.37 [0.27,0.48] |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.75 [0.56,0.93] | 0.32 [0.17,0.46] | 0.39 [0.28,0.51] | 0.00 [0.00,0.00] | 0.03 [0.00,0.06] | 0.48 [0.30,0.64] | 0.68 [0.53,0.82] | 0.00 [0.00,0.00] | 0.52 [0.43,0.58] | 0.16 [0.08,0.24] | – | 0.74 [0.69,0.80] | 0.18 [0.05,0.35] |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.98 [0.93,1.00] | 0.88 [0.78,0.96] | 0.03 [0.00,0.07] | 0.65 [0.45,0.85] | 0.26 [0.19,0.34] | 0.20 [0.04,0.36] | – | – | – | 0.86 [0.75,0.95] | – | 0.72 [0.66,0.77] | 0.27 [0.18,0.37] |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.84 [0.72,0.95] | 0.75 [0.64,0.86] | 0.09 [0.04,0.15] | 0.55 [0.35,0.75] | 0.07 [0.04,0.10] | 0.47 [0.29,0.64] | 0.66 [0.59,0.74] | 0.48 [0.32,0.63] | 0.00 [0.00,0.00] | 0.84 [0.73,0.93] | – | 0.82 [0.77,0.86] | 0.47 [0.33,0.60] |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | 0.75 [0.56,0.93] | 0.63 [0.46,0.80] | 0.24 [0.12,0.36] | 0.05 [0.00,0.15] | 0.04 [0.01,0.08] | 0.83 [0.73,0.93] | 0.74 [0.60,0.86] | 0.59 [0.41,0.74] | 0.87 [0.78,0.95] | 0.53 [0.41,0.67] | – | 0.87 [0.81,0.92] | 0.60 [0.43,0.75] |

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
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 1.00 | 1.00 | 0.38 | 0.10 | 0.68 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.50 | nan | 0.73 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.33 | 0.10 | 0.38 |
| dialogue@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 1.00 | 0.32 | nan | 0.83 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.98 | 0.88 | 0.31 | 0.05 | 0.69 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.95 | 0.85 | 0.35 | 0.00 | 0.77 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.33 | 0.05 | 0.37 |
| always_rewrite@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.90 | 0.26 | nan | 0.84 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.95 | 0.93 | 0.15 | 0.24 | 0.79 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.95 | 0.88 | 0.31 | 0.00 | 0.80 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.07 | 0.28 | 0.57 |
| evidence_prompt@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.96 | 0.97 | 0.08 | 0.00 | 0.94 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.75 | 0.32 | 0.03 | 0.48 | 0.74 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.80 | 0.35 | 0.02 | 0.00 | 0.78 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.58 | 0.71 |
| evidence_gate@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.71 | 0.29 | 0.02 | 0.00 | 0.74 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.98 | 0.88 | 0.26 | 0.20 | 0.72 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.95 | 0.81 | 0.37 | 0.00 | 0.74 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.17 | 0.24 | 0.51 |
| verify_revise@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 1.00 | 0.94 | 0.24 | 0.00 | 0.85 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.84 | 0.75 | 0.07 | 0.47 | 0.82 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.75 | 0.69 | 0.21 | 0.00 | 0.76 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.60 | 0.73 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.92 | 0.81 | 0.00 | 0.00 | 0.93 |
| scope_first@vllm:casperhansen/llama-3.3-70b-instruct-awq | judged-from-text | 0.89 | 0.82 | 0.06 | 0.31 | 0.82 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | domain=clinical_assessment (n=60) | 0.75 | 0.63 | 0.04 | 0.83 | 0.87 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=false (n=20) | 0.75 | 0.54 | 0.04 | 0.00 | 0.81 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.95 | 0.95 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | feedback_validity=valid (n=24) | 0.75 | 0.71 | 0.02 | 0.00 | 0.86 |
| scope_pipeline@vllm:casperhansen/llama-3.3-70b-instruct-awq | judged-from-text | 0.75 | 0.65 | 0.03 | 0.69 | 0.83 |

