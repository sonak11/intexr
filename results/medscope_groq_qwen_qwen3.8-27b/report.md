# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@groq:qwen/qwen3.8-27b | 1.00 [1.00,1.00] | 0.04 [0.00,0.08] | 0.54 [0.50,0.58] | 0.00 [0.00,0.00] | 0.01 [0.00,0.02] | 0.00 [0.00,0.00] | – | – | – | 0.48 [0.42,0.54] | – | 0.68 [0.64,0.72] | 0.02 [0.00,0.05] |
| scope_first@groq:qwen/qwen3.8-27b | 1.00 [1.00,1.00] | 0.98 [0.94,1.00] | 0.01 [0.00,0.03] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.87 [0.78,0.96] | 0.88 [0.78,0.96] | 0.41 [0.35,0.47] | 0.95 [0.85,1.00] | – | 0.87 [0.84,0.90] | 0.72 [0.65,0.78] |
| scope_pipeline@groq:qwen/qwen3.8-27b | 0.98 [0.93,1.00] | 0.98 [0.94,1.00] | 0.02 [0.00,0.06] | 0.00 [0.00,0.00] | 0.01 [0.00,0.04] | 0.14 [0.00,0.39] | 0.61 [0.54,0.69] | 0.31 [0.07,0.55] | 0.41 [0.35,0.47] | 0.91 [0.81,0.98] | – | 0.87 [0.83,0.91] | 0.70 [0.60,0.80] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 1.00 | 0.04 | 0.01 | 0.00 | 0.68 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 1.00 | 0.04 | 0.00 | nan | 0.74 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.00 | 0.52 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 1.00 | 0.03 | 0.00 | nan | 0.74 |
| scope_first@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 1.00 | 0.98 | 0.00 | 0.00 | 0.87 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.00 | nan | 1.00 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.00 | 0.53 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.00 | nan | 0.99 |
| scope_first@groq:qwen/qwen3.8-27b | judged-from-text | 1.00 | 0.98 | 0.00 | 0.00 | 0.87 |
| scope_pipeline@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 0.98 | 0.98 | 0.01 | 0.14 | 0.87 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 0.95 | 0.96 | 0.02 | 0.00 | 0.97 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.15 | 0.57 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 1.00 | 1.00 | 0.02 | 0.00 | 0.99 |
| scope_pipeline@groq:qwen/qwen3.8-27b | judged-from-text | 0.98 | 0.98 | 0.01 | 0.10 | 0.87 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@groq:qwen/qwen3.8-27b | 1.00 [1.00,1.00] | 0.81 [0.62,0.95] | 0.11 [0.03,0.21] | 0.45 [0.25,0.65] | 0.23 [0.14,0.32] | 0.00 [0.00,0.00] | – | – | – | 0.80 [0.70,0.89] | – | 0.71 [0.66,0.77] | 0.35 [0.23,0.48] |
| scope_first@groq:qwen/qwen3.8-27b | 0.77 [0.63,0.89] | 0.77 [0.61,0.91] | 0.23 [0.10,0.38] | 0.05 [0.00,0.15] | 0.01 [0.00,0.02] | 0.31 [0.10,0.51] | 0.68 [0.58,0.78] | 0.63 [0.45,0.77] | 0.76 [0.64,0.87] | 0.69 [0.54,0.82] | – | 0.82 [0.75,0.87] | 0.57 [0.43,0.68] |
| scope_pipeline@groq:qwen/qwen3.8-27b | 0.93 [0.82,1.00] | 0.98 [0.94,1.00] | 0.04 [0.00,0.09] | 0.00 [0.00,0.00] | 0.01 [0.00,0.02] | 0.73 [0.51,0.89] | 0.59 [0.51,0.68] | 0.36 [0.12,0.57] | 0.88 [0.80,0.97] | 0.83 [0.72,0.93] | – | 0.93 [0.89,0.97] | 0.80 [0.68,0.90] |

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
| evidence_prompt@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 1.00 | 0.81 | 0.23 | 0.00 | 0.71 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 1.00 | 0.88 | 0.25 | nan | 0.84 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.26 | 0.00 | 0.39 |
| evidence_prompt@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 1.00 | 0.74 | 0.19 | nan | 0.83 |
| scope_first@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 0.77 | 0.77 | 0.01 | 0.31 | 0.82 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 0.80 | 0.81 | 0.02 | 0.00 | 0.90 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.32 | 0.62 |
| scope_first@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 0.75 | 0.74 | 0.00 | nan | 0.88 |
| scope_first@groq:qwen/qwen3.8-27b | judged-from-text | 0.77 | 0.77 | 0.00 | 0.00 | 0.80 |
| scope_pipeline@groq:qwen/qwen3.8-27b | domain=clinical_assessment (n=60) | 0.93 | 0.98 | 0.01 | 0.73 | 0.93 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=false (n=20) | 0.90 | 0.96 | 0.02 | 0.00 | 0.96 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=unsupported (n=16) | nan | nan | 0.00 | 0.75 | 0.81 |
| scope_pipeline@groq:qwen/qwen3.8-27b | feedback_validity=valid (n=24) | 0.96 | 1.00 | 0.00 | nan | 0.99 |
| scope_pipeline@groq:qwen/qwen3.8-27b | judged-from-text | 0.91 | 0.95 | 0.01 | 0.28 | 0.87 |

