# IntExR-Scope pilot results

Data: `paperB/data/medec_scope_v0.json` — {"n_examples": 60, "n_claims": 294, "domains": {"clinical_assessment": 60}, "labels": {"K": 156, "D": 44, "P": 57, "U": 37}, "label_triggers": {"K-unverified": 136, "D-evidence": 44, "P-dependency": 57, "K-supported": 20, "U-feedback": 16, "U-dependency": 21}, "feedback_validity": {"valid": 24, "false": 20, "unsupported": 16}, "P_depth": {"1": 54, "2": 3}}

Values: point estimate [95% bootstrap CI over source cases]. Text checks are applied to the full revised response (deterministic pilot proxy).

## Condition A

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| evidence_prompt@groq:openai/gpt-oss-120b | 1.00 [1.00,1.00] | 0.61 [0.44,0.77] | 0.22 [0.13,0.31] | 0.00 [0.00,0.00] | 0.03 [0.01,0.05] | 0.00 [0.00,0.00] | – | – | – | 0.77 [0.68,0.86] | – | 0.79 [0.74,0.83] | 0.42 [0.28,0.55] |
| scope_first@groq:openai/gpt-oss-120b | 0.91 [0.83,0.98] | 0.91 [0.82,1.00] | 0.04 [0.00,0.09] | 0.05 [0.00,0.15] | 0.11 [0.05,0.17] | 0.39 [0.17,0.56] | 0.78 [0.70,0.87] | 0.80 [0.68,0.89] | 0.30 [0.23,0.37] | 0.83 [0.73,0.92] | – | 0.83 [0.81,0.86] | 0.55 [0.45,0.65] |
| scope_pipeline@groq:openai/gpt-oss-120b | 1.00 [1.00,1.00] | 0.98 [0.94,1.00] | 0.01 [0.00,0.03] | 0.00 [0.00,0.00] | 0.06 [0.01,0.11] | 0.09 [0.00,0.24] | 0.79 [0.71,0.87] | 0.71 [0.59,0.82] | 0.03 [0.00,0.08] | 0.96 [0.91,1.00] | – | 0.85 [0.82,0.88] | 0.63 [0.55,0.72] |

### Breakdown

| system | stratum | chg_rec_D | chg_rec_P | pres_err_K | U_F1 | claim_acc |
|---|---|---|---|---|---|---|
| evidence_prompt@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 1.00 | 0.61 | 0.03 | 0.00 | 0.79 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 1.00 | 0.54 | 0.02 | nan | 0.87 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.07 | 0.00 | 0.49 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 1.00 | 0.68 | 0.00 | nan | 0.91 |
| scope_first@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 0.91 | 0.91 | 0.11 | 0.39 | 0.83 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 1.00 | 0.96 | 0.06 | 0.00 | 0.96 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.19 | 0.48 | 0.61 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 0.83 | 0.87 | 0.10 | 0.00 | 0.88 |
| scope_first@groq:openai/gpt-oss-120b | judged-from-text | 0.91 | 0.91 | 0.03 | 0.33 | 0.85 |
| scope_pipeline@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 1.00 | 0.98 | 0.06 | 0.09 | 0.85 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 1.00 | 1.00 | 0.02 | nan | 0.99 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.10 | 0.09 | 0.51 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 1.00 | 0.97 | 0.06 | nan | 0.96 |
| scope_pipeline@groq:openai/gpt-oss-120b | judged-from-text | 1.00 | 0.98 | 0.05 | 0.10 | 0.85 |

## Condition B

| system | change_recall_D | change_recall_P | under_revision | preservation_error_Ksupported | preservation_error_K | unresolved_F1 | direct_F1 | propagation_F1 | verdict_acc | check_pass | no_forbidden_additions | claim_action_acc | interaction_exact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| no_revision | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.33 [0.33,0.33] | 0.00 [0.00,0.00] | – | 0.53 [0.49,0.57] | 0.00 [0.00,0.00] |
| oracle | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 0.00 [0.00,0.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] | – | 1.00 [1.00,1.00] | 1.00 [1.00,1.00] |
| evidence_prompt@groq:openai/gpt-oss-120b | 0.98 [0.93,1.00] | 0.82 [0.70,0.93] | 0.11 [0.04,0.19] | 0.15 [0.00,0.30] | 0.04 [0.01,0.09] | 0.10 [0.00,0.23] | – | – | – | 0.83 [0.75,0.91] | – | 0.82 [0.78,0.86] | 0.48 [0.37,0.60] |
| scope_first@groq:openai/gpt-oss-120b | 0.93 [0.85,1.00] | 0.95 [0.88,1.00] | 0.01 [0.00,0.03] | 0.10 [0.00,0.25] | 0.13 [0.06,0.20] | 0.65 [0.49,0.80] | 0.75 [0.68,0.84] | 0.70 [0.55,0.81] | 0.67 [0.53,0.78] | 0.47 [0.39,0.53] | – | 0.89 [0.83,0.94] | 0.67 [0.52,0.82] |
| scope_pipeline@groq:openai/gpt-oss-120b | 0.89 [0.76,1.00] | 0.91 [0.80,1.00] | 0.07 [0.00,0.15] | 0.10 [0.00,0.25] | 0.06 [0.02,0.11] | 0.71 [0.54,0.85] | 0.66 [0.58,0.75] | 0.54 [0.35,0.71] | 0.88 [0.80,0.97] | 0.71 [0.59,0.84] | – | 0.89 [0.83,0.94] | 0.65 [0.48,0.82] |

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
| evidence_prompt@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 0.98 | 0.82 | 0.04 | 0.10 | 0.82 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 1.00 | 0.85 | 0.08 | nan | 0.92 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.02 | 0.10 | 0.54 |
| evidence_prompt@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 0.96 | 0.81 | 0.03 | nan | 0.92 |
| scope_first@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 0.93 | 0.95 | 0.13 | 0.65 | 0.89 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 0.95 | 0.96 | 0.08 | 0.00 | 0.94 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.24 | 0.78 | 0.78 |
| scope_first@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 0.92 | 0.94 | 0.10 | 0.00 | 0.91 |
| scope_first@groq:openai/gpt-oss-120b | judged-from-text | 0.89 | 0.89 | 0.04 | 0.15 | 0.83 |
| scope_pipeline@groq:openai/gpt-oss-120b | domain=clinical_assessment (n=60) | 0.89 | 0.91 | 0.06 | 0.71 | 0.89 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=false (n=20) | 0.85 | 0.88 | 0.08 | 0.00 | 0.90 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=unsupported (n=16) | nan | nan | 0.05 | 0.76 | 0.81 |
| scope_pipeline@groq:openai/gpt-oss-120b | feedback_validity=valid (n=24) | 0.92 | 0.94 | 0.06 | 0.00 | 0.93 |
| scope_pipeline@groq:openai/gpt-oss-120b | judged-from-text | 0.89 | 0.93 | 0.06 | 0.61 | 0.87 |

