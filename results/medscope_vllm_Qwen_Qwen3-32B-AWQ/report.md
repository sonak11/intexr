# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.82 [0.71,0.93] | 0.09 [0.03,0.16] | 0.15 [0.00,0.30] | 0.24 [0.16,0.33] | 0.00 [0.00,0.00] | – | – | – | 0.91 [0.84,0.97] | – | 0.71 [0.64,0.78] | 0.28 [0.15,0.42] |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.86 [0.71,0.98] | 0.08 [0.01,0.16] | 0.35 [0.15,0.55] | 0.34 [0.25,0.44] | 0.05 [0.00,0.16] | – | – | – | 0.96 [0.92,1.00] | – | 0.67 [0.60,0.73] | 0.23 [0.12,0.35] |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.05 [0.00,0.15] | 0.53 [0.46,0.59] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | – | – | – | 0.47 [0.41,0.54] | – | 0.69 [0.65,0.73] | 0.05 [0.00,0.13] |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.09 [0.02,0.17] | 0.51 [0.46,0.56] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.94 [0.89,0.98] | 0.00 [0.00,0.00] | 0.40 [0.35,0.47] | 0.04 [0.00,0.09] | – | 0.70 [0.66,0.74] | 0.03 [0.00,0.10] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.93 [0.83,1.00] | 0.04 [0.00,0.10] | 0.10 [0.00,0.25] | 0.08 [0.02,0.14] | 0.24 [0.06,0.42] | – | – | – | 0.91 [0.84,0.97] | – | 0.84 [0.79,0.88] | 0.57 [0.43,0.70] |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | 0.93 [0.85,1.00] | 0.54 [0.41,0.68] | 0.24 [0.13,0.35] | 0.10 [0.00,0.25] | 0.01 [0.00,0.03] | 0.00 [0.00,0.00] | 0.91 [0.86,0.97] | 0.66 [0.51,0.77] | 0.40 [0.34,0.47] | 0.67 [0.55,0.80] | – | 0.77 [0.73,0.81] | 0.30 [0.18,0.42] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.70 [0.55,0.84] | 0.67 [0.48,0.82] | 0.06 [0.00,0.13] | 0.00 [0.00,0.00] | 0.03 [0.01,0.06] | 0.00 [0.00,0.00] | 0.67 [0.54,0.79] | 0.63 [0.43,0.77] | 0.02 [0.00,0.05] | 0.77 [0.67,0.87] | – | 0.75 [0.67,0.81] | 0.43 [0.30,0.57] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.82 | 0.24 | 0.00 | 0.71 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.85 | 0.27 | nan | 0.82 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.29 | 0.00 | 0.38 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.81 | 0.19 | 0.00 | 0.85 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.86 | 0.34 | 0.05 | 0.67 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.85 | 0.37 | nan | 0.77 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.38 | 0.05 | 0.34 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.87 | 0.29 | nan | 0.81 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.05 | 0.00 | 0.00 | 0.69 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.08 | 0.00 | nan | 0.76 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.03 | 0.00 | nan | 0.74 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.09 | 0.00 | 0.00 | 0.70 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.12 | 0.00 | nan | 0.77 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.06 | 0.00 | nan | 0.75 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.93 | 0.08 | 0.24 | 0.84 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.88 | 0.12 | nan | 0.91 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.24 | 0.54 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.03 | nan | 0.97 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.93 | 0.54 | 0.01 | 0.00 | 0.77 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.90 | 0.46 | 0.04 | 0.00 | 0.82 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 0.96 | 0.61 | 0.00 | 0.00 | 0.89 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.93 | 0.49 | 0.01 | 0.00 | 0.76 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.70 | 0.67 | 0.03 | 0.00 | 0.75 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.65 | 0.62 | 0.02 | 0.00 | 0.82 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.00 | 0.52 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 0.75 | 0.71 | 0.05 | 0.00 | 0.85 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 1.00 | 0.72 | 0.03 | 0.00 | 0.81 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | 1.00 [1.00,1.00] | 0.93 [0.84,1.00] | 0.04 [0.00,0.09] | 0.50 [0.25,0.70] | 0.26 [0.18,0.36] | 0.00 [0.00,0.00] | – | – | – | 0.81 [0.72,0.90] | – | 0.72 [0.66,0.78] | 0.30 [0.18,0.43] |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | 0.95 [0.89,1.00] | 0.89 [0.80,0.98] | 0.08 [0.02,0.15] | 0.55 [0.35,0.75] | 0.36 [0.29,0.44] | 0.05 [0.00,0.15] | – | – | – | 0.82 [0.73,0.90] | – | 0.66 [0.60,0.72] | 0.20 [0.10,0.30] |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | 0.68 [0.56,0.80] | 0.32 [0.20,0.43] | 0.50 [0.40,0.61] | 0.40 [0.20,0.60] | 0.06 [0.03,0.10] | 0.05 [0.00,0.14] | – | – | – | 0.32 [0.22,0.42] | – | 0.66 [0.62,0.71] | 0.18 [0.10,0.28] |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | 0.68 [0.47,0.88] | 0.25 [0.13,0.38] | 0.48 [0.36,0.58] | 0.00 [0.00,0.00] | 0.03 [0.00,0.06] | 0.46 [0.26,0.66] | 0.67 [0.51,0.81] | 0.00 [0.00,0.00] | 0.52 [0.42,0.62] | 0.12 [0.05,0.19] | – | 0.72 [0.66,0.78] | 0.17 [0.05,0.32] |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | 0.98 [0.93,1.00] | 0.95 [0.89,1.00] | 0.04 [0.01,0.08] | 0.55 [0.35,0.75] | 0.13 [0.09,0.18] | 0.00 [0.00,0.00] | – | – | – | 0.79 [0.68,0.89] | – | 0.79 [0.75,0.84] | 0.40 [0.28,0.53] |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | 0.89 [0.80,0.98] | 0.84 [0.73,0.93] | 0.08 [0.03,0.15] | 0.60 [0.40,0.80] | 0.08 [0.05,0.10] | 0.20 [0.07,0.32] | 0.66 [0.58,0.73] | 0.67 [0.52,0.80] | 0.35 [0.25,0.45] | 0.69 [0.60,0.77] | – | 0.80 [0.76,0.84] | 0.47 [0.37,0.55] |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | 0.86 [0.73,0.98] | 0.72 [0.55,0.86] | 0.22 [0.12,0.32] | 0.10 [0.00,0.25] | 0.02 [0.00,0.04] | 0.54 [0.27,0.75] | 0.64 [0.55,0.75] | 0.46 [0.29,0.60] | 0.75 [0.67,0.83] | 0.53 [0.42,0.65] | – | 0.84 [0.78,0.89] | 0.50 [0.37,0.65] |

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
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 1.00 | 0.93 | 0.26 | 0.00 | 0.72 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 1.00 | 0.92 | 0.33 | 0.00 | 0.81 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.24 | 0.00 | 0.41 |
| dialogue@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.94 | 0.23 | nan | 0.86 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.95 | 0.89 | 0.36 | 0.05 | 0.66 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.90 | 0.88 | 0.40 | nan | 0.73 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.40 | 0.05 | 0.33 |
| always_rewrite@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.90 | 0.29 | nan | 0.82 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.68 | 0.32 | 0.06 | 0.05 | 0.66 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.45 | 0.19 | 0.17 | nan | 0.58 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.05 | 0.54 |
| evidence_prompt@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 0.88 | 0.42 | 0.02 | 0.00 | 0.81 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.68 | 0.25 | 0.03 | 0.46 | 0.72 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.70 | 0.27 | 0.00 | 0.00 | 0.74 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.56 | 0.70 |
| evidence_gate@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 0.67 | 0.23 | 0.03 | 0.00 | 0.71 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.98 | 0.95 | 0.13 | 0.00 | 0.79 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.95 | 0.96 | 0.25 | 0.00 | 0.85 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.00 | 0.48 |
| verify_revise@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.94 | 0.06 | nan | 0.95 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.89 | 0.84 | 0.08 | 0.20 | 0.80 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.75 | 0.73 | 0.23 | 0.00 | 0.76 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.24 | 0.59 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 1.00 | 0.94 | 0.00 | 0.00 | 0.98 |
| scope_first@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.93 | 0.82 | 0.06 | 0.00 | 0.80 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | domain=clinical_assessment (n=60) | 0.86 | 0.72 | 0.02 | 0.54 | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=false (n=20) | 0.80 | 0.62 | 0.04 | nan | 0.84 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.54 | 0.70 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | feedback_validity=valid (n=24) | 0.92 | 0.81 | 0.00 | nan | 0.93 |
| scope_pipeline@vllm:Qwen/Qwen3-32B-AWQ | judged-from-text | 0.86 | 0.67 | 0.01 | 0.39 | 0.81 |

